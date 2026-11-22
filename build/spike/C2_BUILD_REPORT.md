Generated: 2026-11-22T08:13:08+00:00
Author: Codex (GPT-6, effort not exposed by runtime metadata)
Files produced:
- src/d4s2/c2_audit.py sha256=dbd0e6ddeae1f94bbe859cc221be62910718e19be38c5222ad84eb749d00ddf0
- tests/spike/test_c2_packet.py sha256=af675e83c8531ca6ff7bc27b4a7b1c66da493151cfb071ca5d5186ca09fce1d4
- build/spike/DEVIATIONS.md sha256=2f4c6e8d7fbc7304ef3b6106d627d1bb02b1e0a6c9ad04b8cc17ece15630b449
- build/spike/GATES.md sha256=ac89d8ba91ddc14570c82deb4ba9625a719ea9b61cde5f79ef7f05ac1b7ad441
- build/spike/GENERATION_LOG.csv sha256=f2837a1f6a9c903ace65bca286ac98c34fb1b1df69af8443976b0a2a43b6bc0d
- build/spike/WORLD_MANIFEST_C2.csv sha256=533dcdfe57840200dbdfb6c7c38a3aa3cb89708f732044b758f3d0f1441b5450
- build/spike/C2_DRAW.json sha256=d8b55691d975e01d47d940d532f48457c410a70c0531d54e2c8e5191e69bf507
- build/spike/C2_KEY.sha256 sha256=5ac67700eccbd6157ba9a9dbb25bf310cd6aae3f704c4f36d430d0af4f2e2b42
- build/spike/C2_PACKET.sha256 sha256=8866245fc3660e756b3a4de755a199f729ab27ae051b74442cac75c97c66e877
- build/spike/PYTEST_C2_PACKET.txt sha256=1aff70841a1708ef2c0ffb0c3b36c64244fcfc5cfa4f12a5809c203c1119ade8
- build/spike/PYTEST_SPIKE_SAFE.txt sha256=ddc17679afea75dd16a3ad9eb70abbd3e4f733368e06a4ab1ca9460722ae90c5
- build/spike/PYTEST_AUDIT_UNIT.txt sha256=bba39ed102255e88d5ad3634a461be5f1dde2c61cdc6b1afc99e93b3dd7eaffa
- build/spike/PYTEST_GEN_KEEP.txt sha256=4bacf6a23cf62ed594befa3e60e3cc4504d462d4f33b1bf2bbb4ab6c8695bdb2
- build/spike/c2_packet/ITEMS.html sha256=ac22543f8b00360e15e3617bb740b9578dbd0479a3b2ecdf5c553f6b967be69a
- build/spike/c2_packet/GRADER.html sha256=b4feacd57f58eb817e83f2a817aa2e099b118b6a71d455458f074495af128d55
- build/spike/c2_packet/CODEBOOK.md sha256=17b498b15e874311c9dfb26b599ee3daf1434314bfd3428a8ae8e6d549d4b7da
- build/spike/c2_packet/LABELS_C2_TEMPLATE.csv sha256=65aa21a6f13ed70f3823f2205e8a4efafa54ba3e137b3daddfcd656ea925a11b
- build/spike/c2_packet/INSTRUCTIONS.md sha256=35d4ab0f7bfcbf1cf64de89ba12a2b6d800c480cc328a7229ebd9a760b4cde2b
- build/spike/c2_packet/MANIFEST.sha256 sha256=967baadac43baac148f824e568ec97c7b200878241e45e753b7bdd3f4c5de9a6
- private/c2/C2_KEY.csv sha256=628d415c75abde0f6bebcaeb788cedc61837c368149dfc0f1e3b189cfe2544fe
- _handoff/C2_PACKET_2026-11-22.zip sha256=2fb9c2d56daa29553144788820dca3eabe6e19c8baa60eaf4be65516f019da6c

## Counts

- Binders: attempted=20, succeeded=20, failed=0.
- Eligible items per stratum: S1=46, S2=45, S3=52, S4=60, S5=60.
- Drawn items per stratum: S1=30, S2=30, S3=30, S4=30, S5=30.
- Packet: 150 items; eight records per item.

## Verification

- C2 packet and synthetic label tests: 8 passed.
- Safe existing spike tests: 88 passed; synthetic audit checks: 2 passed.
- Full spike-suite verification: PARTIAL. Legacy tests that read private answer-bearing files were not run; the known Part E tests remain pending Pai rewrite. The gen_keep test attempt returned no pytest exit status and is unverified.
- Frozen solver sha256: dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86.
- src/d4 matches commit 199f7e6.
- The key remains local under private/c2; only its sha256 receipt is committed. The packet zip remains local under _handoff and was not sent.
- Build commit: ba34a3c. R3 request commit: 300e619.
