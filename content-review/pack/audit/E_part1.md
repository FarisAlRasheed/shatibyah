# Phase 3 Audit Pack — Track E (~5% sample of ✓ items, self-contained)

## Item `sec14`
| 14 | `bab` | — | 202 | 213 | 12 | p.41 (`p041.png`) | p.42 (`p042.png`) | بَابُ الهَمْزَتَيْنِ مِنْ كَلِمَتَيْنِ |

## Item `sec34`
| 34 | `bab` | — | 445 | 1120 | 676 | p.77 (`p077.png`) | p.168 (`p168.png`) | بَابُ فَرْشِ الحُرُوفِ |

## Item `sec53`
| 53 | `surah` | 34 | 871 | 886 | 16 | p.131 (`p131.png`) | p.132 (`p132.png`) | سُورَةُ طَاهَا |

## Item `sec73`
| 73 | `surah` | 34 | 1038 | 1051 | 14 | p.157 (`p157.png`) | p.158 (`p158.png`) | وَمِنْ سُورَةِ مُحَمَّدٍ ﷺ إِلَى الرَّحْمَٰنِ |

## Item `legend-9`
| 9 | `ي` | `letter` | السوسي | راوي أبي عمرو |

## Item `legend-27`
| 27 | `ش` | `group` | حمزة والكسائي | — |

## Item `legend-44`
| 44 | `الشامي` | `name` | ابن عامر | الشامي |

## Item `legend-64`
| 64 | `بزي` | `name` | البزي | راوي ابن كثير |

## Item `legend-83`
| 83 | `أبوبكر` | `name` | شعبة | أبو بكر بن عياش، راوي عاصم |

## Item `surah-10`
| 10 | 9 | يونس | يونس | yes |

## Item `surah-29`
| 29 | 28 | العنكبوت | العنكبوت | yes |

## Item `surah-48`
| 48 | 47 | الفتح | الفتح | yes |

## Item `surah-67`
| 67 | 66 | الملك | الملك | yes |

## Item `surah-86`
| 86 | 85 | الطارق | الطارق | yes |

## Item `surah-105`
| 105 | 104 | الفيل | الفيل | yes |

## Item `ui-src/MiniPlayer.tsx`
## `src/MiniPlayer.tsx` (7 lines)
- `src/MiniPlayer.tsx:12`: `/** Short label for the repeat chip, e.g. «×٣». */`
- `src/MiniPlayer.tsx:53`: `<button className="mini-main" onClick={p.onOpen} aria-label="فتح وضع الحفظ">`
- `src/MiniPlayer.tsx:56`: `<strong>{p.verse != null ? `البيت ${toArabicDigits(p.verse)}` : 'اختر بيتًا للاستماع'}</strong>`
- `src/MiniPlayer.tsx:58`: `{s.error ? <span className="err">{s.error}</span> : s.status === 'gap' ? 'مهلة…' : `${p.reciterName} · ${p.summary}`}`
- `src/MiniPlayer.tsx:62`: `<button className="repeat-chip" onClick={p.onRepeat} disabled={!p.ready} aria-label={`التكرار: ${p.summary}`}>`
- `src/MiniPlayer.tsx:66`: `<button className="icon-btn big" onClick={p.onPlay} disabled={!p.ready} aria-label={playing ? 'إيقاف مؤقت' : 'تشغيل'}>`
- `src/MiniPlayer.tsx:70`: `<button className="icon-btn big" onClick={p.onStop} aria-label="إيقاف">`

## Item `ui-src/player.ts`
## `src/player.ts` (4 lines)
- `src/player.ts:79`: `private meta: (verse: number) => VerseMeta = () => ({ album: '', artist: 'متن الشاطبية' })`
- `src/player.ts:118`: `// The lead takes the larger share of the gap: a soft opening (a و) can begin before t.start.`
- `src/player.ts:249`: `reject(new Error(navigator.onLine ? 'تعذّر تحميل الملف الصوتي' : 'لا يوجد اتصال وهذه السورة غير منزّلة. نزّلها من زر ⤓'))`
- `src/player.ts:442`: `title: `البيت ${n.toLocaleString('ar-EG')}`,`

