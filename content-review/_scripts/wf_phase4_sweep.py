import asyncio
import json
from pathlib import Path

ROOT = Path(WORKSPACES[0])
MANIFEST = json.loads((ROOT / 'content-review/pack/sweep/manifest.json').read_text(encoding='utf-8'))
PARTS = MANIFEST['digest_parts']
OUT_DIR = ROOT / 'content-review/out/sweep'
OUT_DIR.mkdir(parents=True, exist_ok=True)
preferred_model = args.get('model', 'pro')

mid = (len(PARTS) + 1) // 2
p1 = '\n'.join(f"- `{p}`" for p in PARTS[:mid])
p2 = '\n'.join(f"- `{p}`" for p in PARTS[mid:])

prompt = f"""# YOUR TASK: Phase 4 — Systematic Sweep & Root-Cause Grouping (`1,568` active findings across Tracks A–F)

Follow §8 of `prompts/08-gemini-orchestrator.md`:
You have ALL `{MANIFEST['active_unique_digest_items']}` confirmed/active findings across Tracks A–F (no packs, no raw pages). Your job is ONLY to synthesize and group them:
1. **Group findings that are instances of ONE SPECIFIC REPEATED MISTAKE** (do NOT lump an entire track into 1–2 giant catch-all buckets! Create **15–30 crisp, actionable engineering groups** where every member in a group shares the same specific bug pattern and same fix). Examples of genuine fine-grained groups to look for (verify against the actual digest items — only create groups backed by actual findings):
   - Track A: mid-word dot artifacts (`.ا`), multi-tatweel OCR artifacts, vowel/shadda/sukun mismatches vs PDF, hamza/alif/ya form mismatches, missing/merged spaces.
   - Track B: single-letter code capturing extra ligature letters (`لَا`/`دَلَا`), person-name homonym mislabeling (`أبوبكر`, `حفص`, `الدوري`, `الدمشقي`), `not-a-code` PDF-vs-Wafi conflicts (`v.102`).
   - Track C: green spans missing trailing `ۦ`/`ۥ`/`ى`/`ا`/`هِ` or leading `أ`/`و`, wrong default surah/ayah outside the section's surah, `حيث وقع` missing or wrongly applied to restricted rules, `missing-places` for «معا»/«الموضعان»/«كلاهما»/«الثلاثة», `letter`/`bab` marks vs real Qur'an words, `wrong-join` / split-word `w` bugs, `x` snippet mismatch.
   - Track D: `fidelity-ours` (our pipeline vs clean Turath), `fidelity-source` Turath OCR typos (corrupted letters/hamzas/Qur'anic words), `fidelity-source` truncated/incomplete quotations, `wrong-parts` / `UNASSIGNED` multi-verse block splitting errors, `garbage` (stray footnote refs, `[تصوير]`, headers, mid-phrase breaks), `wrong-block` / `wrong-intro` misplacement, `contradiction-opinion`.
   - Track E: leftover Qur'an-reader UI terminology (`سورة`/`آية`/download hints), section title/range discrepancies.
   - Track F: `includes-title` (spoken heading inside first verse of a section), `cut-end`/`bleed-next` or `cut-start`/`bleed-prev` boundary drift.
2. **Leave genuine one-off findings ungrouped** (`ungrouped_count > 0` is expected and healthy — only group genuine repeated patterns with `count >= 2`!).
3. **Identify suspected systematic causes** in the extraction/annotation pipeline or source texts (with `fix_type`: `"deterministic_script"` vs `"manual_review"` vs `"mixed"`).
4. **STRICT RULES (§8):**
   - **Add NO new findings of your own.** Every ID in `member_ids` MUST match an exact `<id>` printed in `digest_part*.md`.
   - **No duplicates:** each `<id>` may appear at most ONCE across all `groups`, and `count` MUST equal `len(member_ids)`.
   - **Track purity:** never place a Track E ID inside a Track A group, etc.
   - Because there are 1,568 findings, you MAY run a small read-only Python helper via `run_command` (reading `content-review/pack/sweep/digest_part*.md` and writing ONLY to `{OUT_DIR}/sweep.json` and `{OUT_DIR}/sweep_notes.md`) AFTER reading all 17 digest parts in Turns 1–2, so that 100% of your `member_ids` are exact, deduplicated, track-pure, and accurately counted!

## Files to Read (2 parallel turns!)
- **Turn 1:** Call `read_file` in parallel on Digest Parts 1..{mid}:
{p1}
- **Turn 2:** Call `read_file` in parallel on Digest Parts {mid + 1}..{len(PARTS)}:
{p2}

## Output Format (Write ONLY inside `{OUT_DIR}/`)
Write `{OUT_DIR}/sweep.json` with valid UTF-8 JSON matching this schema:
```json
{{
  "summary_stats": {{
    "total_active_reviewed": {MANIFEST['active_unique_digest_items']},
    "grouped_count": 0,
    "ungrouped_count": 0
  }},
  "groups": [
    {{
      "group_id": "GRP-<TRACK>-<SHORT_SLUG>",
      "title": "Concise English / Arabic title",
      "tracks": ["C"],
      "category": "primary-category",
      "severity": "high|medium|low",
      "count": 0,
      "member_ids": ["exact-id-1", "exact-id-2"],
      "likely_cause": "Why this happens systematically in source or extraction script",
      "remediation": "Exact deterministic rule or manual editorial step to fix all members"
    }}
  ],
  "suspected_causes": [
    {{
      "cause_id": "CAUSE-01",
      "title": "...",
      "tracks": ["A", "B"],
      "related_groups": ["GRP-..."],
      "description": "Root technical or source cause...",
      "fix_type": "deterministic_script|manual_review|mixed"
    }}
  ]
}}
```
Also write a clear `{OUT_DIR}/sweep_notes.md` summarizing every group ordered by impact.
Then call `finish` with a concise summary (number of groups, grouped items, ungrouped items, and top systematic causes).
"""

phase("Phase 4 Sweep (1 fresh agent reading 17 <38KB digest parts)")

models_to_try = [preferred_model, 'flash', 'flash_lite'] if preferred_model != 'flash' else ['flash', 'pro', 'flash_lite']
out = None
for attempt, mdl in enumerate(models_to_try):
    try:
        res = await agent(
            prompt=prompt,
            schema={'type': 'string'},
            role='Phase 4 Systematic Sweep',
            type_name='reviewer',
            model=mdl,
            workspace='inherit',
        )
        out = {'status': 'ok', 'model': mdl, 'summary': str(res)}
        break
    except Exception as e:
        err = str(e)
        if (OUT_DIR / 'sweep.json').exists():
            out = {'status': 'ok_recovered', 'model': mdl, 'note': err[:200]}
            break
        if ('429' in err or 'RESOURCE_EXHAUSTED' in err) and attempt < len(models_to_try) - 1:
            await asyncio.sleep(10 * (attempt + 1))
            continue
        raise

(ROOT / 'content-review/out/_wf_phase4_sweep.json').write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
print("Sweep finished:", out)
