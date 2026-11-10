# For Pai: run the generator test while we wait for labels

**What this is.** Step 3 of the plan (the "P-GEN-1 spike"). An AI builder patches the public FAB generator so it keeps its true numbers, then checks that we can make tasks with exact answers. It decides whether Studies 2, 2b and 3 can happen.

**What it costs you.** $0. No API key. No model is called by the code. You start one Claude Opus session, paste one prompt, and let it run to the end. You only read the final report.

**It does not touch grading.** Grading comes first. Start this, then go back to your packets.

## Before you start

You need: `git`, [`uv`](https://docs.astral.sh/uv/) (it installs the right Python, 3.12 or 3.13, by itself), Claude Code with Opus 5.5, and about 5 GB of free disk.

No dataset has to be downloaded. The builder clones the public generator source and generates all data from seeds.

## Steps

1. Get the branch in a **new, separate folder**:
   ```
   git clone --branch spike/p-gen-1 --single-branch https://github.com/Dat071104/thesis-financial-workpaper-verification.git d4-spike
   cd d4-spike
   ```
   Do not put this folder inside your grading folder, and do not copy any grading file into it.
2. Open Claude Code in `d4-spike` (a fresh session, model Opus 5.5).
3. Paste the full text of `handoff_spike/PROMPT_37_SPIKE_P_GEN_1.md` as the first message.
4. Let it run. Approve file edits, `uv`/`pip` installs, `pytest`, and the one `git clone` of `github.com/modus-audit/financial-audit-bench`. **Refuse** anything that reads outside the `d4-spike` folder, reads a `.env` or key, or calls an AI model API.
5. It ends in one of two ways:
   - `build/spike/SPIKE_P_GEN_1_REPORT.md` exists: finished.
   - `build/spike/STOP.md` exists: it hit a hard stop. Do not try to fix it.
6. Push and tell the owner:
   ```
   git push origin spike/p-gen-1
   ```
   Send the owner the first lines of the report (the outcome label: PASS, NARROW, F-GOLD or F-GEN).

## Rules

- Do not edit the prompt and do not help the builder "pass". A clean failure is a valid result.
- Do not merge into `main` or `build/sol-dev`.
- Do not show the builder any grading packet, label file or T0 result.
- Do not run the "preparer pilot" it prepares. That one costs money and needs the owner's GO.
- If the session dies midway, open a new one in the same folder and say: "Continue prompt `handoff_spike/PROMPT_37_SPIKE_P_GEN_1.md` from the current state of the repository; read `build/spike/` first."

## Later, not now

The builder exports 150 cells for a human audit (`spike_out/HUMAN_AUDIT_150/ITEMS.html`). Both students check them after T0 grading is finished. Do not open the key under `private/`.

## Files here

| File | What |
|---|---|
| `PROMPT_37_SPIKE_P_GEN_1.md` | The prompt to paste |
| `plans/panel_r3_02_study2_architect.md`, `plans/04_*`, `plans/05_*` | Background the builder is allowed to read |
| `plans/06_*`, `plans/07_*` | The 10 Nov additions (PC-4 to PC-7, Study 3 note), for reference |
