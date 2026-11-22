# C2 labeling instructions

1. Read `CODEBOOK.md` before starting.
2. Open `ITEMS.html`. Use that file only while labeling.
3. Work alone. Do not discuss any item with the other labeler before both files are locked.
4. Do not use a binder, the FAB repository, `private/`, AI, or another source of information.
5. For every item, choose `ANSWERED` or `UNSURE`. When you answer, enter the exact figure and select the records you used. For `UNSURE`, choose a reason code and leave the answer and records blank.
6. Work in sittings of about 90 minutes at most. Put grading time only in the hours log.
7. In `GRADER.html`, select this packet's `ITEMS.html` and `LABELS_C2_TEMPLATE.csv`, enter your assigned labeler code, and complete all 150 items. Dat uses `SV1`; Pai uses `SV2`.
8. Download the completed file named `LABELS_C2_SV<n>.csv`. Dat hands in their own `LABELS_C2_SV1.csv` first with `python -m d4s2.c2_audit handin --labeler SV1 <path-to-file>`, then gives Pai the printed receipt hash. Only after Pai receives that hash does Pai send `LABELS_C2_SV2.csv` to Dat. Dat hands it in with `python -m d4s2.c2_audit handin --labeler SV2 <path-to-file>` and runs `python -m d4s2.c2_audit lock --label-sv1 <path-to-SV1-file> --label-sv2 <path-to-SV2-file> --out-dir <lock-output-directory>`. Dat does not open or inspect Pai's CSV; the commands validate it and record the hand-in receipt without printing any row. Do not send a file to the other labeler.

The grader works locally in your browser and sends nothing anywhere. Keep your saved work in the same browser until you download the CSV. Do not hand in a partial file.
