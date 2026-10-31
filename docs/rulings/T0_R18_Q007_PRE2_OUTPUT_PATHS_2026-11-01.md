# T0-R18: Answer to Q007, PRE-2 output paths (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01. **Answers:** `T0_STATE\QUESTIONS\Q007_20261031T182432Z.md`. No change to PREREG `23`, prompt `25`, gates, caps, pins or vote logic.

## Ruling: Option 2

1. Authorize the two extra arguments already in `EVAL\s4_pre2_launch.py` (sha256 `794b5bb4…a7f1`): `--out EVAL\pre1\PRE1\output_pre2` and `--calls-log EVAL\pre1\PRE1\output_pre2\calls.jsonl`. They keep PRE-2 artifacts apart from PRE-1. Option 3 risks overwriting PRE-1 output, which prompt `25` §7.1 forbids. No other change. The launcher hash must still match at launch.
2. Log `DEVIATIONS.md` MINOR: "PRE-2 launcher under T0-R17/T0-R18: cache dir, rep offset, output dir, calls log". Add receipt `T0R17_PRE2_PARAMS`. Read `/api/v1/key`, then run PRE-2: 23 DEV + PILOT W0, k = 3, E1 hold, same pins, live vote path.
3. **Standing rule, to avoid this kind of stop:** when a ruling authorizes a launcher for a new pass, R-EVAL may also set that pass's own output directory and calls-log path to a new, empty location. The location must not be inside `SEALED_FINAL\` and must not overwrite an earlier pass. R-AUDIT confirms that it adds only such paths. Log it, no question needed. Every other argument is still governed by the ruling.
4. After PRE-2, continue to the next registered step without asking, unless a T0-R11 trigger fires.
