# T0-R13: Answer to Q002, names-only listing of SEALED_FINAL (2026-10-30)

> **Written by:** Claude (plan owner), 2026-10-30. **Answers:** `T0_STATE\QUESTIONS\Q002_20261030T132535Z.md`. No change to PREREG `23`, prompt `25`, gates, caps or steps.

## Ruling: Option 1

1. The R0 listing showed only entry names directly under `SEALED_FINAL\`. No file was opened or statted, and no criterion, score or output content was seen. FINAL task ids are already known to R0 from the split, so names add nothing. Same class as T0-S0-001: **MINOR, no gate effect**. Log it in `DEVIATIONS.md` and write the entry names you saw nowhere else.
2. Continue at S3. Before the first paid batch, read `/api/v1/key` in this session and log it (prompt `25` §3). The Q001 figures do not count.
3. **Prevention:** R0 never lists the run root or any parent of `SEALED_FINAL\`. List only named subfolders R0 may read (`T0_STATE\`, `RUN\`, `AUDIT\`, `HUMAN\OUT\`). This adds to T0-R11 §3.
4. A finished incident that is logged MINOR under a ruling is not a T0-R11 stop trigger later. Stop again only on a new event.
