# P-GEN-1 C2: pack size (characters and whitespace tokens per payload)

One row per family (both industries together) and one for all packs. p95 is the nearest-rank value; p50 is the median. Study 3 needs these numbers to plan prompt length; the compact column is closest to what a model API would count. In the PRIMARY run the ARITHMETIC row is the 60 staffing ARITHMETIC_DEGENERATE packs only (manufacturing ARITHMETIC has no pack there).

## PRIMARY (original selection)

| Family | Packs | Measure | mean | p50 | p95 | max |
|---|---:|---|---:|---:|---:|---:|
| COPY | 60 | Characters (file as written) | 8469.7 | 8470.0 | 8472 | 8472 |
| COPY | 60 | Characters (compact JSON) | 5036.7 | 5037.0 | 5039 | 5039 |
| COPY | 60 | Whitespace tokens (file text) | 724 | 724.0 | 724 | 724 |
| AGGREGATE | 117 | Characters (file as written) | 9208 | 7750 | 10801 | 10821 |
| AGGREGATE | 117 | Characters (compact JSON) | 5365.2 | 4749 | 6072 | 6092 |
| AGGREGATE | 117 | Whitespace tokens (file text) | 811.8 | 673 | 972 | 972 |
| ARITHMETIC | 60 | Characters (file as written) | 7769 | 7769.0 | 7776 | 7779 |
| ARITHMETIC | 60 | Characters (compact JSON) | 4984 | 4984.0 | 4991 | 4994 |
| ARITHMETIC | 60 | Whitespace tokens (file text) | 728 | 728.0 | 728 | 728 |
| ALL | 237 | Characters (file as written) | 8656.8 | 7778 | 10794 | 10821 |
| ALL | 237 | Characters (compact JSON) | 5185.5 | 4993 | 6065 | 6092 |
| ALL | 237 | Whitespace tokens (file text) | 768.4 | 724 | 956 | 972 |

## CR-06 selection

| Family | Packs | Measure | mean | p50 | p95 | max |
|---|---:|---|---:|---:|---:|---:|
| COPY | 120 | Characters (file as written) | 8214.0 | 8214.0 | 8843 | 9033 |
| COPY | 120 | Characters (compact JSON) | 4997.0 | 4997.0 | 5410 | 5600 |
| COPY | 120 | Whitespace tokens (file text) | 728.7 | 724.5 | 802 | 840 |
| AGGREGATE | 117 | Characters (file as written) | 9208 | 7750 | 10801 | 10821 |
| AGGREGATE | 117 | Characters (compact JSON) | 5365.2 | 4749 | 6072 | 6092 |
| AGGREGATE | 117 | Whitespace tokens (file text) | 811.8 | 673 | 972 | 972 |
| ARITHMETIC | 120 | Characters (file as written) | 9712.9 | 9663.0 | 11593 | 11642 |
| ARITHMETIC | 120 | Characters (compact JSON) | 5847.9 | 5798.0 | 6648 | 6697 |
| ARITHMETIC | 120 | Whitespace tokens (file text) | 882.5 | 877.5 | 1027 | 1028 |
| ALL | 357 | Characters (file as written) | 9043.6 | 7929 | 11547 | 11642 |
| ALL | 357 | Characters (compact JSON) | 5403.7 | 5144 | 6602 | 6697 |
| ALL | 357 | Whitespace tokens (file text) | 807.7 | 746 | 1022 | 1028 |
