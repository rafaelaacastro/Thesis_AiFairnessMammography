# archive/v2_pilot — frozen pilot (v2)

Frozen on 2026-11-03, git tag `v2-pilot-final`. **Do not edit.** Nothing here is used as evidence in v3;
it is a look-up reference (functions, numbers marked "v2" in all v3 outputs).

| Folder / file | Content |
|---|---|
| `notebooks/` | H00–H06, H99 (FINAL, B = 2000) and `dev_B200/` (DEV copies) |
| `registry/`, `outputs_hypothesis_framework/` | registry v2, addenda 1–3, drafts, SHA-256 files |
| `results/` | `results_long_H00 … H06`, `_ADDENDA`, `_ALL`, H99 tables, `h05_FINAL/`, `h06_FINAL/` |
| `figures/`, `h00_manifest.json` | pilot figures and the H00 manifest |
| `analysen_ergebnisse_v2.md` | pilot results text (version -8, 28 Oct 2026) |

**Not archived (too large, regenerable, untracked):** the pilot caches (`cohort`, `canonical_oof`, bootstrap counts, ...)
remain at `data/processed/model_development_results/hypothesis_framework/cache/`.

**The archived notebooks do not run from this location:** they resolve `PROJECT_ROOT` from the working directory
and expect `notebooks/` and `data/processed/...`. To re-run one, copy it temporarily into `notebooks/`.
