Generated: 2026-11-22T09:52:20+00:00
Author: Codex
Files produced:
- src/d4s2/c2_audit.py sha256=0e44ec26bedd1c1ca4a32c28c6216135cba0c771d7720849c40884d47db8685f
- tests/spike/test_c2_packet.py sha256=c2873a24e8200c7feda27b3e4e8ddba3cf861d3158f5f5eead5eaf97e5d8ac4e
- build/spike/DEVIATIONS.md sha256=b841cdc5aafcfaea8ac0ba926d632e5d24b1c81a6a11b337ca75ab9424ebd39e
- build/spike/GATES.md sha256=c3810a6c6de2e465cae95bc3b8fbdd8ac170366d35f419b1da5890d9657d4794
- build/spike/GENERATION_LOG.csv sha256=f2837a1f6a9c903ace65bca286ac98c34fb1b1df69af8443976b0a2a43b6bc0d
- build/spike/WORLD_MANIFEST_C2.csv sha256=533dcdfe57840200dbdfb6c7c38a3aa3cb89708f732044b758f3d0f1441b5450
- build/spike/C2_DRAW.json sha256=d8b55691d975e01d47d940d532f48457c410a70c0531d54e2c8e5191e69bf507
- build/spike/C2_KEY.sha256 sha256=5ac67700eccbd6157ba9a9dbb25bf310cd6aae3f704c4f36d430d0af4f2e2b42
- build/spike/C2_PACKET.sha256 sha256=31546e78781af5b5b8262f30b1ae921720c5641190997193b72cb380d6e3ad95
- build/spike/PYTEST_C2_PACKET.txt sha256=1aff70841a1708ef2c0ffb0c3b36c64244fcfc5cfa4f12a5809c203c1119ade8
- build/spike/PYTEST_C2_R3.txt sha256=7936f7e99ac7cfcd263893bcf658a21a33be1c0896c26286e9488d978b081d10
- build/spike/PYTEST_SPIKE_SAFE.txt sha256=ddc17679afea75dd16a3ad9eb70abbd3e4f733368e06a4ab1ca9460722ae90c5
- build/spike/PYTEST_AUDIT_UNIT.txt sha256=bba39ed102255e88d5ad3634a461be5f1dde2c61cdc6b1afc99e93b3dd7eaffa
- build/spike/PYTEST_GEN_KEEP.txt sha256=4bacf6a23cf62ed594befa3e60e3cc4504d462d4f33b1bf2bbb4ab6c8695bdb2
- build/spike/c2_packet/ITEMS.html sha256=ac22543f8b00360e15e3617bb740b9578dbd0479a3b2ecdf5c553f6b967be69a
- build/spike/c2_packet/GRADER.html sha256=b4feacd57f58eb817e83f2a817aa2e099b118b6a71d455458f074495af128d55
- build/spike/c2_packet/CODEBOOK.md sha256=17b498b15e874311c9dfb26b599ee3daf1434314bfd3428a8ae8e6d549d4b7da
- build/spike/c2_packet/LABELS_C2_TEMPLATE.csv sha256=65aa21a6f13ed70f3823f2205e8a4efafa54ba3e137b3daddfcd656ea925a11b
- build/spike/c2_packet/INSTRUCTIONS.md sha256=384ffbebb68dbda787725079a16c791b1db015fc8db0b13ffb5c83a1c5fa57f6
- build/spike/c2_packet/MANIFEST.sha256 sha256=7a154773718f4873d9cd0084c0b9acaefba6b4a5fd713bb8f1cc819b0a2ca18e
- private/c2/C2_KEY.csv sha256=628d415c75abde0f6bebcaeb788cedc61837c368149dfc0f1e3b189cfe2544fe
- _handoff/C2_PACKET_2026-11-22.zip sha256=d00255f2cdd86e9c7c9ad93d720e4ea2d56ebb1cc14a933e68e6759da23bdda4

## Counts

- Binders: attempted=20, succeeded=20, failed=0.
- Eligible items per stratum: S1=46, S2=45, S3=52, S4=60, S5=60.
- Drawn items per stratum: S1=30, S2=30, S3=30, S4=30, S5=30.
- Packet: 150 items; eight records per item.

## Verification

- C2 packet, hand-in and synthetic label tests: 11 passed.
- Safe existing spike tests: 88 passed; synthetic audit checks: 2 passed.
- Full spike-suite verification: PARTIAL. Legacy tests that read private answer-bearing files were not run; the known Part E tests remain pending Pai rewrite. Dat reran the gen_keep test during R3 review: 7 passed.
- Frozen solver sha256: dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86.
- src/d4 matches commit 199f7e6.
- The key remains local under private/c2; only its sha256 receipt is committed. The packet zip remains local under _handoff and was not sent.
- Initial build commit: ba34a3c. Initial R3 request commit: 300e619.

## R3 follow-up, 2026-11-22

- Implementation commit: e690109.
- Zip SHA-256: d00255f2cdd86e9c7c9ad93d720e4ea2d56ebb1cc14a933e68e6759da23bdda4.
- `ITEMS.html` SHA-256 unchanged: ac22543f8b00360e15e3617bb740b9578dbd0479a3b2ecdf5c553f6b967be69a.
- C2 packet tests: 11 passed.
