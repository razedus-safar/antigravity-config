# Antigravity prompt library

Use the commands only when supported by your current Antigravity surface, version, and plan. For any non-trivial task, keep the plan/review gate enabled.

## 1. New project — discovery only, no code

```text
/plan /grill-me
I want to build: [describe the product idea and the problem it solves].

Act as a product discovery team and senior software architect. Do not create files, scaffold, install packages, generate application code, or make configuration changes during this discovery phase.

First inspect the current workspace. If it is empty, treat it as greenfield; if not, map the existing codebase and preserve working behavior.

Guide me through the decisions that materially affect the product, asking one focused question at a time. Do not ask questions that can be answered by inspecting the repository or official documentation.

Produce:
1. Problem statement, users, jobs-to-be-done, and product goals.
2. In-scope and out-of-scope features; MVP vs later releases.
3. User journeys, roles, permissions, and key edge cases.
4. Functional requirements and measurable acceptance criteria.
5. Non-functional requirements: security, privacy, reliability, performance, accessibility, scale, maintainability, cost, and operational needs.
6. Research findings for relevant technologies and services, based on current official documentation. Compare at least two viable options where a real choice exists.
7. Recommended stack and architecture, with trade-offs, costs, risks, and rejected alternatives.
8. Data model, API/integration boundaries, deployment topology, and major failure modes.
9. Initial threat model and privacy considerations.
10. Delivery milestones, dependencies, test strategy, definition of done, and release strategy.
11. List of assumptions and unanswered questions.

Challenge my assumptions. Do not select fashionable tools without evidence. Keep the solution as simple as possible while meeting the requirements. Cite primary sources for version-specific or changing facts. Wait for my approval before implementation.
```

## 2. Existing repository — onboarding / audit only

```text
Do a read-only engineering onboarding review. Do not edit files.

Inspect the repository structure, git status, manifests and lockfiles, framework/runtime versions, entry points, architecture, data model, API boundaries, authentication/authorization, environment configuration (do not reveal secrets), tests, scripts, deployment configuration, dependencies, docs, and known TODOs.

Report:
- what the application does and how it runs;
- architecture and request/data flows;
- important modules and ownership boundaries;
- setup and verified commands;
- test coverage and missing test layers;
- security/privacy risks and exposed trust boundaries;
- maintainability/performance/accessibility concerns;
- outdated packages or APIs that require research;
- the ten most important improvements ranked by impact and effort.

Separate confirmed facts from inference. Cite exact file paths and line numbers where possible. Do not recommend a rewrite unless the evidence supports it.
```

## 3. Approve architecture and produce project documents

```text
Using the approved discovery decisions, create or update the project source-of-truth documents only: docs/PRODUCT_BRIEF.md, docs/ARCHITECTURE.md, docs/QUALITY_GATES.md, and docs/ADRs/ for decisions that matter.

Do not implement application features yet. Cross-check these documents against each other and against the actual repository. Record unresolved decisions instead of inventing answers. Keep diagrams and contracts consistent with the selected architecture. Present a concise document review summary before any code work.
```

## 4. Implement one milestone

```text
Implement only Milestone [N] from the approved plan.

Before editing, confirm current git status and read the relevant source, tests, contracts, architecture notes, and active rules/skills. Do not touch unrelated files. State the intended file/module scope and any new dependency before adding it.

Work in small steps. Add or update tests from the milestone's acceptance criteria. Preserve existing behavior and security controls. Run the smallest relevant test set after each meaningful change, then all required project checks for this milestone. Do not claim success without actual output.

If the approved architecture or requirements are insufficient, stop and raise the decision instead of silently improvising. At the end, show the changed files, tests run and results, remaining risks, and plan variance. Do not start the next milestone until this one is reviewed.
```

## 5. Frontend/UI design and implementation

```text
Treat this as a real product interface, not a generic template. Before coding, define the audience, primary task, information hierarchy, content model, navigation, responsive behavior, visual direction, component system, states, accessibility needs, and motion principles.

Inspect existing brand assets and project conventions. Research current platform/framework documentation for the installed versions. Present a short design direction and screen/flow plan before implementation.

Build the smallest coherent design system needed: typography scale, spacing, color roles, surfaces, borders, elevation, breakpoints, focus/hover/active/disabled/loading/error states. Prefer reusable components only where reuse is real. Avoid arbitrary effects, over-animation, inconsistent radii, placeholder content, inaccessible contrast, and generic AI-looking layouts.

Verify the running interface with browser checks at representative mobile/tablet/desktop sizes. Inspect keyboard navigation, focus, responsive overflow, loading/empty/error states, console errors, network failures, and visual regressions. Respect reduced-motion preferences.
```

## 6. Bug investigation — diagnose before fixing

```text
Investigate this bug: [describe symptoms, expected behavior, actual behavior, reproduction steps].

Do not change code yet. Reproduce it if possible. Inspect logs, network requests, call paths, recent relevant changes, configuration, dependency versions, and existing tests. Identify the root cause rather than treating symptoms.

Give me: confirmed reproduction, root-cause evidence, affected scope, at least one alternative hypothesis considered, minimal fix proposal, regression tests, and risks. Clearly distinguish facts from guesses. Then wait for approval or create a plan if the fix is non-trivial.
```

## 7. Independent security review

```text
Perform a read-only threat-model and security review of the current change/repository. Do not edit files.

Map assets, trust boundaries, entry points, identities/roles, sensitive data, external services, secrets, and privileged operations. Review authentication, authorization, input validation, output encoding, injection, session/token handling, CSRF where relevant, CORS, SSRF, file uploads, rate limits, cryptography, dependency/supply-chain risks, logging, backups, and error handling.

Use the current OWASP Top 10 and, where appropriate, OWASP ASVS as checklists, not as a substitute for threat-specific reasoning. Rank findings by severity, exploitability, and impact. For every finding provide evidence, affected files/lines, realistic attack scenario, recommended remediation, and a test that would prevent recurrence. Do not claim a system is secure merely because no issue was found.
```

## 8. Independent code review

```text
Act as a reviewer who did not author this change. Read the approved requirements and inspect the full diff, not just the summary. Do not edit anything during the first pass.

Review correctness, design, complexity, edge cases, error paths, data integrity, concurrency, authorization, security/privacy, performance, accessibility, backward compatibility, tests, documentation, dependency changes, and accidental scope creep. Check whether tests were weakened or removed.

Report findings first, ordered by severity, with file/line evidence and a concrete fix. Separate blockers from suggestions. If no blocker exists, say so explicitly and list residual risks. Do not praise or approve code without evidence.
```

## 9. Release readiness

```text
Run a release-readiness review for [version/environment]. Do not deploy or change production resources.

Verify the approved scope, build artifact, tests, migrations, environment variables (names only; never reveal values), secret handling, permissions, dependency/security status, accessibility, performance, observability, backups, rollback plan, feature flags, rate limits, quotas, and support/runbook documentation.

Check that migrations are backwards-compatible where required and that rollback/recovery is practical. Confirm the target environment and release steps. List every blocker, every check actually performed, and every check not possible. Wait for explicit approval before deployment, billing changes, destructive operations, or production migrations.
```

## 10. Refactor without behavior changes

```text
Refactor [module] for [reason] while preserving observable behavior and public contracts.

First establish baseline behavior with existing tests and relevant integration/browser checks. Map callers, dependencies, data formats, side effects, and compatibility expectations. Propose a small-step plan and define how equivalence will be verified.

Do not combine the refactor with feature changes, dependency upgrades, broad formatting, or unrelated cleanup. Do not remove tests or change behavior to simplify the refactor. Compare before/after tests and inspect the complete diff.
```

## 11. Bootstrap lean `AGENTS.md` charter (< 60 lines)

```text
Inspect this repository (package.json/pyproject.toml/pubspec.yaml, folder structure, lint/test/build scripts, auth/DB integrations).
Create a concise root AGENTS.md (< 60 lines) containing ONLY verified facts:
1. Stack & exact framework versions + explicit "Do NOT Use" guardrails.
2. Exact verified install, lint, typecheck, unit test, E2E, and build commands.
3. Key directories, protected boundaries, and source-of-truth doc paths.
Do not guess unverified commands or include secrets. Show the proposed AGENTS.md for approval first.
```

## 12. Red / Green TDD feature slice (`/goal` loop)

```text
/goal
Implement ONLY this slice: [feature or bug].
1. First inspect relevant code and tests, plus verify installed API versions via Context7 / node_modules.
2. Write or run the failing test / bug reproduction first and show the exact failure output (RED).
3. Write the minimal implementation to make it pass (GREEN) without touching unrelated files.
4. Grep entry points/callers to prove the new code is wired, run lint/typecheck/tests, and verify UI in `/browser` if UI changed.
Report exact command outputs and remaining gaps.
```

## 13. Deep architecture & edge-case stress-test (`/boost`)

```text
/boost
Analyze [architecture / module / migration plan] from three independent perspectives: security/auth, performance/scale, and failure/rollback.
Challenge weak assumptions, check official docs for exact version limits, and output a 5-part decision table (Problem, Options, Trade-offs, Recommendation, Rejected Alternatives). Do not write code until I approve.
```

## 14. Compound taste — lock in a lesson forever (`/learn`)

```text
/learn
We just fixed/discovered: [bug, framework quirk, or preferred pattern].
Propose the smallest durable update—either a 2-line rule in this project's AGENTS.md, a lint rule, or a regression test—so this exact issue never happens again.
```
