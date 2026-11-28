import { useState, type CSSProperties } from "react";
import { createPortal } from "react-dom";
import {
  Check,
  ChevronDown,
  Ellipsis,
  Loader2,
  Pause,
  Play,
  Repeat,
  SkipBack,
  SkipForward,
  Square,
} from "lucide-react";
import { toArabicDigits } from "./arabic";
import type { PlayState } from "./player";

interface Props {
  state: PlayState;
  verse: number | null;
  reciterName: string;
  /** The reciters of this edition; with more than one, the name opens a list to choose from. */
  reciters: { id: string; name: string }[];
  reciterId: string;
  onReciter: (id: string) => void;
  /** What is playing, in plain words. */
  summary: string;
  /** Each verse's repeat count shown on the chip (0 = endless). */
  repeatTimes: number;
  onOpen: () => void;
  onPlay: () => void;
  onStep: (d: 1 | -1) => void;
  onCycleRepeat: () => void;
  onRepeatMore: () => void;
  onStop: () => void;
}

/** Repeat count as a ring: filled share = verseRound / verseTimes. */
export function CountRing({
  state,
  size = 40,
}: {
  state: PlayState;
  size?: number;
}) {
  const r = size / 2 - 3;
  const c = 2 * Math.PI * r;
  const endless = state.verseTimes === 0;
  const share = endless ? 1 : state.verseRound / state.verseTimes;
  return (
    <span className="ring" style={{ width: size, height: size }}>
      <svg width={size} height={size} aria-hidden="true">
        <circle cx={size / 2} cy={size / 2} r={r} className="ring-track" />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          className="ring-fill"
          strokeDasharray={c}
          strokeDashoffset={c * (1 - share)}
          transform={`rotate(-90 ${size / 2} ${size / 2})`}
        />
      </svg>
      <span className="ring-label">
        {toArabicDigits(state.verseRound)}/
        {endless ? "∞" : toArabicDigits(state.verseTimes)}
      </span>
    </span>
  );
}

const times = (n: number) => (n === 0 ? "∞" : toArabicDigits(n));

/**
 * The player, shown only while something plays or is paused. Right to left: the repeat chip and its
 * «⋯» (full repeat settings) · previous, play/pause (ringed by the verse's count), next · stop.
 * The verse and reciter sit centred above the controls; tapping the verse opens memorization mode, and
 * tapping the reciter (when there is more than one) opens the list of reciters.
 */
export default function MiniPlayer(p: Props) {
  const s = p.state;
  const playing =
    s.status === "playing" || s.status === "gap" || s.status === "loading";
  const share =
    s.verseTimes === 0 ? 1 : Math.min(1, s.verseRound / s.verseTimes);
  const round =
    s.verseTimes === 1
      ? ""
      : `المرة ${toArabicDigits(s.verseRound)} من ${times(s.verseTimes)}`;
  const choose = p.reciters.length > 1;
  const [picking, setPicking] = useState(false);
  return (
    <div className="mini-player">
      <div className="mp-info">
        <button
          className="mp-title"
          onClick={p.onOpen}
          aria-label="فتح وضع الحفظ"
        >
          <strong>
            {p.verse != null ? `البيت ${toArabicDigits(p.verse)}` : ""}
          </strong>
        </button>
        {s.error ? (
          <small className="err">{s.error}</small>
        ) : s.status === "gap" ? (
          <small>مهلة…</small>
        ) : (
          <div className="mp-sub">
            {choose ? (
              <button
                className="mp-reciter"
                onClick={() => setPicking(true)}
                aria-haspopup="menu"
                aria-label={`القارئ: ${p.reciterName}، المس للتغيير`}
              >
                {p.reciterName}
                <ChevronDown size={14} />
              </button>
            ) : (
              <small>{p.reciterName}</small>
            )}
            {round && <small>{round}</small>}
          </div>
        )}
      </div>
      {picking &&
        createPortal(
          <div className="menu-layer" onClick={() => setPicking(false)}>
            <div
              className="top-menu reciter-menu"
              role="menu"
              aria-label="اختيار القارئ"
              onClick={(e) => e.stopPropagation()}
            >
              {p.reciters.map((r) => (
                <button
                  key={r.id}
                  role="menuitemradio"
                  aria-checked={r.id === p.reciterId}
                  onClick={() => {
                    setPicking(false);
                    p.onReciter(r.id);
                  }}
                >
                  <span className="grow">{r.name}</span>
                  {r.id === p.reciterId && <Check size={18} />}
                </button>
              ))}
            </div>
          </div>,
          document.body,
        )}
      <div className="mp-controls">
        <div className="mp-side">
          <button
            className="repeat-chip"
            onClick={p.onCycleRepeat}
            aria-label={`تكرار كل بيت ×${times(p.repeatTimes)}، المس للتغيير`}
          >
            <Repeat size={15} />×{times(p.repeatTimes)}
          </button>
          <button
            className="icon-btn mp-more"
            onClick={p.onRepeatMore}
            aria-label={`إعدادات التكرار: ${p.summary}`}
          >
            <Ellipsis size={20} />
          </button>
        </div>
        <div className="mp-mid">
          <button
            className="icon-btn"
            onClick={() => p.onStep(-1)}
            aria-label="البيت السابق"
          >
            <SkipForward size={22} />
          </button>
          <button
            className="mp-play"
            style={{ "--share": share } as CSSProperties}
            onClick={p.onPlay}
            aria-label={playing ? "إيقاف مؤقت" : "تشغيل"}
          >
            <span>
              {s.status === "loading" ? (
                <Loader2 size={22} className="spin" />
              ) : playing ? (
                <Pause size={22} />
              ) : (
                <Play size={22} />
              )}
            </span>
          </button>
          <button
            className="icon-btn"
            onClick={() => p.onStep(1)}
            aria-label="البيت التالي"
          >
            <SkipBack size={22} />
          </button>
        </div>
        <div className="mp-side end">
          <button className="icon-btn" onClick={p.onStop} aria-label="إيقاف">
            <Square size={19} />
          </button>
        </div>
      </div>
    </div>
  );
}
