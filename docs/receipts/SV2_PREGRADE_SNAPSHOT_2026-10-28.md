# SV2_PREGRADE_SNAPSHOT (SIGNED 2026-10-28)

**Template:** ruling `30` §5. **Prepared by:** Claude, 2026-10-28, from `origin/test/Pai_baseline` at commit `737ab15`. **Checked by T0:** R-EVAL logs this file's sha256 before it issues any grading packet to SV2, CALIB included (PREREG `23` §6.2).

```
SV2_PREGRADE_SNAPSHOT
  method_snapshot      = build/PARAMS_SNAPSHOT_B0.json  sha256 9444703ef863a753f8382f40da57eb8ada9e24714456b74cc095de03690aa772
  source_tree_sha256   = 5d693c8250414f33e9ad7110fc668a571f85630b765771521ad0dc2c2f8e081f   (commit 199f7e6)
  partner_branch       = test/Pai_baseline @ 737ab15 (= 199f7e6 + partner commits 0590a6a, fb34e6b, 5d10f0f, 737ab15)
  partner_method_files = NONE   (verified: no change under src/ outside src/d4/demo/ between 199f7e6 and 737ab15)
  partner_other_files  = listed below (tests, demo shell, demo fixture)
  signed               = SV2 (partner) + SV1 (owner), date
```

## Partner files at `737ab15`

Hash = sha256 of the committed file content, computed as `git show 737ab15:<path> | sha256sum` (independent of local line endings).

| sha256 | Path |
|---|---|
| `39f83371741cc8af25adbdaf66f685fc3d31876f246359eaaf06d84bd1dc47be` | `src/d4/demo/README.md` |
| `2b4764ee0ab015966a6715ae6e04430c1c7cdc68db7d4722a1f6f6d9373d57f5` | `src/d4/demo/__init__.py` |
| `2cdd23d4f5cd6c3b3e4cb690ad16d560637767b9ca5b2a3cf129fcc0a5ebc82b` | `src/d4/demo/__main__.py` |
| `99945d85c85fbc31c0724d956fc64826802785b93c45f4381620abcb66bfa7b6` | `src/d4/demo/cli.py` |
| `e7684ba97051ab7e0a2b7eaa98b80631935c3021a8f9659d489a2d4109df395f` | `src/d4/demo/fixtures/pai_evidence.txt` |
| `65e369245c65590bb27a3a2db257a1b3fff75e1c2c37f348d5d8ca229c26272b` | `tests/independent/test_demo_shell.py` |
| `893c171325ba426b54b597d03e0e4c73bd102a138cc25566e3d3f94af3a33802` | `tests/independent/test_extract_pdf.py` |
| `c0590a7de3ff07c0a4cc02cedc7b49abe45d8c363764a45e9f98a290e77d1a0b` | `tests/independent/test_extract_xlsx.py` |
| `529c65ecb2b87b9837eb19cecab4c8c84a03799470e0b875194e8b69e409513b` | `tests/independent/test_stage1_extraction_contract.py` |
| `f1169796fc3af040e9c538d1acb0b0265662a1047fcbb72bfef6bff3936180fb` | `tests/independent/test_stage1_normalization.py` |
| `a3db9736b34f5aced078a2dcfb8816a95b8fffce0f37b54aad60c495c4758ce2` | `tests/independent/test_stage2_alignment.py` |
| `d3b36f62d102eab70f92483c10d17213d073050c6db9acafe192767c000a6bca` | `tests/independent/test_stage3_evidence.py` |
| `3360a8288554dea2f5ddc7af47f32567422eb6b2e00062bf2151ae672ca7e74c` | `tests/independent/test_stage4_patch.py` |
| `850d64d44dbf185964ccdde4ae0931cf34eb41b6d250e24bc4a176d8c634cc6f` | `tests/independent/test_stage4_policy.py` |
| `6e453d80cbe3e88319990efc32abb0cf2a044f44f8fbf7201c5ae1c70987c8af` | `tests/independent/test_stage5_b3.py` |
| `75cc0864752a334676c42bce8fa6bf2821ebd38df1b94f13448e4711543c9527` | `tests/independent/test_stage6_statistics.py` |
| `2b1f4a2ea4d587e55f0de7729287c31e90059bf864d02bedc133f12f4bf03b0d` | `tests/independent/test_stage7_mock_pipeline.py` |

Review notes in `reviews/` are reports, not method or test inputs, and are not listed.

## Declarations

**SV2 (partner):** "I authored no method code, parameter or prompt. The files above are all the code and fixtures I wrote up to commit `737ab15`. From the date below, I change no file under `src/d4/` except `src/d4/demo/`."

| Role | Name / initials | Date | Signature |
|---|---|---|---|
| SV2 (partner) | Pai | 2026-10-28 | Agreed; consent relayed by SV1 in the 10/28 session. Pai confirms by a reply or a commit on `test/Pai_baseline` referencing this file |
| SV1 (owner) | Dat | 2026-10-28 | Agreed (recorded by Claude on the owner's instruction, 10/28 session) |

Tests and the demo may continue after this date; they are not method parameters (ruling `30` §5).
