# Verification Blind Spots in Financial AI Agents: Failure-First Thesis Audit

## Section A — Executive verdict

### Executive verdict

**CHARACTERIZATION-PROMISING, METHOD NOT YET JUSTIFIED**

The attached protocol correctly frames the scientific object as **the residual error that survives review**, rather than “build another verifier.” Its central hypotheses are reviewer residuals, observability gaps, correlated generator–reviewer failures, procedure/evidence/conclusion disconnects, repair regressions, and the difference between local partial scores and end-to-end reliability. fileciteturn0file0

The evidence now available is strong enough to justify a **small empirical gate**, but not yet a new architecture. FinancialAuditBench is unusually well matched to the question: it has 45 workpaper-completion tasks and 45 corresponding review tasks; review tasks begin from completed model workpapers and reuse the same engagement binder; CPA-reviewed rubrics and reference answers exist; the main study released 3,960 completion trajectories and 450 review trajectories; and a separate trajectory release currently lists 5,850 completion/review trajectories. citeturn36view0turn35search0turn40search0

More importantly, the benchmark already contains **problem-defining evidence**. Frontier completion agents achieve high partial-credit scores while strict correctness is much worse: the best model in the paper reaches 95.84% partial credit but only 69.17% strict pass, and its probability of passing the same task on all eight independent attempts falls to 44.44%. Auditor inspection identified recurring failures involving downstream effects, insufficient retrieval, inappropriate evidence sources, and proceeding despite missing required information. citeturn36view0 The paper's review experiment also reports that models improve workpapers on average while some individual workpapers become worse after review/correction. That directly supports the existence of **repair-induced regression**, though the paper does not provide the error-level decomposition your thesis needs. citeturn24view0

The major limitation is equally important: **FinancialAuditBench does not provide a confirmed exhaustive gold list of every error in each review artifact.** Its rubrics deliberately sample about ten checks per workpaper, and the authors explicitly warn that a passing workpaper may still contain errors outside the rubric. citeturn36view0 Thus the benchmark can support an excellent criterion-level “audit the auditor” study, but it cannot, without new annotation, support a claim such as “reviewers detect 73% of all errors in the workpaper.”

That distinction determines the recommendation. The strongest defensible thesis today is not yet “our new verification mechanism M beats existing verifiers.” It is:

> **Under controlled reviewer capability, which rubric-grounded errors survive financial workpaper review, which repairs regress previously correct content, and how does the residual change as the reviewer gains access to source evidence, execution traces, and deterministic state checks?**

No closest work I located measures that exact object in professional financial-agent work products. However, generic research already substantially covers individual components: observability-aware agent verification, trace verification, hybrid deterministic/LLM checking, process conformance, provenance representation, critic models, and correlated model errors. citeturn38academia51turn38academia50turn34search1turn33search0turn39search12turn38search14 That is why **method novelty must wait for Gate--1**.

### Research questions and hypotheses extracted from the protocol

The attachment contains six explicit hypotheses and several implicit decision hypotheses. fileciteturn0file0

| Scientific object | Extracted question | Current evidence status |
|---|---|---|
| **H1 — Review residual** | Do strong financial reviewers still leave false negatives on realistic work products? | **Existence supported; magnitude unresolved.** Review is not uniformly safe, but error-level FN rates have not been published. citeturn24view0 |
| **H2 — Verification observability** | Holding reviewer capability fixed, does artifact → source → trace → state/checker information reduce false acceptance or repair failures? | **Open in finance.** The official review setting already supplies supporting documents, but no controlled observability ablation was located. citeturn40search0turn38academia51 |
| **H3 — Shared blind spots** | Are same-family/similar generators and reviewers correlated in what they miss? | **Supported generically, untested on financial workpapers.** Large-scale work finds substantial correlated model errors; verifier research finds stronger-generator errors harder to detect. citeturn38search14turn38academia49 |
| **H4 — Procedure/evidence/conclusion disconnect** | Can a plausible final workpaper conceal a wrong procedure, wrong evidence chain, or invalid execution process? | **Strongly motivated, not yet measured as a reviewer residual.** FinancialAuditBench's auditor failure analysis contains closely related generator failures. citeturn36view0 |
| **H5 — Repair regression** | Can review catch an issue yet incompletely repair it or break previously correct work? | **Existence supported.** FinancialAuditBench reports individual post-review degradations; generic self-correction work also documents degradation without informative external feedback. citeturn24view0turn39academia48 |
| **H6 — Partial-score/reliability gap** | Can agents pass most local checks while remaining unacceptable end-to-end or unreliable across repeats? | **Clearly supported for generation.** >85% partial credit coexists with much lower strict pass and pass^8. citeturn36view0 |
| **Implicit — deterministic absorption** | Would formulas, workbook diffs, recomputation, and state checks eliminate most of the residual? | **Unknown and thesis-critical.** Spreadsheet failures make this a serious embarrassing baseline. citeturn35academia49 |
| **Implicit — evaluator completeness** | Is “missed error” identifiable from available gold? | **Only partially.** Official rubrics intentionally sample rather than exhaustively enumerate errors. citeturn36view0 |
| **Implicit — method headroom** | After strong LLM + deterministic baselines, is there enough residual for a new mechanism? | **Not established.** |
| **Implicit — characterization sufficiency** | If residuals are measurable but a method is not yet justified, is the characterization itself a thesis? | **Yes, conditionally:** if Gate--1 finds a substantial, reproducible residual with credible gold and useful explanatory factors. |

### Answers to the protocol's central decision questions

| Question | Answer |
|---|---|
| **Q1. Does a meaningful reviewer/verifier residual exist?** | **YES — existence is supported, magnitude is uncertain.** Review can fail to preserve correctness; the exact false-negative rate remains unmeasured. citeturn24view0 |
| **Q2. Which error classes dominate it?** | **Unknown for reviewed outputs.** Generator-side recurring classes are downstream-effect failures, insufficient retrieval, weak evidence-source evaluation, and failure to leave procedures open when evidence is unavailable. These must not be assumed to dominate post-review residuals. citeturn36view0 |
| **Q3. Does added observability help?** | **Unknown in financial workpaper review.** Generic GUI-agent research shows partial observability can materially impair verification, but that result does not transfer automatically to auditing. citeturn38academia51 |
| **Q4. Are there shared/correlated blind spots?** | **Yes generically; unknown financially.** ICML 2025 found substantial correlated errors across hundreds of LLMs, and verification work reports that strong generators can produce harder-to-detect errors. citeturn38search14turn38academia49 |
| **Q5. Can deterministic checking absorb most residuals?** | **Unknown.** This is a high-priority killer experiment, particularly for formulas, wrong-cell edits, recalculation, and preservation. |
| **Q6. Is the unresolved problem already substantially solved?** | **No direct absorption located.** Several fields solve pieces, but none located here jointly measures financial reviewer FN residual + repair + regression under controlled observability. |
| **Q7. What contribution remains?** | A controlled **verification-observability and repair-residual characterization/evaluation** on professional financial workpapers. |
| **Q8. Can characterization alone be thesis-worthy?** | **Yes**, if residual size, taxonomy, and observability effects survive strong reviewer/checker baselines. |
| **Q9. Is there method headroom?** | **Not yet demonstrated.** |
| **Q10. Cheapest decisive experiment?** | Score 20–30 erroneous workpapers before/after a fixed strong reviewer, require explicit findings before repair, and ablate artifact/source/trace/state information on the same artifacts. |

## Section B — Empirical failure map

The most important separation is between **measured evidence**, **qualitative evidence**, and **inference**. Generator failures are not automatically reviewer blind spots.

### Measured evidence

| Failure | Evidence | Dataset | Frontier? | Review survives? | Frequency/effect | Confidence |
|---|---|---|---|---|---|---|
| End-to-end completion failure despite high local score | Best completion result: 95.84% partial credit vs 69.17% strict pass. citeturn36view0 | FinancialAuditBench | Yes, 2026 frontier models | Not itself a review result | 26.67-point gap for best model | **High** |
| Repeated-run unreliability | Best model's pass^8 is 44.44%, versus 69.17% single-attempt strict pass. citeturn36view0 | FinancialAuditBench | Yes | N/A | Only 44.44% of tasks passed on all eight attempts for best model | **High** |
| Review-induced degradation | Authors report that review improves scores on average, but some individual workpapers obtain lower scores after correction. citeturn24view0 | FinancialAuditBench review tasks | Yes | **Yes: review itself can create/preserve failure** | Exact regression frequency not reported in the material retrieved | **High on existence; low on rate** |
| Spreadsheet debugging unreliability | Best overall agent reaches 34.89%; debugging accuracy can be as low as 12%; trajectory analysis identifies insufficient inspection and incorrect target-cell selection as dominant bottlenecks. citeturn35academia49 | SpreadsheetBench 2 | Yes | Not a reviewer experiment | Large task failure rate | **High** |
| Professional-finance workflow unreliability | GPT 5.1 Pro passes 38.4% of Finch workflows under human evaluation. citeturn35search2 | Finch | Yes | Not review-specific | Majority of workflows fail | **High** |
| Financial-spreadsheet dynamic correctness weakness | Strongest BlueFin models score below 50% average; evaluator uses 3,225 granular criteria and its LM judge reports α=0.826 against expert consensus and macro-F1 0.839. citeturn39academia49 | BlueFin | Yes | Not review-specific | Broad weakness, especially dynamic correctness | **High** |
| Strong-generator errors are harder to verify | Verification study across 12 reasoning/knowledge benchmarks finds errors from weak generators easier to detect than errors from stronger generators. citeturn38academia49 | Multi-benchmark | GPT-4o + 14 open models | Yes conceptually | Cross-benchmark effect | **Moderate–high, but non-finance** |
| Correlated model errors | In a study of >350 LLMs, models agreed 60% of the time when both were wrong on one leaderboard; architecture/provider contributed to correlation, and high-performing models remained correlated. citeturn38search14 | Multiple benchmarks | Broad | Supports H3, not direct review | Material correlation | **High, non-finance** |
| Trajectory localization gap | Strong models can detect trajectory-level risk yet fall below 35 Strict-F1 on risky-step localization. citeturn39academia50 | HINTBench, 629 trajectories | Yes | Reviewer/diagnostic setting | Large detection→localization gap | **Moderate–high, non-finance** |

### Qualitative or non-frequency evidence

| Failure | Evidence | Dataset | Frontier? | Review survives? | Frequency/effect | Confidence |
|---|---|---|---|---|---|---|
| Wrong downstream implications | Auditors observed cases where an agent changed a workpaper without propagating consequences correctly. citeturn36view0 | FinancialAuditBench | Yes | **Unknown** | Described as recurring; no class frequency | **High existence / low prevalence** |
| Insufficient evidence retrieval | Agents sometimes inspected the most obvious source and concluded information was unavailable even though another source contained it. citeturn36view0 | FinancialAuditBench | Yes | **Unknown** | Recurring qualitative class | **High existence / low prevalence** |
| Wrong evidentiary source | Agents sometimes relied on client-prepared evidence where stronger third-party evidence was required. citeturn36view0 | FinancialAuditBench | Yes | **Unknown** | Recurring qualitative class | **High existence / low prevalence** |
| Invalid completion despite missing evidence | Agents sometimes documented a procedure using whatever data were available instead of leaving it open when the required evidence was absent. citeturn36view0 | FinancialAuditBench | Yes | **Unknown** | Recurring qualitative class | **High existence / low prevalence** |

### What the evidence does and does not establish

The evidence **does establish** that high-capability financial agents generate professionally relevant failures, that local rubric success is a poor substitute for strict reliability, and that review/repair is not monotonically beneficial. citeturn36view0turn24view0

It **does not yet establish** that a specific class—wrong evidence, missing procedure, wrong target, or shared-model reasoning—is the dominant *post-review* blind spot. FinancialAuditBench's failure analysis was performed on generated workpapers, not on a complete census of reviewer misses. citeturn36view0

It also **does not yet establish** that trajectories help financial reviewers. VAGEN provides strong analogous evidence that passive observations can miss latent GUI state and that active access to additional state improves verification, but its target is GUI task completion, not financial evidence/procedure chains. citeturn38academia51 This is evidence **for running the experiment**, not evidence that H2 is already true in finance.

## Section C — Data / evaluator audit

### FinancialAuditBench

FinancialAuditBench is currently the best substrate, but it is **not a turnkey error-detection benchmark**. The distinction matters.

| Item | Available? | Exact source | Access condition | What it enables |
|---|---|---|---|---|
| Completion tasks | **Yes — 45** | Paper and official dataset card. citeturn36view0turn40search0 | Metadata browsable; bulk assets documented as private/authenticated | Generate new erroneous artifacts under controlled models |
| Review tasks | **Yes — 45** | Official dataset: completed model workpaper → review/correct. citeturn40search0 | Same gating caveat | Direct review experiments |
| Pairing completion ↔ review | **Yes** | `base_task_id` links review task to completion task; same binder is reused. citeturn40search0 | Dataset access | Matched task-level analyses |
| Starting blank workbooks | **Yes** | `tasks/` contains blank workbooks/templates. citeturn40search0 | Dataset access | Completion generation |
| Starting completed review workpapers | **Yes** | `review_tasks/` contains completed starting workbooks. citeturn40search0 | Dataset access | Natural model-generated review artifacts |
| Source documents / binder | **Yes** | `inputs/` contains supporting engagement documents; paper says each task supplies supporting documents. citeturn40search0turn36view0 | Dataset access | V1 artifact + source review |
| Audit plan / assessed risks | **Yes in task environment** | Paper describes these as task inputs. citeturn36view0 | Dataset access | Professional procedure context |
| Rubrics | **Yes** | Per-task rubrics; average ≈10 scored checks/workpaper. citeturn36view0turn40search0 | Dataset access | Criterion-level pre/post gold |
| CPA reference answers | **Yes, underlying rubric ground truth** | At least one CPA completed/reviewed each workpaper; senior auditor adjudicated/corrected answers. citeturn36view0 | Extent of directly exposed reference fields varies by rubric | High-quality scored-check oracle |
| Exhaustive gold error list | **No confirmed release** | Paper explicitly says rubric is a sample and pass does not imply error-free work. citeturn36view0 | Would require new annotation | **Cannot claim total error recall without augmentation** |
| Known injected errors | **Not established** | Review artifacts are described as completed model workpapers, not synthetic error injections. citeturn40search0 | — | Natural-error validity is potentially strong, but labels are weaker |
| Structured reviewer findings | **No confirmed field** | Official task goal is to review/correct workbook, not emit a canonical error list. citeturn40search0 | Must modify experimental protocol | Needed to separate detection from repair |
| Reviewer trajectories | **Yes** | Paper: 450 main review trajectories; trajectory dataset covers completion and review. citeturn36view0turn35search0 | Trajectory repository appears browsable/downloadable | Reviewer-behavior analysis |
| Completion trajectories | **Yes** | Main paper reports 3,960; released trajectory repository currently contains a larger 5,850 total completion/review trajectories. citeturn36view0turn35search0 | Trajectory repository | H2/H3 analysis if exact artifact linkage can be established |
| Tool traces | **Likely embedded in trajectories, but schema completeness not fully audited here** | Agent harness uses a bash execution tool and stores trajectories. citeturn36view0 | Verify during pilot | Potential V2 execution observability |
| Repaired final workbooks from published reviewer runs | **Not confirmed as a separate public corpus** | Review trajectories are released; task data contain starting workbooks. | Safest plan is to rerun review locally and retain outputs | Needed for exact cell/workbook diff |
| Official grader | **Yes** | Repository documents rubric grading and local verifier reports; semantic checks in public code are sent to an LLM judge. fileciteturn3file0L2-L2 fileciteturn5file0L2-L2 | Public code; task assets gated | Reproducible pre/post criterion scores |
| Repeated completion runs | **Yes — eight/model-task in main experiment** | Paper. citeturn36view0 | Published trajectories | Reliability and source-model sampling |
| Repeated review runs | **No in main experiment — one/model-task** | Paper reports ten models × 45 review tasks = 450. citeturn36view0 | New runs required for reviewer reliability | H1 repeated-run confidence |
| License | **MIT** | Official dataset card/repository. citeturn40search0 | Permissive once assets accessible | Thesis reproducibility |
| Practical access | **Partially gated** | The official card is publicly browsable and exposes 90-row metadata, but its own usage instructions state “the dataset is private” and require an authenticated account with access. citeturn40search0turn40search5 | **Access test is mandatory before thesis lock-in** | Potential hard blocker |

There is an apparent access oddity: Hugging Face's viewer exposes task metadata and reports a 30.8 MB repository, while the official README simultaneously instructs users to authenticate because the dataset is private. citeturn40search0turn40search5 Therefore the defensible statement as of **October 5, 2026** is: **metadata and some repository structure are publicly observable; frictionless bulk access to workbooks and source files is not guaranteed and should be treated as gated until the team successfully downloads the pinned task release.**

### Can the required paired unit actually be constructed?

| Desired element | Status | Scientific consequence |
|---|---|---|
| **erroneous artifact** | **Yes, after pre-grading.** Review tasks start from model-completed workpapers, or the team can generate its own from completion tasks. citeturn40search0 | Select only artifacts with ≥1 failed rubric criterion. Do **not** assume every static review artifact is erroneous. |
| **reviewer observation** | **Yes.** Run reviewer under controlled inputs and store structured findings + trajectory. | Straightforward once data access works. |
| **error detected/missed** | **Partially.** Rubric-failed criteria give criterion-level gold; there is no exhaustive error inventory. citeturn36view0 | Primary claims must be “rubric-grounded detection recall,” not “all-error recall.” |
| **repair** | **Yes if you run the review.** Save final workbook and compute before/after diff. | Detection and repair become separable. |
| **evaluator outcome** | **Yes.** Re-grade repaired workbook with the official grader. | Enables repair success, strict pass, and rubric regression. |
| **preservation of all previously correct content** | **Only partly.** Official passing criteria cover sampled regions; workbook-level diffs can detect modifications but not always judge their semantic correctness. | Need deterministic invariants or small manual adjudication set. |

**Bottom line:** the chain

`erroneous artifact → reviewer observation → repair → official evaluator`

is constructible now **if dataset access works**. The richer chain

`gold error → explicitly detected/missed → correct repair → no collateral damage`

requires a modest new experimental layer: explicit reviewer findings, pre/post criterion mapping, and preferably a manually adjudicated subset.

### Evaluator validity

FinancialAuditBench's evaluator has two major strengths. Its reference answers were completed and/or reviewed by CPA-licensed auditors, with senior-auditor adjudication, and the rubrics were subsequently checked against multiple model submissions. citeturn36view0 This is far stronger than an automatically generated judge with no professional validation.

Its major weakness is **coverage, not necessarily correctness**. The benchmark intentionally follows sampled workpaper review: about ten criteria per workpaper are checked, and the authors explicitly disclaim exhaustiveness. citeturn36view0 For your thesis, K24—evaluator completeness—is therefore one of the central threats.

A second issue is judge dependence. Public grading code sends semantic rubric checks to a configured LLM judge, while obvious missing/unchanged answers can fail directly. fileciteturn5file0L2-L2 Before treating small reviewer improvements as scientific effects, Gate--1 should manually audit a sample of grader decisions and rerun any stochastic semantic judging configuration if applicable.

### Other serious substrates

| Dataset | What is established | Value for this thesis | Main limitation |
|---|---|---|---|
| **Finch / FinWorkBench** | 172 composite professional finance/accounting workflows, 384 tasks, 1,710 spreadsheets and 27M cells; GPT 5.1 Pro passes 38.4% under human evaluation. Peer-reviewed in Findings of ACL 2026. citeturn35search2 | Strong **external professional-finance validity** for agent unreliability | Not shown to provide paired erroneous-artifact → reviewer → repair units; do not reopen FinchAudit around it. |
| **SpreadsheetBench 2** | 321 workflow tasks including debugging; authentic business data; best overall 34.89%; debugging can be 12%; wrong-target selection and insufficient inspection dominate trajectory failures. 2026 arXiv preprint. citeturn35academia49 | Excellent generalization substrate for wrong-target, inspection, formula/reference and destructive-edit classes | Not itself an audit-review benchmark; gold/trajectory asset details need a separate access check before depending on it. |
| **BlueFin** | 131 professional financial spreadsheet tasks, 3,225 granular criteria, human-validated LM judge; open-source harness/dataset claimed by authors. 2026 arXiv preprint. citeturn39academia49 | Strong evaluator-validation precedent and financial-spreadsheet external test | Completion/manipulation/comprehension, not paired reviewer blind spots |
| **FinancialAuditBench trajectories** | Separate release lists 5,850 completion/review trajectories, 453 MB. citeturn35search0 | Strongest trace substrate if exact artifact↔trajectory mapping is retained | Public release contains more trajectories than the 4,410 main-paper experiments, so composition must be mapped before analysis. |

The mismatch between the paper's **3,960 + 450 = 4,410** main trajectories and the trajectory repository's current **5,850** total is not evidence of a problem; it most likely reflects additional runs/releases. But the extra 1,440 trajectories must not be silently treated as repeated review trials without verifying their configuration. citeturn36view0turn35search0

## Section D — Closest-work collision matrix

### Problem-defining versus problem-solving work

This distinction changes the novelty judgment.

**Problem-defining work** demonstrates that agents fail, that verification is difficult, or that information/state matters. FinancialAuditBench, Finch, SpreadsheetBench 2, BlueFin, HINTBench, Variation in Verification, and Correlated Errors mostly strengthen the thesis premise. They do not by themselves solve the proposed residual.

**Problem-solving work** proposes a mechanism that could absorb the contribution: CriticGPT-style critics, VAGEN's active verification, VeryTrace's structured hybrid verifier, VerifyMAS's full-trajectory verification, and classical conformance checking. Those are the works against which a future *method* contribution would have to establish a non-trivial delta. citeturn39search12turn38academia51turn38academia50turn39academia51turn34search3

### Closest-work matrix

| Work | Year/Venue | Input | Target | Information available | Method | Evaluation | What overlaps | What remains |
|---|---|---|---|---|---|---|---|---|
| **FinancialAuditBench** citeturn36view0 | 2026, arXiv preprint | Audit binder + workpaper; review starts from model-completed workpaper | Completion and review | Supporting documents and task instructions | Frontier agent benchmark + CPA rubrics | Sampled rubric checks; strict/partial pass | **Direct domain/task collision**; review and correction already exist | No error-level reviewer FN decomposition; no controlled V0–V3 observability ablation; no same-vs-cross reviewer analysis |
| **Finch** citeturn35search2 | 2026, Findings ACL | Enterprise spreadsheets/PDFs/artifacts | Long professional finance workflows | Authentic workspace information | Agent benchmark, expert annotations | Human + automated workflow evaluation | Real finance workflow reliability | No “audit the auditor,” no paired repair study |
| **SpreadsheetBench 2** citeturn35academia49 | 2026, arXiv | Complex multi-sheet business workbooks | Generation/debugging/visualization | Spreadsheet environment + agent interactions | Unified spreadsheet-agent scaffold | Task accuracy + trajectory taxonomy | Debugging, wrong targets, insufficient inspection, traces | No reviewer false-acceptance or detection→repair separation |
| **BlueFin** citeturn39academia49 | 2026, arXiv | Professional financial spreadsheets | Synthesis/manipulation/comprehension | Workbook/task context | Agent benchmark + granular rubric judge | 3,225 criteria; expert-validated judge | Financial spreadsheet evaluation and evaluator validity | No review residual or observability study |
| **Variation in Verification** citeturn38academia49 | 2025, arXiv | Generator solutions | Correct/incorrect verdict | Candidate solution, no reference answer | Generative verifier analysis | 12 benchmarks, 14 open models + GPT-4o | Directly supports verifier-generator capability-gap hypothesis | No financial artifact, procedure, evidence provenance or repair |
| **Correlated Errors in LLMs** citeturn38search14 | 2025, ICML | Outputs from >350 LLMs | Error-correlation measurement | Model predictions | Large-scale correlation analysis | Two leaderboards + hiring task | Direct H3 evidence that model errors are correlated | Not conditional on generator→reviewer pair; no artifact correction |
| **LLM Critics / CriticGPT** citeturn39search12 | 2024, OpenAI research | Model-written code answer | Find bugs to assist a reviewer | Candidate output | Critic model trained to produce critiques | Human reviewers with/without critic | AI-assisted review can expose otherwise missed errors | Code-centric; no source-evidence/procedure/trajectory observability |
| **Large Language Models Cannot Self-Correct Reasoning Yet** citeturn39academia48 | 2023/24, reasoning study | Initial model answer | Self-review/revision | No informative external feedback | Intrinsic self-correction | Reasoning benchmarks | Direct warning that review/revision can degrade correctness | Not agentic finance; no external evidence/tools |
| **VAGEN / Agentic Reward Modeling** citeturn38academia51 | 2026, arXiv | GUI trajectory/environment | Verify task completion | Visual/trajectory information + active environment probes | Tool-using verifier actively inspects latent state | OSWorld-Verified, AndroidWorld | **Closest conceptual collision to H2**: passive observability can be insufficient | GUI reward verification, not financial workpaper review/repair; no evidence/procedure chain |
| **VeryTrace** citeturn38academia50 | 2026, arXiv | Natural-language reasoning trace | Localize and repair errors | Full structured trace | DSL + deterministic checks + targeted LLM audits | Math, robotics, kinship | Strong collision with “structured trace + hybrid verifier” as a generic method | Assumes formalizable reasoning trace; no professional artifacts/evidence provenance |
| **HINTBench** citeturn39academia50 | 2026, arXiv | Long agent trajectories | Risk detection, step localization, failure type | Full trajectory | Benchmark/diagnostic evaluation | 629 trajectories | Demonstrates trajectory-level detection can be easier than localization | Safety-centric; no workpaper repair/evaluator |
| **VerifyMAS** citeturn39academia51 | 2026, arXiv | Multi-agent full trajectory | Failure attribution | Full multi-agent logs | Verify explicit failure hypotheses against trajectory | Aegis-Bench, Who&When | Global trajectory errors missed by local logs; hypothesis verification | Multi-agent failure attribution, not financial artifact correctness |
| **Process-mining conformance checking** citeturn34search3turn34search1 | Seminal 2012 onward, peer-reviewed | Event log + reference process | Detect/quantify execution deviations | Explicit execution trace + process model | Trace/model alignment and multi-perspective conformance | Formal conformance metrics | **Potential absorption of procedural compliance** once procedures and traces are formalized | Financial workpaper requirements are partly natural-language, evidentiary and judgment-based; formal process models do not appear for free |

### Collision judgment

**Closest direct collision = VAGEN for the observability hypothesis, with VeryTrace as the strongest collision against a generic “structured trace + deterministic/LLM verification” method.** citeturn38academia51turn38academia50

Neither, however, studies a reviewer correcting professional financial artifacts where correctness depends jointly on audit obligations, evidence quality, spreadsheet state, procedure execution, and preservation of already-correct work.

Classical process mining is an even more important warning against superficial novelty. Conformance checking already compares observed traces with normative process models and can diagnose missing, extra, misordered, or data-inconsistent activity. citeturn34search1turn34search3turn34search7 Therefore:

> “Represent audit procedure as a graph and compare the trace to it” is **not sufficient novelty**.

Likewise, provenance itself is mature infrastructure: the W3C PROV family standardizes representations for entities, activities, agents and derivations. citeturn33search0turn33search7 Therefore:

> “Add a provenance graph” is **not sufficient novelty**.

The scientific residual that survives these collisions is narrower:

> **Controlled measurement of financial reviewer blind spots and repair regressions as a function of what evidence about the work product and its execution is observable, with the reviewer held fixed and with official task-level evaluation.**

I did not locate a paper that performs this exact experiment on professional financial-agent work products.

**Defensible residual, if any = financial reviewer-residual characterization under controlled observability, including detection/repair separation, preservation/regression, error-class concentration, and later generator–reviewer correlation.**

## Section E — Theory / architecture synthesis

### What verification of a financial agent actually requires

Financial workpaper verification is not one binary “is the answer correct?” problem. PCAOB AS 1215 makes the underlying professional structure explicit: audit documentation records the procedures performed, evidence obtained, and conclusions reached; it supports review; and it must also capture information inconsistent with significant conclusions. citeturn33search3 That makes procedure, evidence and provenance more than explanatory niceties—they are part of what makes an audit conclusion professionally supportable.

```mermaid
flowchart LR
    O[Audit obligation / assertion] --> P[Required procedure]
    P --> E[Evidence selected and inspected]
    E --> X[Tool action / computation]
    X --> R[Recorded result]
    R --> C[Conclusion]

    T[Execution trajectory] -. establishes what happened .-> P
    T -. tool calls / state .-> X
    V[Provenance] -. source identity / derivation .-> E
    D[Deterministic state checks] -. recomputation / workbook invariants .-> X
    D -. preservation / destructive edits .-> R

    C --> A[Professional acceptance]
    E --> A
    P --> A
```

The key implication is that a correct-looking conclusion can coexist with an invalid process. That is not unique to LLMs; classical process conformance and provenance systems have addressed analogous questions for decades. citeturn34search3turn33search0 What is potentially new is demonstrating which of these hidden dimensions **actually explain frontier financial reviewers' residual failures**.

| Verification layer | What must be checked | FinancialAuditBench observability | Main unresolved issue |
|---|---|---|---|
| **Output correctness** | Required fields/results correct | Sampled by rubric | Not exhaustive |
| **Numerical correctness** | Arithmetic, formulas, totals, reconciliations | Some rubric coverage; workbook can also be recomputed | How much can deterministic checks absorb? |
| **Evidence grounding** | Result supported by appropriate source | Source binder + some rubric criteria; generator failures explicitly include weak source selection. citeturn36view0 | Does reviewer inspect the decisive evidence? |
| **Procedural compliance** | Required procedure actually performed | Instructions exist, but rubric does not necessarily encode every procedure step | Final artifact may not prove performance |
| **Execution correctness** | Tool acted on correct file/sheet/range/state | Potentially visible in trajectory | Not part of published review ablation |
| **Provenance** | Which source/entity produced a value | Binder plus trajectory can potentially reconstruct it | No standardized provenance layer confirmed |
| **Trajectory validity** | Sequence of inspections/actions makes sense | Trajectories are released. citeturn35search0 | No gold trace of the only acceptable execution path |
| **Completeness** | Nothing required was omitted | Partly rubric-sampled | Major K24 risk |
| **Preservation / non-regression** | Correct regions remain correct after repair | Can compare pre/post rubric + workbook diff | Semantic correctness outside rubric remains unclear |
| **Final decision validity** | Conclusion is professionally supportable | Rubric samples conclusions | May require judgment beyond deterministic state |

### Observability ladder

The attachment's V0–V4 ladder is scientifically useful because it transforms a vague “better verifier” question into an information experiment. fileciteturn0file0

**V0 — artifact only:** can expose obvious arithmetic, formula, documentation and internal-consistency defects, but cannot establish whether the correct external evidence was inspected.

**V1 — artifact + sources:** corresponds closely to FinancialAuditBench's official review setting: the reviewer receives a completed workpaper and its supporting binder. citeturn40search0 This is important because any residual observed here already survives “just give the reviewer the source documents.”

**V2 — V1 + exact generator trajectory/tool calls:** can reveal skipped evidence, wrong file selection, wrong cell targets, stale state, invalid procedural path, or a coincidentally correct answer reached through an unacceptable method.

**V3 — V2 + deterministic state checks:** adds high-precision signals such as workbook recalculation, formula/reference validity, before/after cell diffs, expected-sheet invariants, checksum/source identity, and preservation checks. This is the strongest embarrassing baseline for a proposed LLM-specific verifier.

**V4 — maximal lawful deployment information:** should be considered only after V0–V3. It may include environment snapshots or organizational metadata that would actually exist in deployment. Do not use information the production reviewer could not legally or operationally access.

VAGEN supports the *general* premise that verification can fail under partial observability and improve when a verifier can probe additional state. citeturn38academia51 It does **not** answer which V-level matters for financial audits.

### Baseline status

Here, **CLEARED** means existing evidence already shows the phenomenon survives the baseline at least at the level needed to justify further testing; **TRIGGERED** means the baseline is a credible candidate-killer that must be run; **UNTESTED** means current evidence is insufficient.

| Baseline | Status | Assessment |
|---|---|---|
| **B0 no reviewer** | **CLEARED** | Strong completion agents make real rubric failures; strict pass remains far below perfect. citeturn36view0 |
| **B1 strong direct reviewer** | **CLEARED at coarse task level; error-level effect unmeasured** | Review improves average results but can also degrade individual workpapers. citeturn24view0 |
| **B2 reviewer + checklist** | **UNTESTED** | Gate--1 should use a strong checklist prompt to avoid discovering mere prompt weakness. |
| **B3 reviewer + full sources** | **CLEARED at coarse level** | This is already close to the official review setting; review is not monotonically safe. citeturn40search0turn24view0 |
| **B4 reviewer + complete trajectory** | **UNTESTED** | Central H2 experiment. |
| **B5 independent stronger reviewer** | **UNTESTED** | Must control reviewer capability before making shared-blind-spot claims. |
| **B6 cross-model reviewer** | **UNTESTED** | Generic error-correlation evidence makes this scientifically important. citeturn38search14 |
| **B7 deterministic validation** | **TRIGGERED** | Could absorb formulas, references, wrong-target, recomputation and preservation failures. |
| **B8 hybrid deterministic + LLM** | **TRIGGERED** | Likely strongest embarrassing engineering baseline. VeryTrace demonstrates the generic viability of this pattern. citeturn38academia50 |
| **B9 oracle upper bound** | **UNTESTED / partial oracle only** | CPA rubric gives an oracle for sampled criteria, not the full artifact. citeturn36view0 |

### Topic-killer audit

The most consequential killers are not novelty crowding. They are **K7 identifiability, K12/K24 evaluator artifacts/completeness, K3 deterministic absorption, K4/K6 strong reviewer capability, K16 deployment information availability, and K23 gold construction**.

| Killer | Current judgment | Consequence |
|---|---|---|
| **K1 phenomenon existence** | **Mostly cleared** | Review regression is already observed; residual magnitude still needs measurement. |
| **K2 downstream value** | **Plausible but not experimentally cleared** | PCAOB documentation/review requirements make procedure/evidence failures professionally consequential. citeturn33search3 |
| **K3 trivial deterministic rule** | **Triggered** | Could kill a method if residual is mostly formula/cell/state errors. |
| **K4 strong direct LLM** | **Triggered** | Must use a strong reviewer and strong prompt. |
| **K5 generic baseline** | **Triggered** | Critic, trace verifier, and hybrid-verifier work exists. citeturn39search12turn38academia50 |
| **K6 stronger model/context** | **Triggered** | Do not confuse a weak reviewer with a structural blind spot. |
| **K7 identifiability** | **Strongly triggered** | No exhaustive error inventory. |
| **K8 generic-problem collapse** | **Currently survivable** | Finance contributes a distinctive procedure–evidence–workpaper acceptance structure, but only if measured, not merely asserted. |
| **K9a direct collision** | **No absorbing collision located** | VAGEN/VeryTrace are close method families, not the same scientific experiment. |
| **K9b mechanical A+B composition** | **Triggered for any method proposal** | “LLM + provenance/process mining” is insufficient by itself. |
| **K10 prospective predictability** | **Not central yet** | Relevant only if later predicting which artifact needs escalation. |
| **K11 natural-data validity** | **Reasonably strong** | Review workpapers are model-completed artifacts, but engagement binders are synthetic. citeturn40search0turn36view0 |
| **K12 evaluation artifact** | **Triggered** | Sampled rubrics and semantic judge require validation. |
| **K13 engineering/data burden** | **Acceptable for characterization** | 20–30 tasks is feasible if assets download; exhaustive gold creation is not. |
| **K14 mature-library absorption** | **Triggered for process/provenance methods** | Process-mining and PROV ecosystems already exist. citeturn34search0turn33search0 |
| **K15 stronger-model scale transfer** | **Untested** | Gate needs at least one genuinely strong reviewer. |
| **K16 deployment information** | **Partly cleared** | Source documents and system trajectories are realistic if the organization logs them; hidden benchmark gold is not. |
| **K17 cost relevance** | **Manageable for pilot, uncertain at scale** | Do not optimize cost before proving phenomenon. |
| **K22 baseline fidelity** | **Triggered** | Reviewer prompts/tools must reflect realistic access, not handicapped settings. |
| **K23 gold/oracle construction** | **Strongly triggered** | Primary gold should initially be rubric criteria, with a manually adjudicated subset. |
| **K24 evaluator completeness** | **Strongly triggered** | This is arguably the largest current validity threat. |

The killer audit therefore **does not kill the thesis direction**. It kills premature method claims.

## Section F — Candidate topics

Only three candidates survive. The first is substantially stronger than the other two.

### Verification Observability Gaps in Financial Audit Agents

| Field | Proposal |
|---|---|
| **Problem in one sentence** | Determine whether a fixed strong reviewer misses or misrepairs materially different sets of financial-workpaper errors depending on whether it sees only the artifact, supporting evidence, the generator's execution trace, or deterministic state checks. |
| **Input** | An erroneous FinancialAuditBench workpaper, task/procedure instructions, and incrementally exposed source/trace/state information. |
| **Output** | Explicit error findings followed by a repaired workbook. |
| **Exact scientific object** | The conditional residual \(P(\text{error survives review} \mid \text{error class}, \text{observability condition})\), plus repair-induced regression. |
| **Contribution type** | **Characterization + evaluation** initially; potentially hybrid method later. |
| **Closest papers** | FinancialAuditBench, VAGEN, VeryTrace, process conformance. citeturn36view0turn38academia51turn38academia50turn34search3 |
| **Exact delta** | Same professional financial artifact and same reviewer under controlled information ablations; separately measure detection, repair, strict pass and preservation. None of the closest works located performs this combination. |
| **Why finance matters technically** | Audit acceptance depends not only on final values but on documented procedures, appropriate evidence and conclusions; PCAOB standards explicitly link those elements. citeturn33search3 |
| **Dataset** | Primary: FinancialAuditBench. External validation: selected SpreadsheetBench 2 or BlueFin cases if accessible and semantically compatible. citeturn35academia49turn39academia49 |
| **Evaluator** | Official pre/post rubric scorer; workbook deterministic diff/recalculation; small manually adjudicated subset. |
| **WITH-M** | Later only: reviewer receives the specific additional observation mechanism that Gate--1 proves valuable. |
| **WITHOUT-M** | Same reviewer, same prompt, same artifact, without that observation. |
| **Strongest embarrassing baseline** | Full source documents + explicit checklist + deterministic workbook/state report. |
| **Main fatal risk** | Added observability provides little incremental value, or residual failures turn out to be mostly rubric/evaluator artifacts. |
| **1–3 day falsification gate** | 20–30 erroneous artifacts × V0/V1/V2/V3 with one fixed reviewer, pre/post official grading. |
| **Kill criterion** | V1 strong reviewer repairs ≥95% of scored errors with near-zero regression, or V3 deterministic checking absorbs nearly all remaining residual, or reviewer differences are smaller than evaluator uncertainty. |
| **Expected contribution if positive** | First controlled financial-agent verification study showing *which information* makes otherwise invisible workpaper failures verifiable. |
| **Scientific value if negative** | Still useful: demonstrates that extra trajectory/state visibility does not materially beat artifact+source review, preventing an unjustified trace-verification method thesis. |

This is the **strongest candidate** because it directly tests the attachment's central theory without assuming a preferred architecture.

### Shared Generator–Reviewer Blind Spots in Financial Workpaper Review

| Field | Proposal |
|---|---|
| **Problem in one sentence** | Test whether review failure depends systematically on generator–reviewer pairing after controlling reviewer capability and the exact erroneous artifact. |
| **Input** | Trace-linked erroneous workpapers produced by multiple model families. |
| **Output** | Error findings and repairs from same-family, cross-family, and heterogeneous reviewers. |
| **Exact scientific object** | Conditional reviewer FN/regression rates as a function of generator–reviewer identity and error class. |
| **Contribution type** | **Characterization / robustness** |
| **Closest papers** | Correlated Errors in LLMs; Variation in Verification. citeturn38search14turn38academia49 |
| **Exact delta** | Those works establish generic error correlation and capability effects; this study would test whether correlation manifests as professional financial reviewer blind spots on the **same artifact**. |
| **Why finance matters technically** | The object is a persistent spreadsheet/evidence artifact rather than an isolated QA answer; reviewers must reason about procedures, evidence provenance and preservation. |
| **Dataset** | FinancialAuditBench completion tasks, with new generator runs preferred so source model and exact trace are known. |
| **Evaluator** | Same rubric-grounded pre/post pipeline as Candidate 1. |
| **WITH-M** | Heterogeneous/cross-model reviewer or ensemble, only if correlation is demonstrated. |
| **WITHOUT-M** | Fresh reviewer from generator's model family. |
| **Strongest embarrassing baseline** | Simply use the strongest available reviewer regardless of family. |
| **Main fatal risk** | Apparent same-family effects disappear after controlling for raw reviewer capability. |
| **1–3 day falsification gate** | On 15–20 identical erroneous artifacts, compare a same-family reviewer and one capability-matched cross-family reviewer. |
| **Kill criterion** | Generator–reviewer identity contributes no stable effect beyond reviewer accuracy and error difficulty. |
| **Expected contribution if positive** | Finance-grounded evidence that reviewer diversity changes which errors survive, not merely average accuracy. |
| **Scientific value if negative** | Strongly useful negative result: undermines fashionable but weak “independent model reviewer” assumptions and redirects the thesis to information/evaluator design. |

This candidate should **not** be the first experiment. Error difficulty and reviewer strength are major confounders, and FinancialAuditBench's static review artifacts do not yet give a fully audited provenance map linking each starting workpaper to its generating model/trajectory.

### Repair Regression and Preservation in Financial Spreadsheet Review

| Field | Proposal |
|---|---|
| **Problem in one sentence** | Quantify when a reviewer fixes one workpaper problem while leaving it incomplete or damaging previously correct regions. |
| **Input** | Partially correct financial workpaper + evidence + review instruction. |
| **Output** | Repaired workpaper plus explicit intended edit set. |
| **Exact scientific object** | Repair transition matrix: fail→pass, fail→fail, pass→pass, pass→fail at criterion and artifact levels. |
| **Contribution type** | **Characterization + evaluation**, potentially a preservation method later |
| **Closest papers** | FinancialAuditBench review experiment; intrinsic self-correction; spreadsheet debugging benchmarks. citeturn24view0turn39academia48turn35academia49 |
| **Exact delta** | Make repair regression a first-class dependent variable and distinguish detection from editing/preservation. |
| **Why finance matters technically** | Financial workbooks contain cross-sheet dependencies and professional documentation; an ostensibly local correction can alter totals, formulas, evidence links or conclusions. FinancialAuditBench explicitly observed downstream-effect failures during generation. citeturn36view0 |
| **Dataset** | FinancialAuditBench; SpreadsheetBench 2 as generalization if its debugging gold is usable. |
| **Evaluator** | Official rubric transition + workbook diff + deterministic invariants. |
| **WITH-M** | Only after characterization: repair-preservation contract limiting allowed changes and validating postconditions. |
| **WITHOUT-M** | Unconstrained reviewer correction. |
| **Strongest embarrassing baseline** | Simple before/after diff + recomputation + revert changes outside identified error regions. |
| **Main fatal risk** | Regression rate is tiny under a strong current reviewer, or simple deterministic change control essentially solves it. |
| **1–3 day falsification gate** | Re-review 20–30 erroneous/partially correct artifacts and measure all rubric pass→fail transitions. |
| **Kill criterion** | <2–3 reproducible regressions across the pilot, or nearly all regressions are caught by trivial diff/invariant rules. |
| **Expected contribution if positive** | A credible benchmark/evaluation result showing review must optimize both correction and preservation. |
| **Scientific value if negative** | Narrows the problem: reviewers miss errors but generally do not damage correct content, simplifying subsequent verification design. |

The third candidate is attractive for an undergraduate thesis because it is concrete and demonstrable, but its **method headroom is lower**: ordinary change-control and spreadsheet invariants may absorb much of it.

## Section G — Ranking

### Qualitative ranking

**First: Verification Observability Gaps.** It best satisfies the failure-first philosophy. It has direct professional relevance, a controllable independent variable, a plausible causal experiment, strong generic collision literature to position against, and no need to invent a new mechanism before evidence exists. Its main weakness is the incompleteness of rubric gold.

**Second: Repair Regression and Preservation.** The phenomenon already has direct support in FinancialAuditBench, and the before/after nature produces a strong demo. The downside is that a simple deterministic preservation layer may make the “method” part trivial. As a characterization thesis, however, it remains defensible.

**Third: Shared Generator–Reviewer Blind Spots.** Scientifically interesting and supported by generic literature, but harder to identify causally. Reviewer capability, problem difficulty, model family, provider and source-model provenance can all confound the result. citeturn38search14turn38academia49 It should be a secondary analysis after the review pipeline works.

### Numerical ranking

Scores are 1–10, where **higher collision-risk score means better novelty defensibility / lower risk**, and **higher infrastructure score means easier infrastructure**.

| Criterion | Observability gaps | Repair regression | Shared blind spots |
|---|---:|---:|---:|
| Scientific importance | 9 | 8 | 8 |
| Novelty defensibility | 8 | 7 | 7 |
| Strength of existing empirical phenomenon | 7 | 8 | 6 |
| Evaluator validity | 6 | 7 | 6 |
| Dataset access | 6 | 6 | 6 |
| Method headroom | 7 | 5 | 7 |
| Demo quality | 9 | 9 | 7 |
| Finance relevance | 10 | 10 | 9 |
| Two-student feasibility | 8 | 9 | 6 |
| Publication potential | 8 | 7 | 8 |
| Collision defensibility | 7 | 7 | 6 |
| Infrastructure simplicity | 7 | 8 | 5 |
| **Total / 120** | **92** | **91** | **81** |

The near tie between the first two is deliberate. Repair regression is easier and already observed, while observability has greater scientific headroom. For the thesis-selection decision, **observability wins because a positive result can explain *why* review fails; repair regression primarily characterizes what happens after editing.**

## Section H — Gate--1 design

### Objective

The cheapest decisive experiment should answer three questions before any architecture is built:

1. Does a **strong source-grounded reviewer** leave a substantial rubric-grounded residual?
2. Does review cause non-trivial **pass→fail regression**?
3. Does information unavailable in the final artifact—especially the exact trajectory/state—reduce that residual enough to justify deeper research?

### Experimental unit

Use **24 erroneous workpapers**, ideally four from each of the six FinancialAuditBench engagement binders, spanning multiple workpaper types. FinancialAuditBench has six synthetic engagements and 45 completion/review pairs, making that stratification feasible if access succeeds. citeturn36view0turn40search0

The cleanest design is **not** to depend on undocumented provenance of the static review artifacts. Instead:

1. Run one fixed strong **generator** on completion tasks.
2. Save its workpaper **and exact trajectory**.
3. Score each workpaper using the official grader.
4. Retain tasks with at least one failed rubric criterion until approximately 24 erroneous artifacts are collected.

That creates an indisputable mapping:

```mermaid
flowchart LR
    T[Completion task + binder] --> G[Fixed generator]
    G --> A[Erroneous artifact]
    G --> R[Exact trajectory/tool record]

    A --> S0[Pre-review rubric score]
    A --> C0[C0 artifact only]
    A --> C1[C1 + source evidence]
    A --> C2[C2 + exact trajectory]
    A --> C3[C3 + deterministic state report]

    C0 --> P0[Findings then repair]
    C1 --> P1[Findings then repair]
    C2 --> P2[Findings then repair]
    C3 --> P3[Findings then repair]

    P0 --> E[Same post-review evaluator]
    P1 --> E
    P2 --> E
    P3 --> E
```

### Conditions

Hold **reviewer model, reasoning budget, system prompt, checklist, task instructions and output schema fixed**.

| Condition | Reviewer information | Scientific purpose |
|---|---|---|
| **C0** | Workpaper + procedure/task instruction only | Artifact-level verification |
| **C1** | C0 + full supporting binder/evidence | Source-grounded review; closest to official review setting |
| **C2** | C1 + **exact generator trajectory/tool trace** | Test whether process observability exposes otherwise invisible errors |
| **C3** | C2 + deterministic checker report | Strong hybrid baseline / upper practical condition |

Use **fresh independent conversations/runs for every condition**. Do not let C0's analysis leak into C1–C3.

Use a **B2-quality reviewer prompt**—explicit professional checklist, instructions to preserve correct work, and permission to leave an issue unresolved when evidence is insufficient. This makes a surviving residual stronger than one found using a weak generic “check this spreadsheet” prompt.

### Separate detection from repair

This is essential. Do not allow the model to silently edit first.

Before touching the workbook, require a structured finding record:

```text
artifact_accept: true/false

findings:
  - location:
    error_type:
    claim_or_value:
    supporting_evidence:
    why_incorrect:
    proposed_repair:
    confidence:
```

Then start a second phase in the same condition and permit repair.

This yields three separable variables:

**detection** → did it recognize the error?

**repair** → did a detected error become correct?

**regression** → did a previously correct criterion become incorrect?

Without that separation, an unchanged error could mean either “reviewer never saw it” or “reviewer saw it but failed to fix it.”

### Gold definition

Primary gold should be deliberately narrow:

> **A Gate--1 gold error is a failed official FinancialAuditBench rubric criterion in the pre-review artifact.**

This gold is defensible because CPA-licensed auditors participated in ground-truth preparation and senior review. citeturn36view0 It is also explicitly **not exhaustive**, because the benchmark samples workpaper content. citeturn36view0

For 6–8 artifacts, create a **secondary adjudication set** by manually inspecting the workpaper, binder, rubric, reviewer finding and before/after diff. The purpose is not to create a full new benchmark in three days; it is to estimate how often the rubric-level analysis misses obvious collateral errors.

### Metrics

Primary metrics:

\[
\text{Detection Recall} =
\frac{\text{gold failed criteria explicitly identified}}
{\text{gold failed criteria}}
\]

\[
\text{Repair Success} =
\frac{\text{pre-fail criteria that become post-pass}}
{\text{pre-fail criteria}}
\]

\[
\text{Repair Regression} =
\frac{\text{pre-pass criteria that become post-fail}}
{\text{pre-pass criteria}}
\]

\[
\text{False Acceptance Rate} =
\frac{\text{erroneous artifacts declared acceptable}}
{\text{erroneous artifacts}}
\]

Also report:

- detection precision;
- strict task pass after repair;
- percentage of erroneous artifacts with **any residual scored error**;
- error-type-specific recall;
- preservation of rubric-covered correct regions;
- number and scope of workbook modifications;
- critical-error recall if a defensible critical subset can be designated.

Do not reduce everything to average partial credit. FinancialAuditBench itself demonstrates why this can be misleading: models can exceed 85–95% partial credit yet fail strict end-to-end acceptance much more often. citeturn36view0

### Statistical analysis

With 24 artifacts and four within-artifact conditions, use paired estimates rather than pretending the 96 reviews are independent.

Report:

- paired absolute differences;
- bootstrap confidence intervals clustered by artifact;
- artifact-level McNemar tests for false acceptance/strict pass where appropriate;
- criterion-level analyses with artifact-clustered uncertainty;
- raw transition matrices, not only p-values.

Twenty-four artifacts is **not sufficient to estimate small effects precisely**. It is enough for the purpose of Gate--1: falsifying a large, thesis-worthy premise.

### Success criteria

These are **prospective thesis gates**, not claims from prior literature.

Proceed with the characterization thesis if the strong C1 reviewer shows at least one of:

- **≥20% artifact-level false acceptance**, or
- **≥15% of pre-failed rubric criteria remain failed**, or
- repair regression occurs on **≥5% of previously passing criteria**, or
- a clearly recurring residual class appears across **at least five artifacts and two workpaper/task types**.

Consider method headroom established only if C2 or C3 gives a meaningful improvement such as:

- **≥10 percentage-point absolute reduction** in residual-error rate, or
- **≥20% relative reduction** in false negatives,

without increasing regression by more than roughly 3–5 percentage points.

The exact threshold may be refined after seeing base rates, but it must be specified before comparing candidate mechanisms.

### Failure / kill criteria

Stop pursuing the central verification-blind-spot thesis if:

**First**, a strong C1 reviewer repairs ≥95% of rubric-grounded errors, has false acceptance ≤5%, and produces essentially no regression.

**Second**, the remaining failures are overwhelmingly mechanical and C3's straightforward deterministic validation eliminates roughly ≥90% of them. In that case the scientific answer is “use conventional spreadsheet validation,” not “invent a financial verifier.”

**Third**, the official evaluator cannot reliably distinguish pre/post correctness on the cases driving the result. A residual smaller than evaluator uncertainty is not a thesis signal.

**Fourth**, the residual consists only of heterogeneous one-off mistakes with no reproducible explanatory structure.

**Fifth**, the team cannot obtain lawful bulk access to the task workbooks and engagement binders. The official dataset currently describes those assets as private/authenticated despite public metadata. citeturn40search0

### Confound controls

Do not vary reviewer model across C0–C3. Otherwise “trajectory helps” is confounded with capability.

Do not use different erroneous artifacts across conditions.

Do not disclose official rubric answers to the reviewer.

Do not let C3's checker silently repair the workbook; it should provide **observations**, then the same reviewer acts on them.

Do not select only spectacular failures. Selection criterion should simply be “≥1 pre-review rubric failure,” followed by binder/workpaper stratification.

Do not count the reviewer's own prose claim “fixed” as success. Re-run the external evaluator.

Do not infer “trajectory information is useful” merely because C2 generates longer critiques. The dependent variable is gold error detection/repair.

Do not test same-model versus cross-model in the first observability experiment. That introduces a second causal factor. H3 comes only after the C0–C3 pipeline works.

### What Gate--1 should produce after one to three days

The minimum useful artifact is one table:

| Task | Initial failures | C0 detected/repaired | C1 detected/repaired | C2 detected/repaired | C3 detected/repaired | New regressions |
|---|---:|---:|---:|---:|---:|---:|

plus one transition matrix for each condition:

| Before \ After | Pass | Fail |
|---|---:|---:|
| **Pass** | preserved | **regression** |
| **Fail** | **repaired** | residual |

That is enough to make the thesis decision. No agent framework, graph database, RL pipeline, fine-tuning setup, or new verifier architecture is needed yet.

## Section I — Final advisor recommendation

### Plain answers

**Should you continue this direction?**  
**Yes—but only through Gate--1, not yet as a method-building project.** FinancialAuditBench makes the question substantially more defensible than a generic “LLM verification in finance” thesis because it provides professional review tasks, model-generated starting artifacts, source binders, CPA-designed evaluation, and trajectories. citeturn36view0turn40search0turn35search0 The current evidence is sufficient to spend a few days measuring the residual, not sufficient to commit months to a new architecture.

**What should you study first?**  
Study **the reviewer residual under controlled observability**. Specifically, establish the pre-review error set, force explicit detection before editing, measure post-review repair/regression, and compare artifact-only versus source-grounded versus trace/state-informed review while holding reviewer capability fixed.

**What should you not build yet?**  
Do not build a multi-agent reviewer, knowledge/provenance graph, process-verification DSL, RL verifier, evidence graph, cross-model ensemble, or “audit agent verifier” framework. VAGEN, VeryTrace, process mining and W3C PROV already demonstrate that active state verification, hybrid trace checking, process conformance and provenance representation are mature ideas in neighboring settings. citeturn38academia51turn38academia50turn34search3turn33search0 A finance-flavored recombination is not enough.

**What evidence would change this recommendation?**  
Three outcomes would change it. A near-zero C1 residual would end the direction. A large C1 residual that vanishes under simple deterministic C3 checks would redirect the thesis toward classical validation rather than a new AI method. A large, repeatable residual that is specifically reduced by trace/provenance/procedure information that deterministic checks cannot capture would justify designing a targeted mechanism.

**Which single candidate is strongest?**  
**Verification Observability Gaps in Financial Audit Agents: a controlled artifact–evidence–trajectory–state study.**

**What is the best contribution currently?**  
A **characterization study with a strong evaluation contribution**. A method becomes justified only after Gate--1 identifies a dominant residual and demonstrates that one type of unavailable/underused information has genuine downstream value.

### The most important unresolved assumptions

The first unresolved assumption is **data access**. The benchmark card is publicly browsable but explicitly describes bulk task access as private/authenticated. citeturn40search0 Until a team member successfully downloads the pinned workbooks, binders and rubrics, dataset access remains a real feasibility risk.

The second is **gold completeness**. CPA-designed rubrics are credible for their chosen criteria but intentionally do not certify the whole workpaper. citeturn36view0 Therefore a thesis must either restrict its claim to “rubric-grounded errors” or create a modest expert-adjudicated subset.

The third is **reviewer-output availability**. Published review trajectories exist, but a separately packaged corpus of final repaired workbooks and canonical structured reviewer findings was not confirmed in the primary materials audited here. The safe experimental design is to run reviewers yourself and preserve every pre/post artifact.

The fourth is **trace alignment**. The trajectory repository has more trajectories than the main paper's reported primary experiments. citeturn35search0turn36view0 Before retrospective analysis, map model, task, attempt and artifact identity exactly. For the cleanest causal study, generating your own trace-linked artifacts is preferable.

The fifth is **finance specificity**. Audit documentation genuinely has a procedure→evidence→conclusion structure under professional standards, so finance is more than a cosmetic dataset choice. citeturn33search3 But the thesis earns this claim only if the residual is concentrated in those layers. If all failures reduce to ordinary formula errors and wrong cells, the contribution collapses toward generic spreadsheet verification.

### Prioritized source list

**Highest priority: direct substrate and evaluator**

FinancialAuditBench's 2026 paper is the primary problem-defining source: 90 tasks, completion/review structure, CPA-backed rubrics, eight-run reliability experiment, failure taxonomy, and review study. It is currently an **arXiv preprint**, not treated here as peer-reviewed. citeturn36view0

The official FinancialAuditBench Hugging Face release is the primary source for task pairing, completed review workpapers, binder/rubric paths, licensing and the present access restriction. citeturn40search0turn40search5

The official trajectory release is the primary source for the currently listed 5,850 completion/review trajectories. citeturn35search0

The public benchmark code is important for reproducing the grader rather than treating model scores as opaque outputs. fileciteturn3file0L2-L2 fileciteturn5file0L2-L2

**Highest priority: finance/spreadsheet external validity**

Finch is the strongest peer-reviewed evidence in this review that frontier agents remain unreliable on authentic spreadsheet-centric finance/accounting workflows; it appeared in **Findings of ACL 2026**. citeturn35search2

SpreadsheetBench 2 is a major 2026 preprint for end-to-end spreadsheet workflows, especially because debugging failures include insufficient inspection and wrong-target selection. citeturn35academia49

BlueFin is important for its professional financial-spreadsheet tasks and, particularly, its explicit validation of an LLM-based granular evaluator against expert judgments. citeturn39academia49

**Highest priority: verification collision literature**

Variation in Verification is the most direct source here for the hypothesis that errors from stronger generators can become harder for a verifier to detect. citeturn38academia49

Correlated Errors in Large Language Models, published at **ICML 2025**, is the strongest source located for the premise that cross-model diversity does not automatically eliminate shared errors. citeturn38search14

VAGEN is the strongest 2026 collision with the **observability** idea: passive judging can miss latent state and a verifier can benefit from actively exposing it. It is a preprint and operates in GUI-agent environments rather than finance. citeturn38academia51

VeryTrace is the strongest collision with a future **structured trace + deterministic/LLM hybrid verifier**. Its existence is a reason not to claim that architecture as novel without a finance-specific unresolved residual. citeturn38academia50

CriticGPT provides a strong older precedent that targeted critics can improve human review of model-generated errors, but it is code-oriented rather than financial. citeturn39search12

HINTBench and VerifyMAS are important 2026 sources for trajectory-level verification and localization/failure-attribution difficulty. citeturn39academia50turn39academia51

**Highest priority: non-LLM foundations**

PCAOB AS 1215 is the clearest official justification for treating procedure, evidence, documentation and conclusion as separate verification layers in financial auditing. citeturn33search3

Process-mining conformance work establishes that trace-versus-procedure checking is a mature field and must therefore be used as a baseline rather than repackaged as novelty. citeturn34search3turn34search1turn34search7

The W3C PROV recommendations establish that general provenance modeling and interchange are already standardized; a provenance graph alone is not an AI-method contribution. citeturn33search0turn33search7

The decision boundary is therefore unusually clear: **do not search for Method M yet. First demonstrate, on approximately two dozen paired financial workpapers, that a strong source-grounded reviewer leaves a substantial, reproducible, evaluator-credible residual; then determine whether trajectory/state observability explains and reduces that residual.** If that gate succeeds, there is a defensible thesis. If it fails, it will have failed cheaply, for the right scientific reason.