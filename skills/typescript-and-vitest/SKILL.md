---
name: typescript-and-vitest
description: "Strict TypeScript type safety and Vitest 4/5 unit/component testing skill covering tsconfig strictness, discriminated unions, boundary validation, mocking traps, and Browser Mode. Use when writing TypeScript modules, fixing type errors, or writing Vitest tests. Do NOT use for Python pytest or standalone Playwright scripts."
license: MIT
---

# Strict TypeScript & Vitest 4/5 Testing

Production discipline for type-safe TypeScript codebases paired with fast, deterministic Vitest (4.x / 5.x) unit, component, and Browser Mode tests.

---

## 1. TypeScript Strictness & Type Patterns
* **Enforce Strict Compiler Flags:** Check `tsconfig.json` and preserve `"strict": true`, `"noUncheckedIndexedAccess": true`, `"isolatedModules": true`, and `"verbatimModuleSyntax": true` (paired with `"moduleResolution": "bundler"` for Vite/Next.js apps).
* **Zero `any` Escape Hatches:** Never silence compiler errors with `any`, `@ts-ignore`, `@ts-nocheck`, or unsafe double casts (`as unknown as T`). Accept `unknown` at API/form/JSON boundaries and narrow with `zod`/Valibot or explicit type predicates.
* **Discriminated Unions & Literal Preservation:** Model mutually exclusive states via discriminated unions (`{ status: 'loading' } | { status: 'error'; error: string } | { status: 'ready'; data: T }`) and use `satisfies` + `as const` for config/route maps without erasing literal keys.
* **Clean Error Narrowing:** In `catch (err)` blocks (`unknown`), normalize errors with a shared `toErrorMessage(err)` helper instead of unsafe `(err as Error).message`.

## 2. Vitest 4/5 Unit, Component & Browser Mode Patterns
* **Modern Config:** Use `test.projects` instead of deprecated workspace configs, `@vitest/browser-playwright` Browser Mode when real CSS/DOM/focus geometry matters (with visual checks like `toMatchScreenshot` + Playwright trace viewer for triage), and `--detect-async-leaks` when debugging hanging/flaky suites.
* **Hoisted Mocks & Clean Teardown:** Remember `vi.mock()` is hoisted above imports—declare shared spies with `vi.hoisted(() => ...)` instead of module `const` bindings referenced inside factory callbacks. Always restore globals/timers in `afterEach` (`vi.restoreAllMocks()`, `vi.useRealTimers()`).
* **Accessible Queries & User Events:** Query via `getByRole` / `getByLabelText`, interact via `@testing-library/user-event` (`userEvent.setup()`), and await async UI via `findBy*` rather than arbitrary timeouts or brittle CSS class selectors.
* **Test Boundaries & Failures:** Pair every happy path with empty/malformed inputs, permission denials, and rejected async calls (`expect.assertions(n)` when asserting inside `catch` / `rejects`), using `msw` or typed fetch stubs instead of live network calls.
* **Verify Strictly:** Run targeted `npx vitest run <file>` during iteration, then full `npx tsc --noEmit && npx vitest run` with zero skipped (`.skip`) or weakened assertions.

## Boundaries (Do NOT Use For)
* Do NOT use for Python/pytest (`managing-python-dependencies`), SQL migrations (`database-design`), or standalone multi-page Playwright automation (`webapp-testing`).

## Output Contract
Deliver strictly in order:
1. **Type & Boundary Contract** (strict interfaces, discriminated unions, runtime narrowing schemas).
2. **Test Matrix & Implementation** (Vitest unit/component/Browser Mode specs covering valid, boundary, and failure paths).
3. **Verification Results** (exact `npx tsc --noEmit` and `npx vitest run` pass counts with zero skipped or relaxed assertions).
