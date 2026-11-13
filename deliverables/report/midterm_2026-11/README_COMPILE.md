# Midterm report, LV040: how to compile

This is the submission version of 12 November 2026 (night).
- All text is black, links are black and not boxed, and no note or marker is printed.
- The report is in English only, with front-matter pages numbered I, II, III.
- **It has never been compiled.** Only a static check was run (`../_tools/latex_static_check.py`): 0 errors.

## Before you zip

- Zip the **contents** of this folder, so that `main.tex` sits at the root of the zip.
  - On Windows: open the folder, select all, then *Send to → Compressed (zipped) folder*.
- Keep the folder names as they are: `frontmatter/`, `chapters/`, `appendices/`, `figures/`, `data/`.
- Do not include `*.aux`, `*.log` or old PDFs.

## Compile on TeXPage

1. Create a new project from the zip.
2. Set **Compiler: pdfLaTeX** and **Main file: `main.tex`**. Take the newest TeX Live if there is a choice.
3. Compile **twice**, so that the contents, the lists of figures and tables, the cross-references and the bibliography settle.
   - If citations still show `[?]`, run BibTeX once (or a full recompile), then compile again.
4. **If it times out:** there are 12 TikZ/pgfplots figures, so the first compile is the slowest. Compile again.
5. **If there is an error:** send the first error message and the 5 log lines above it.

## Where things are

- **Cover**
  - The supervisor's topic is the main title. Research direction 4 and the thesis focus follow it.
  - The cover then says MIDTERM REPORT and gives the major, the course code 503113, the topic code LV040 and the supervisor.
- **Front matter**
  - The front matter runs: Acknowledgements, Academic Integrity Declaration (signed Dat / Pai, November 2026), Abstract, Contents, List of Figures, List of Tables, Abbreviations.
  - It is numbered I, II, III, and so on.
- **Body:** Chapters 1–8, numbered 1, 2, 3, and so on.
- **Appendices:** A–E.
- **Figures:** text in all figures is black, and bars and boxes keep their colours.
- **Status words** (Completed, In progress, Pending, Planned, Gated, Future work) are printed in black bold.

## Status written into the report

- **Study 1 (T0):** In progress.
  - At 20:34 on 12 November the late unit B0-REJUDGE had dispatched 442 of 525 vote positions. After it come one registered retry and the final steps S10 to S12.
  - The report contains no gate value and no fix or break rate.
- **Step 3 (P-GEN-1):**
  - Parts A and B are by SV2. Part C was run on 12 November.
  - The provisional label is NARROW. The secondary rule CR-06 would give PASS.
  - Parts D, E and W6 are in progress (SV2).
- **Studies 2 and 2b:** Gated. **Step 4:** Planned. **Study 3:** Future work.

## After T0 is complete (for the final thesis, not the midterm)

1. `figures/fig10_pending_frames.tex`: replace the two empty frames by data files and `\addplot` lines.
2. `figures/fig07_spend.tex` and `data/t0_spend_by_stage.dat`: put in the final ledger.
3. `chapters/ch5_study1.tex`:
   - write the gate verdicts, the G1(c) comparison and the fix and break tables;
   - reconcile the \$0.04 difference;
   - recount the 533 criteria.
4. Change the status words in the abstract, `chapters/ch8_conclusion.tex`, `appendices/appB_status_matrix.tex`, `figures/fig01_study_map.tex` and `figures/fig04_t0_pipeline.tex`.
5. After the final P-GEN-1 report (due 22 November), update Chapter 6, its section "Integrity of the spike, and what remains", and the same files.

## Notes for the authors

- **Sources**
  - The Study 1 numbers come from the plan owner's verified brief.
  - The P-GEN-1 numbers come from the files on branch `spike/p-gen-1` (HEAD `42d81ee`). No private answer value is reproduced.
- **Facts still to be recorded in the text later**
  - SV2's Python and package versions.
  - Whether SV2 used an AI coding tool for Parts A and B.
  - SV2's personal confirmation of the 28 October receipt and of the exposure row.
  - The midterm and defence dates.
- **AI-use disclosure:** the `% DRAFT` and `% SOURCES` comments do not appear in the PDF. Appendix D and the declaration disclose the AI assistance. Read and adjust them so that they describe exactly what you did.
- **Sharing:** send the PDF only, not the source project.
