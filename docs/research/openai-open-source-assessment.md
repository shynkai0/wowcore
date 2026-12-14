# External open-source assessment — OpenAI GitHub

**Review date:** 2026-12-14  
**Scope:** Public repositories under [github.com/openai](https://github.com/openai), assessed for possible methodological or technical reuse in WOW-001.  
**Important:** This is a preliminary relevance assessment, not an endorsement of every manuscript or a validation of its scientific claims.

## 1. Highest-priority candidate: openai/math

Repository: https://github.com/openai/math  
License shown by GitHub: Apache-2.0  
Primary index: https://github.com/openai/math/blob/main/CONTENTS.md  
Formalization guide: https://github.com/openai/math/tree/main/lean

The repository describes itself as a collection of mathematical manuscripts and supporting proof artifacts. Its README reports 748 manuscripts in 379 families and approximately 42% of top-line results formalized in Lean. It explicitly warns that not all results are formalized and that unformalized manuscripts may contain issues; the collection should be treated as raw research material, not polished academic papers.

### Potentially relevant items

| Result | Subject | Possible use in WOW-001 | Relevance |
|---|---|---|---|
| 362 | Global smoothness for relativistic Vlasov–Maxwell | Mathematical reference for kinetic plasma / coupled particle-field PDEs, only if a justified plasma propagation or emission model is introduced | Conditional |
| 003 | Zero-free region for the Riemann zeta function | Example of formal analytic number theory; no direct role in radio-signal reconstruction | Low |
| 271 | Spontaneous magnetization in quantum Heisenberg ferromagnets | Quantum many-body mathematics; no direct connection to the Wow! observation established | Low |
| 376 | Computation in forced Navier–Stokes flows | Formal methods and PDE constructions; not a physical model of radio propagation or the Big Ear instrument | Low |

The Vlasov–Maxwell result has a corresponding Lean scope document at:
https://github.com/openai/math/blob/main/lean/docs/362.md

That document describes a formalization of global existence and uniqueness for a specified three-dimensional, one-species relativistic Vlasov–Maxwell system under stated smoothness, support, finite-energy, and Gauss-constraint assumptions. This is a theorem about that mathematical system. It is not a model of the Big Ear receiver, the interstellar medium along the signal path, or the source of the Wow! signal.

### Required verification before reuse

1. Pin the exact upstream commit and retrieve the relevant manuscript, Lean files, build configuration, and license.
2. Build the selected Lean target using the repository's stated comparator procedure and pinned toolchain.
3. Independently review the mathematical assumptions and theorem statement.
4. Identify the exact subproblem in WOW-001 to which the theorem or technique applies.
5. Keep upstream code separate from WOWCORE's own implementation; use an adapter or independently written model where appropriate.
6. Record attribution, license obligations, upstream version, local changes, tests, and reviewer decision.

No theorem should be cited as evidence for the origin of the Wow! signal merely because it is mathematically rigorous.

## 2. Other OpenAI repositories — procedural/tooling relevance

| Repository | What it provides | Possible role | Not a substitute for |
|---|---|---|---|
| https://github.com/openai/evals | Framework and registry for evaluating model/system behavior | Reproducible evaluation harnesses for analysis agents, extraction workflows, and report-generation checks | Scientific validation of physical models |
| https://github.com/openai/openai-cookbook | API examples and workflow patterns | Optional reference for orchestration or model-assisted literature workflows | Numerical/scientific libraries |
| https://github.com/openai/gym | Toolkit for developing and comparing reinforcement-learning algorithms | Only relevant if a future project genuinely needs an RL environment | Numerical PDE solvers, signal processing, or inference |

These are procedural or software-engineering candidates, not mathematical or physical evidence. They should be adopted only when a concrete project requirement justifies the dependency.

## 3. Recommended policy for external repositories

- Maintain an external dependency and research register with repository URL, license, pinned commit, purpose, relevant files, and local verification status.
- Prefer established scientific libraries for numerical work (for example NumPy, SciPy, Astropy, and domain-specific astronomy packages); use OpenAI repositories where they add a distinct method, formal proof, or evaluation workflow.
- Never import an entire repository simply because it is popular or authored by OpenAI.
- Do not use LLM-generated reasoning traces as proof. Formal verification, independent derivation, tests, and expert review are separate requirements.
- Treat every imported manuscript as a claim to be independently assessed, not an established fact.
- Keep the original upstream artifact immutable and store local adaptations in WOWCORE with provenance.

## 4. Decision

**Accepted for further investigation:** `openai/math`, specifically result 362 (relativistic Vlasov–Maxwell) as a conditional mathematical reference, not as a direct Wow! signal model.

**Deferred:** `openai/evals` for a later analysis-agent evaluation milestone.

**Not currently adopted:** `openai/gym` and `openai-cookbook`; no current WOW-001 requirement justifies adding them as dependencies.

No external repository is added as a runtime dependency by this assessment.
