---
name: engineering-lifecycle
description: "Unified end-to-end engineering lifecycle skill covering product discovery, architecture and stack selection, vertical-slice implementation, and quality gates. Use when scoping new apps or features, comparing stacks and ADRs, implementing multi-file changes, reviewing diffs, or verifying release readiness. Do NOT use for quick typo fixes or pure UI styling."
---

# Engineering Lifecycle Master Skill

Governs the complete gated engineering workflow from problem discovery through architecture, milestone delivery, independent review, and release readiness.

---

## Phase 1: Product Discovery (Scope Before Stack)
1. **Inspect First:** Read repo structure, manifests (`package.json`, `pyproject.toml`, `pubspec.yaml`), lockfiles, git status, docs, and tests. Distinguish verified facts from assumptions.
2. **Frame Problem & Users:** Capture the core problem, target users, jobs-to-be-done, permissions, accessibility, and device/network constraints.
3. **Define MVP & Non-Goals:** Separate MVP deliverables from future enhancements and explicit non-goals.
4. **Acceptance Criteria & Constraints:** Express features as Given/When/Then criteria with measurable targets for security, privacy, reliability, performance, accessibility, cost, and scale.
5. **Challenge Assumptions & Verify APIs First:** Verify SDK versions, quotas, pricing, and limits against installed manifests (`node_modules`/lockfiles) or `context7` / official docs before proposing designs.
*Template:* [references/PRODUCT_BRIEF_TEMPLATE.md](references/PRODUCT_BRIEF_TEMPLATE.md)

## Phase 2: Architecture & Stack Selection
1. **Fit Over Fashion:** Compare 2–3 viable options only where a real choice exists across requirements, speed, security, reliability, cost, lock-in, and maintainability.
2. **5-Part Decision Rubric:** For major technical choices document: **Problem** -> **Options** -> **Evidence & Trade-offs** -> **Recommendation** -> **Rejected Alternatives (and revisit triggers)**.
3. **Choose Appropriate Patterns:** Prefer modular monoliths before microservices; relational modeling for transactional integrity; managed auth over custom crypto; queues/caching only for proven workloads.
4. **Boundaries, Contracts & Threats:** Define system boundaries, schemas, API contracts, failure/rollback strategy, trust boundaries, secrets/PII handling, and ADRs.
5. **Gate:** Stop for user approval before scaffolding or installing dependencies on new apps, major features, schema migrations, or risky refactors. For `5+` step execution across sessions, initialize `planning-with-files`.
*Templates:* [references/ARCHITECTURE_TEMPLATE.md](references/ARCHITECTURE_TEMPLATE.md) | [references/ADR_TEMPLATE.md](references/ADR_TEMPLATE.md)

## Phase 3: Milestone Implementation
1. **Map & Propose:** Trace callers, side effects, and interfaces; state touched files and dependency changes before editing.
2. **Vertical Slices & Clean Code:** Deliver cohesive slices without speculative abstractions or unrelated formatting edits. Validate untrusted input at boundaries, enforce permissions on the server, and verify **"zero callers = not wired"** across entry points after adding any route, helper, or UI control.
3. **Full Product States:** Handle loading, empty, success, validation, permission, timeout, offline, and error paths.
4. **Dependency & Migration Discipline:** Justify why native/existing packages are insufficient; check maintenance, license, security, and lockfiles. Plan expand-contract forward/backward compatibility, backups, and rollback before touching persisted data.
5. **Continuous Verification:** Run narrow checks after each edit and update tests alongside behavior.

## Phase 4: Quality Gates & Release Readiness
1. **Risk-Based Test Layers:** Select appropriate checks (static/types, unit, integration, contract, E2E, WCAG accessibility, performance, security) and explain exclusions.
2. **Preserve Real Evidence:** Run actual commands; never delete, skip, or relax failing assertions. Verify UI across desktop/tablet/mobile viewports with zero console/network errors.
3. **Independent Diff Review:** Audit the complete diff for correctness, complexity, authorization, error paths, unintended changes, secrets, and docs consistency.
4. **Release Checklist:** Confirm reproducible build, migrations, backup/restore, rollback plan, monitoring/alerts, and `.env.example` hygiene.
*Checklist:* [references/RELEASE_CHECKLIST.md](references/RELEASE_CHECKLIST.md)

---

## Boundaries (Do NOT Use For)
- Do NOT use for trivial single-file renames, pure CSS/visual polish (`master-frontend-ux`), or standalone git commits (`git-workflow`).
- Pair with domain specialists (`database-design`, `api-design`, `security-and-hardening`, `devops-and-reliability`) when deep implementation rules are needed.

## Output Contract
Deliver outputs strictly in this phased order matching the active stage:
1. **Confirmed Facts vs. Assumptions & Unknowns** (with repository/doc citations).
2. **Phase Deliverable** (`Product Brief + Given/When/Then`, `5-Part Decision Rubric + ADRs`, or `Milestone Scope & File Plan`).
3. **Approval Gate** *(stop and request confirmation before non-trivial scaffolding, dependencies, migrations, or destructive changes)*.
4. **Verification Evidence Table** (`Check`, `Command / Method`, `Result`, `Observed Output`, `Remaining Gaps / Unrun Checks`) + explicit `Release Recommendation`.
