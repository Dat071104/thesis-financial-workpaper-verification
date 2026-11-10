# Study 3 design note: training our own verifier

> **Author:** Claude (plan owner), 2026-11-10.
>
> **Status:** a design note under master plan v4.2 §5. It refines Study 3 and does not replace it. It is **not** a registration: the binding version is written and frozen before any training data is generated. Numbers marked "proposal" are placeholders until then.
>
> **Depends on:** the P-GEN-1 spike (PC-4). If the spike ends F-GOLD or F-GEN, Study 3 does not run.
>
> **Labels:** V = checked by me; R = reported; I = my judgement.

## 1. Question

Can a small open-weight model learn to **fix when the evidence supports a change, keep what is correct, and abstain when the evidence is not enough**, better than its untrained base, and how close does it get to a fixed frontier reviewer on the same task?

"Close to frontier" means close on this defined task, with the same evidence and output format. It is not a claim about general reasoning.

## 2. Task and data

**Input:** the task text, the evidence pack as displayed (the spike's payload format) and the draft value.

**Output:** `{verdict: SUPPORTED | WRONG | UNRESOLVED, corrected_value, citations: [record ids]}`.

**Three kinds of training case, all needed.** Without the last two the model learns to over-correct:
- a wrong draft (a natural error by an open preparer model);
- a correct draft;
- evidence that is not enough (operand records removed by a deterministic rule; the right output is UNRESOLVED).

**Labels come from the generator's retained world**, never from a model. The corrected value, the citations and a structured computation (operands and expression) are all produced from lineage and the gold templates.

**The share of wrong drafts in training (π_train) is fixed and reported.** A model trained at 50% wrong and used where 10% are wrong will over-flag.

**Hidden gold never enters a prompt, a tool output or a retrieved context**, at training time or at test time.

## 3. Arms

| Tier | Arm | Trained on | Purpose |
|---|---|---|---|
| **A, required** | BASE | nothing (same prompt and schema) | What the pretrained model can already do |
| **A, required** | GOLD-SFT | gold targets from lineage | What exact gold buys. **The main arm** |
| B, conditional | NAIVE-KD | teacher outputs, unfiltered | How much teacher error is passed on |
| B, conditional | VERIFIED-KD | teacher demonstrations that pass verification | Whether verified demonstrations add anything over gold |

**Order:** BASE and GOLD-SFT first. Tier B becomes official only if the supervisor requires a teacher–student method (open decision OD-S3-1, §9). Otherwise it is an optional extension after Tier A is complete.

**Reference rows, no training:** always ACCEPT; the fixed frontier reviewer; EIR (from Study 2b, where the targets are shared); the teacher model itself if Tier B runs.

**Verification filter for VERIFIED-KD.** A teacher demonstration is kept only if all three hold:
1. its verdict and value equal the gold;
2. every cited record passes the frozen evidence checker;
3. its stated computation, recomputed from the cited operands, gives its stated value. The teacher is asked for operands and an expression in a structured form so that this check is deterministic.

A right final answer does not show that the reasoning was right, which is why checks 2 and 3 exist.

**Cases the teacher gets wrong are not dropped.** They are the hardest cases, and dropping them would leave the student with easy examples only. They are kept with the gold target from lineage. The filter funnel is reported by case kind, template family and preparer.

**No assumption about the student's limit.** A student can end below or above its teacher. Both are measured.

**Optional reinforcement stage (GRPO):** unchanged from v4.2, and the first thing to cut.

## 4. Models and licences

| Role | Candidates | Licence |
|---|---|---|
| Smoke test (local, 4 GB GPU) | Qwen3-1.7B | Apache-2.0 (R: external review, official card) |
| Main backbone | Qwen3-8B; Qwen3.5-9B | Apache-2.0 (Qwen3-8B: R, official card per the external review; Qwen3.5-9B: V, official card metadata, searched 10 Nov) |
| Preparers and teacher | Open-weight models only (DeepSeek, Qwen class) | See below |

- **Backbone choice:** made on VAL only, before any TEST item is seen, and recorded. Check first that 4-bit LoRA training of the candidate fits the free GPU at the measured pack length (the spike reports that length).
- **Thinking mode** is fixed one way for training and for testing. Mixing the two changes behaviour.
- **DeepSeek API outputs may be used for training.** V: the DeepSeek Open Platform Terms list "training other models (such as model distillation)" among permitted uses; a version effective 29 Apr 2026 repeats it. An aggregator site reports a restriction in an older DeepSeek model licence; I could not confirm it. Therefore: use the official API, and save a dated copy of the terms in the repository before the first call.
- **No GPT or Claude output enters any training data.** This includes rewrites of, and feedback on, training examples. Frontier API models take part in evaluation only.
- Tooling: Hugging Face TRL (`SFTTrainer`) with PEFT LoRA and 4-bit quantisation. No custom trainer.

## 5. Splits and tests

All splits are fixed by seed list before any binder is generated. Seed ranges are in PC-4.

| Test | What it shows | Claim it allows |
|---|---|---|
| T1: unseen binders, seen template families | Generalisation over companies and seeds | Synthetic, in-distribution |
| T2: an unseen template family | Generalisation beyond the formulas seen | Synthetic, structural. Dropped and disclosed if the spike ends NARROW |
| T3: an unseen preparer | Independence from one model's error signature | Synthetic, across preparers |
| T4: FAB DEV | Transfer to the original benchmark | Exploratory only. Eight tasks cannot support a generalisation claim |

- **VAL** is a fixed set of binders inside the TRAIN range. Checkpoints and hyperparameters are chosen on VAL only.
- **Teacher and preparer:** at least the T3 drafts come from a preparer that is neither a training preparer nor the teacher.
- **Shared table with Study 2b.** The Study 3 models may be scored on the Study 2 TEST targets, which gives one table with R, F, E and the trained models at no API cost. This is allowed only if the Study 3 protocol, checkpoint rule and analysis are frozen before the Study 3 work sees any TEST item. If that cannot be shown, the fresh cohort (7,480,051–7,480,250) is used.

## 6. Controls

**Shortcut reliance** (the model answers from the draft, not the evidence):
- **Draft-only probe:** a model given the draft without the evidence. Accuracy above chance shows artefacts in the data that a model can exploit. It is not proof of leakage.
- **Draft swap:** same evidence, the draft replaced by another plausible value. The verdict should follow the evidence.
- **Evidence swap:** the evidence of another case. The output should not be SUPPORTED.

**Leakage** (checked separately): no gold-store field or identifier in any payload; TRAIN, VAL and TEST worlds disjoint by seed and by world hash; no metadata that reveals the label.

## 7. Outcomes and the "close to frontier" criterion

**Reported for every arm and reference row:** fix rate on wrong-draft targets; break rate on correct-draft targets; unresolved rate; supported success (right verdict, right value, citations pass the checker); U(π) at the two anchors of PC-6; cost and latency per target. Accuracy alone is never reported: always-ACCEPT scores well on accuracy while missing every error.

**Breakdowns:** by test (T1–T4), template family and preparer, with binder-level uncertainty. Model-only and model-plus-checker results are reported separately.

**Criterion (proposal):** the trained model is called "close to the frontier reviewer on this task" only if, **on the hardest registered synthetic test available** (T2, otherwise T3):
1. its supported success is at least 90% of the comparator's, and
2. its break rate exceeds the comparator's by no more than a registered margin (proposal: 5 percentage points).

Limits on that statement:
- It is a target, not a forecast.
- T1 is not used for it. A fine-tuned model and a frontier model may both sit near 100% in-distribution, and the comparison would then mean nothing.
- The absolute gap and its interval are always shown. If the interval is too wide to decide, the verdict is "inconclusive".
- A clear gain over BASE that is not paid for by a higher break rate is a valid result even if the criterion is missed.

## 8. Vietnamese

No Vietnamese fine-tuning. If the validity records are in the context, the task reduces to comparing dates, which the deterministic check of RQ4-VN already does. If they are not, the task cannot be solved from clause families that are disjoint from the test set. The generated Vietnamese training set (VN-TRAIN in v4.2 §3) is therefore not built unless this is reopened.

VN-EVAL stays the test set of RQ4-VN. The trained model may be run on it as an exploratory diagnostic, with the same input and output as arms A2b and A3. Such a result is never described as the model having learned Vietnamese law. No model writes or edits a Vietnamese answer key.

## 9. Order of work and open decisions

- **3a** (build the training data from the TRAIN range, smoke-test the 1.7B model locally, run the §6 controls; $0): starts when the spike ends PASS or NARROW **and** the Study 3 registration is frozen. It does not wait for Study 2 to finish.
- **3b** (main 8–9B runs, GPU time): after the core is secured (Study 2/2b GO decision taken, RQ4 frozen).

| ID | Open decision | Who |
|---|---|---|
| OD-S3-1 | Does the supervisor **require** a trained model, and a teacher–student method in particular? If a trained model is required, Tier A can no longer be the third item in the v4.2 cut order, and 3b is scheduled as committed work. If teacher–student is required, Tier B becomes official | Owner asks the supervisor |
| OD-S3-2 | Frontier comparator: the settled backbone (`gpt-6-luna`) or the Study 2 reviewers | Plan owner, at registration |
| OD-S3-3 | Final values of the 90% ratio, the break-rate margin and π_train | Plan owner, at registration |
