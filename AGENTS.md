# Project handoff rules

## Current scoped handoff — 2026-12-05

- Before continuing wall-paper or bookcase work, read [the Dec 5 technical summary](records/houdini/2026-12-05-paper-bookcase/README.md). Wall-paper spacing, the rebuilt bookcase UV/material layout, and the new final output are approved scoped work; protect them from unrelated repacking or rollback.
- The bookcase has three separate material sets: `BOOKCASE_Wood`, `BOOKCASE_Covers`, and `BOOKCASE_Pages`. Use the actual `OUT_ROOM_BOOKCASE_FIXED` and `EXPORT_ROOM_BOOKCASE_FBX` connections, not an old preview/export merely because its name looks appropriate.
- Native frame 1 bookcase checks and the subsequent Painter result are confirmed. The algorithm runs per frame, but the complete new animation/export and updated UE result are not certified.
- Empty output and non-quad geometry must have separate diagnostics. AutoUpdate with ordered cooks succeeded for this isolated branch; do not infer that Manual mode can never cook or that historical global node-definition problems have been repaired.

## Houdini classroom work

- Before diagnosing or modifying this project, read the latest successful record relevant to the asset. The [1126 combined baseline](Houdini.md#baseline-1126-merged-20261126) documents the full table/chair and classroom merge; the [Dec 5 paper/bookcase summary](records/houdini/2026-12-05-paper-bookcase/README.md) takes priority for its later scoped changes. Do not silently replace newer approved work with an older source.
- The Nov 26 user-confirmed combined working file was `E:/1126/1126.hip`; this is the historical full-merge reference, not an instruction to overwrite later approved paper/bookcase work. `E:/1126/tableright.hip` and `E:/1126/wallright.hip` are protected correct sources. `E:/1126/_merge_rollback/1126.hip` is the pre-merge rollback, not the successful result.
- Confirm the actual full open path, using `hou.hipFile.path()` when available. A filename alone or stale saved `HIPFILE` variable does not identify the active version.
- Keep work within the user's current scope. Preserve already approved assets, original animation, node parameters, UV caches, material dependencies, and source files unless the task authorizes changing them.
- The successful 1126 operation transplanted the complete `/obj/other` asset from tableright while preserving every other target record. It did not generate new chair UVs or rebuild animation. Do not redo whole-scene UV or reduction as a default repair.
- The archived merge script and byte ranges are specific to two checked SHA-256 inputs. Never remove its identity guards or reuse offsets against a changed/re-saved HIP.
- A disk write does not refresh an open Houdini scene. Distinguish archive validation, native loading, user visual confirmation, and full animation/export testing; report only the checks actually completed.
- User delivery preference: standalone, copyable Houdini Python Shell code, with one clear result path and a clearly identified rollback. Avoid dependence on previous Shell variables and avoid unnecessary full-frame cook/export or application restarts.
- Preserve both successful and failed evidence accurately. Nov 26 confirmed the combined shape at frame 20; Dec 5 additionally confirmed scoped native bookcase checks at frame 1 and Painter use. Neither is a new full-animation or updated UE/Alembic export certification.
