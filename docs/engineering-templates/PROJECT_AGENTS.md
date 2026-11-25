# Project Engineering Charter

> Copy this file to the repository root as `AGENTS.md`. Replace every `TODO` with verified project information. This file supplements your global Antigravity instructions.

## 1. Project identity
- Product name: TODO
- Product type: TODO (web app / mobile app / desktop / API / library / data / embedded / other)
- Problem being solved: TODO
- Primary users and their needs: TODO
- Business or learning outcome: TODO
- Current lifecycle: discovery / prototype / MVP / production / maintenance
- Owner / decision maker: TODO

## 2. Product boundaries
- In scope: TODO
- Explicitly out of scope: TODO
- Target platforms/devices/browsers: TODO
- User roles and permissions: TODO
- Languages/locales/time zones/currencies: TODO
- Expected usage and data volume: TODO
- Budget / hosting / license constraints: TODO
- Privacy, compliance, and data residency constraints: TODO

## 3. Confirmed technology (do not assume; fill from repo)
- Language(s): TODO
- Framework(s): TODO
- Runtime / platform: TODO
- Database / storage: TODO
- Authentication / authorization: TODO
- API / integration style: TODO
- Build / package manager: TODO
- Hosting / deployment: TODO
- Test tools: TODO
- Monitoring / logging: TODO

**Rule:** If these are not decided, investigate and compare options before selecting them. Do not silently convert an existing stack.
- Explicit "Do NOT Use" constraints: TODO (e.g., no `any` casts, no legacy Pages Router, no `useOAuth()`, no unvalidated `fetch`)

## 4. Source of truth
- Product requirements: `docs/PRODUCT_BRIEF.md` (create from template when approved)
- Architecture overview: `docs/ARCHITECTURE.md`
- Decisions: `docs/ADRs/`
- API contracts: TODO
- Design system / UI references: TODO
- Test strategy: `docs/QUALITY_GATES.md`
- Operational runbooks: TODO

When documents conflict, identify the conflict and ask for a decision. Do not quietly choose whichever document is easiest.

## 5. Project-specific constraints
- Existing behavior that must not break: TODO
- Protected directories / files: TODO
- Compatibility requirements: TODO
- Data migration constraints: TODO
- Dependency restrictions: TODO
- Accessibility target: WCAG 2.2 AA where applicable, unless a stricter or different documented target applies.
- Performance and reliability targets: TODO

## 6. Development commands (discover and verify; do not invent)
- Install: TODO
- Development: TODO
- Lint / format: TODO
- Type check / static analysis: TODO
- Unit tests: TODO
- Integration tests: TODO
- End-to-end tests: TODO
- Build: TODO
- Preview / deploy: TODO

If commands are missing, propose the smallest useful quality baseline and get approval before adding tooling that changes the project.

## 7. Change policy
- Read relevant code and tests before editing.
- For non-trivial changes, use a reviewed plan and implement in small milestones.
- Keep diffs scoped; do not rewrite unrelated modules.
- Preserve backwards compatibility unless a breaking change is explicitly approved.
- For data/schema changes, document forward migration, rollback/recovery, backup needs, and compatibility with currently deployed code.
- For security-sensitive changes, create or update a threat/risk analysis and test authorization at the trusted boundary.
- Update the source-of-truth docs when decisions or behavior change.

## 8. Definition of done
A change is done only when all applicable items are satisfied:
- acceptance criteria are met;
- code follows project architecture and conventions;
- tests cover important behavior and regressions;
- lint/type/static checks and production build pass, or failures are explicitly documented;
- relevant browser/device/API flows are exercised;
- security, privacy, accessibility, and performance impacts are reviewed;
- documentation and migration/runbook updates are complete;
- final diff contains no accidental or unrelated changes;
- every new helper/route/component is verified wired from a real entry point ("zero callers = not wired");
- known limitations and release risks are disclosed.
