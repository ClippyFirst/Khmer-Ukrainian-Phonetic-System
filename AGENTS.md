# Agent instructions — Khmer → Ukrainian research system


## Read before changing code

- Treat [docs/MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md](docs/MASTER-EXECUTION-PLAN-AND-CHAT-HANDOFF.md) as the canonical task ledger and continuation record.
- Reconcile changes with [docs/repository-audit.md](docs/repository-audit.md), [docs/romanization-to-ukrainian-matrix.md](docs/romanization-to-ukrainian-matrix.md), [docs/evidence.md](docs/evidence.md), and the existing source/rule registries before adding modules or data.
- Reuse the current Python/browser parsers, fixtures, data tables and tests. Do not create a parallel engine to avoid extending an existing contract.

## Linguistic and output invariants

The phonetic route is:

`Khmer orthography → structural analysis → Khmer phonology → IPA → Ukrainian target adaptation → Ukrainian practical orthography`.

- IPA is the inspectable boundary between source phonology and Ukrainian adaptation. Do not independently generate phonetic Ukrainian output from Khmer graphemes.
- The BGN/PCGN orthographic romanization route is separate. It must not be used to infer IPA, register, vowel quality or pronunciation, and must not fall back to the IPA adapter.
- Preserve consonant series, coeng/subscript structure, register shifters, syllable boundaries, source spans, spaces, punctuation and Unicode normalization status.
- Every input unit must be represented in output or explicitly marked unsupported/uncertain. Never silently drop source text or invent a complete sentence result.
- Distinguish project Ukrainian proposals from established Khmer phonology and from an official Ukrainian standard. Do not invent IPA, lexical gold, sources, accuracy scores or license permissions.
- Shared structural/regression fixtures are not independently adjudicated lexical IPA gold. Keep accuracy unmeasured while such gold is absent.

## Status and verification

Use `DONE_VERIFIED`, `PARTIAL`, `TODO`, `BLOCKED`, and `DEFERRED` consistently with the master handoff. A test file is not evidence until the relevant test passes on the exact final commit.

- For new or ambiguous work, establish the intended outcome, audience, why and observable success criteria before designing; inspect existing project context first. Ask only questions whose answers would materially change the deliverable. Do not add process or intermediate-approval gates when the user has explicitly authorized autonomous one-pass execution.
- At GREEN, run the repository's full project test command even if the task named only a focused test file. Report every failure observed; a focused passing test is not a green project suite.

Relevant commands (run those configured by the repository):

```bash
python -m pytest -q
npm run check
npm run build
```

Inspect generated artifacts and built relative asset paths when changing data or web code. A green CI run proves only the checks it actually executes; it does not establish linguistic accuracy, expert adjudication, manual visual QA or accessibility unless those checks are explicitly included.

## Branches and review

- Start from current `main` on a clearly named task branch. Preserve unrelated branches and work.
- Inspect open PRs and compare their diffs with current `main` before porting or merging. Do not merge diverged layout snapshots wholesale.
- Prefer focused changes, test-first regressions, root-cause fixes, existing interfaces and the smallest complete diff.
- Update the canonical handoff and audit in place. Do not claim completion while acceptance criteria or external evidence remain open.
- Do not force-push, delete user branches, change repository settings, publish releases, or invent a project license.

## Adopted engineering references

Methodological references only; do not add them as runtime dependencies or copy their repositories wholesale:

- [obra/superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7) — test-first work, explicit plans, root-cause debugging, review and evidence before completion.
- [mattpocock/skills](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d) — behavior-focused tests, clear interfaces, test seams and source-backed research.
- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/96608e078b2d5ea607c5c3b8b5a54d1c1fba6846) — Ponytail current main: trace the real code path and data flow, map entry points and expected load before repository-level audit, review beyond the diff, preserve trust-boundary validation/data-loss handling/accessibility, test branching/parser/security logic, and report skipped checks and residual risk.

When these references conflict with the existing project contract or the user's explicit requirements, follow the project contract and user requirements.

**Reviewed 2026-11-04:** Superpowers v7.0.2/current main (`22f0b463e7a5e579904dd6211a520321035526f7`); mattpocock/skills release v1.3.2 (`d1478fcb140db0b93c0c8df17bcfd311844749d0`) and current main snapshot (`4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`); Ponytail v5.3.3 release (`7801d061243d7b753bad0e0b3c057cd250b11755`) and current main snapshot (`96608e078b2d5ea607c5c3b8b5a54d1c1fba6846`) were checked against upstream. The Ponytail post-release change inspected is a README/product-list addition, not a change to the adopted audit methodology. Adopt explicit plans, true RED/GREEN TDD and full-suite verification; composable skills and two-axis standards/spec review; code-flow mapping and minimal complete diffs that preserve security, data integrity and accessibility. These are methodology references only, not runtime dependencies.



## Methodology source refresh — 2026-11-04

- Rechecked all four upstream references. Unlazy remains at `16671491f6679ad9378f52604d3bc2415b4120c7`; mattpocock/skills at `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`; Ponytail at `96608e078b2d5ea607c5c3b8b5a54d1c1fba6846`.
- Superpowers v7.0.2 was reviewed against v7.0.1. Adopted full-suite verification at GREEN and intent-first design with fewer, outcome-changing questions. Did not import harness plugins, helper scripts or the SDD runtime. The default explicit design-approval ceremony is not imposed when a user has already authorized autonomous one-pass execution.

## Whole-message adversarial benchmark requirements

Every parser, romanizer, phonetic adapter, CLI and browser change that can affect user text must be exercised at the complete-message boundary, not only with isolated syllables. Extend the existing canonical fixtures; do not create a parallel corpus.

- Include realistic mixed messages with multiple supported units, unsupported/foreign-script units adjacent to supported ones, ASCII and native numerals, punctuation, ordinary and repeated whitespace, tabs, LF/CRLF, and relevant Unicode format controls. Add script-extension characters that belong to a broader Unicode block but not to the target language inventory.
- Include malformed and ambiguous sequences, combining-mark order variants, repeated/illegal modifiers, long messages, and paired minimal contrasts. Each case must state the exact property under test and expected local/global status.
- Assert that every source unit is represented or explicitly marked unsupported; never silently delete, normalize away, reorder or merge source material. Verify reconstruction under the repository's declared normalization contract, including source spans and separator preservation where the API exposes them.
- An unsupported unit must not erase or downgrade valid neighboring units unless the public contract explicitly requires whole-input rejection. Check both local and aggregate status.
- Run the same canonical cases through Python and browser/service entry points wherever both exist. Keep runtime-specific expected shapes separate while sharing the input and semantic contract.
- Maintain separate datasets for (1) Unicode/source-integrity probes, (2) structural/phonological regression cases, and (3) independently adjudicated lexical IPA gold. Only the third may enter accuracy denominators; never infer IPA or Ukrainian output for adversarial cases without a scoped, source-located reference.
- For external G2P comparisons, pin engine/version/model/profile, retain immutable raw output and errors, record mapping/model/data hashes and license provenance, and score only on held-out independent gold. Inter-engine agreement and successful execution are diagnostics, not correctness.

Before accepting a new adversarial fixture, review whether its expected result is independent of the implementation and whether the test would fail if a source unit were dropped, a boundary changed, or uncertainty were silently converted into a confident output.


## Review and evidence refinements

- Separate final review into (1) specification/acceptance compliance and (2) repository standards, conventions, and maintainability. Read applicable `CONTRIBUTING.md`, coding-standards files, and adjacent patterns before judging style; do not let a standards review weaken explicit product or linguistic requirements.
- A RED result is valid only when the intended assertion fails for the intended reason. If using mutation-based diagnosis, inspect the diff against a pristine baseline and confirm the mutation actually changed the relevant code; a no-op edit is not evidence.
- Before filing issues or preparing PRs, follow repository templates and identify the filer accurately. Never present agent-generated text as human-authored; leave owner-authored sections for the owner.
- Do not force-remove a worktree or discard untracked files to make cleanup succeed. Inspect the files and preserve, relocate, commit, or delete them only with explicit owner direction.


## Methodology application — 2026-11-02

The repository now keeps its own domain glossary, GitHub issue-tracker instructions and source-verified codebase map under version control. Use these as context for the composable engineering skills; do not install external repositories as runtime dependencies or duplicate their whole skill trees. Apply Superpowers for scoped plans, RED/GREEN TDD and verification; apply Matt Pocock's codebase-design, research and two-axis review principles; apply Ponytail's real-flow audit, minimal complete change and residual-risk reporting. Linguistic evidence, corpus rights and fail-closed contracts always take precedence.


## Completion gates and task decomposition — 2026-11-04

The project also adopts selected completion-discipline practices from [Leonxlnx/unlazy](https://github.com/Leonxlnx/unlazy/tree/16671491f6679ad9378f52604d3bc2415b4120c7), reviewed at upstream commit `16671491f6679ad9378f52604d3bc2415b4120c7` (source reports 2.1.0; the inspected main snapshot is pinned here for reproducibility). This is a methodology reference, not an installed tool or runtime dependency.

- Before a substantial change, turn each acceptance-changing requirement into an observable ledger item. Reuse the canonical master handoff and existing completion register; do not create a competing task ledger.
- A runnable acceptance item names the exact command or hosted workflow, the expected result, and the evidence location. A manual item names the reviewer/evidence required and remains open until that evidence exists.
- Decompose only along real dependency and file-ownership boundaries. Do not parallelize overlapping writes or invent agent handles, branches, test results, or review evidence. Keep checks sequential unless independence and isolation are demonstrated.
- Re-run the relevant checks on the exact final commit, including checks previously marked complete when their inputs or dependencies changed. A previous green run is not evidence for a later tree.
- Distinguish implementation success from terminal handoff: an external blocker may be precisely documented, but it must never be represented as a successful acceptance gate.
- Review every command and script before execution. A declared command is not safe merely because it appears in a ledger; it runs with the available environment and permissions.

The existing repository status vocabulary remains authoritative: `DONE_VERIFIED`, `PARTIAL`, `TODO`, `BLOCKED`, and `DEFERRED`. Do not copy Unlazy's checker, hooks, approval store, or orchestration runtime into this project without a demonstrated need; the current GitHub Actions, canonical handoff and test infrastructure remain the source of execution evidence.


## Single-active-branch and integration policy

- Keep `main` as the canonical integration branch and use one clearly named task branch as the active workspace for a task.
- Before integrating another branch, compare its exact head with current `main`, inspect its complete diff and tests, and establish whether its changes are already present, superseded, conflicting or genuinely unique.
- Do not create an octopus merge of every branch tip. A branch can be behind and diverged, contain obsolete snapshots, or duplicate already merged work; ancestry alone is not acceptance evidence.
- Merge or port only independently useful changes whose acceptance criteria and exact-head verification are satisfied. Keep evidence-limited research as research, not runtime authority.
- Do not delete or force-update historical branches as part of routine consolidation. Archive/delete only after confirming no unique work remains and the repository owner explicitly authorizes the destructive cleanup.
- When the connected environment cannot run local commands, use exact-head hosted CI evidence where available and state the local-verification limitation; never imply a command ran locally.

See [the documentation index](docs/README.md) and [methodology references](docs/agents/methodology-references.md).


## Karpathy Guidelines — implementation discipline

Adopt the selected practices from [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2/skills/karpathy-guidelines) (upstream main snapshot `2c606141936f1eeef17fa3043a72095b4765b9c2`). This is a methodology reference, not a project dependency or a wholesale skill import.

- **Think before coding:** inspect the actual call path, project contracts and existing work; state consequential assumptions in the handoff. Ask only when an answer changes the deliverable. Under an explicit autonomous-work instruction, resolve ordinary choices from repository evidence rather than pausing for approval.
- **Simplicity first:** implement the smallest complete change that satisfies the acceptance criteria. Do not add speculative abstractions, configuration, dependencies, error paths or unrelated cleanup.
- **Surgical scope:** every changed line must trace to the task. Preserve adjacent conventions and unrelated work; clean up only artifacts introduced by this change.
- **Goal-driven execution:** express each required outcome as an observable acceptance item, use regression-first tests for behavior changes, and iterate until the relevant full suite and integration checks pass on the exact final head.
- **Review twice:** check both specification/linguistic-contract compliance and repository maintainability. Report unsupported cases and residual risks without converting them into guessed outputs.

Unlazy's selected completion discipline remains complementary: reuse the canonical handoff, define observable checks before substantial execution, inspect commands before running them, and reverify evidence on the exact final commit. Keep checks sequential unless independence is demonstrated. Do not copy Unlazy's checker, approval store, hooks or orchestration runtime; GitHub Actions and the existing repository test/audit infrastructure remain authoritative.

These practices do not relax source provenance, licensing, typed-IPA boundaries, profile scope, uncertainty preservation or fail-closed behavior. They do not authorize fabricated phonetic values or unrequested external data acquisition.
