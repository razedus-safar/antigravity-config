---
name: clean-code-craft
description: "Code quality, surgical refactoring, and simplification discipline across languages. Use when writing, reviewing, simplifying, or refactoring logic without altering behavior. Do NOT use for greenfield discovery, CI/CD, or visual styling."
---

# Clean Code Craft & Engineering Discipline

Unified discipline for clear, minimal, bug-free changes across TypeScript, Python, Dart, SQL, and Go—combining Karpathy's anti-bloat discipline with behavior-preserving refactoring.

## 1. Core Engineering Discipline
1. **Think Before Coding:** Surface ambiguities, edge cases, and simpler approaches explicitly before writing code. Never silently guess behavior.
2. **Simplicity & Deduplication First:** Write the minimum clear code that solves the exact task. Extract one parameterized helper instead of duplicating blocks, and never build speculative "just-in-case" abstractions.
3. **Surgical Changes Only:** Every diff line must trace to the request. Preserve unrelated formatting, comments, and working modules. Remove orphans (`imports`, locals, dead helpers) created by *your* change; mention pre-existing dead code instead of stealth-deleting it.
4. **Resource & Error Hygiene:** Never swallow exceptions with empty `catch`/`except` blocks. Bound external calls with timeouts/`AbortController` and release handles, timers, and subscriptions in `finally` or teardown hooks.
5. **Goal-Driven Loop:** Pair changes with verifiable checks (repro test for bugs, contract test for validation, before/after tests for refactors). Confirm **zero callers = not wired**: after extracting or adding any helper/handler, search callers across the repo so nothing is orphaned.

## 2. Refactoring Principles
1. **Preserve Exact Observable Behavior:** Identical outputs, error semantics, side-effect order, and unmodified passing test assertions.
2. **Match Local Idioms:** Follow existing naming, import order, async patterns, and module boundaries already established in neighboring files.
3. **Clarity Over Cleverness (Balanced):** Do not optimize purely for fewer lines if extracting a well-named helper aids readability; avoid dense nested ternaries or clever chained reduces.
4. **Work Incrementally:** Land small behavior-preserving steps and re-run targeted tests + typecheck after each step.

## 3. Tactical Simplification Recipes

### Flatten Deep Nesting with Guard Clauses
```typescript
// ❌ Deeply nested -> ✅ Early returns
function grantAccessIfEligible(user: User | null) {
  if (!user || !user.isActive || !user.hasSubscription) {
    return null;
  }
  return grantAccess(user);
}
```

### Replace Dense Ternaries & Redundant State Flags
```typescript
// ❌ Nested ternary or mutable hasError flag -> ✅ Direct explicit lookup/returns
function getStatusLabel(item: Item): string {
  if (item.isNew) return 'New';
  if (item.isUpdated) return 'Updated';
  if (item.isArchived) return 'Archived';
  return 'Active';
}
```

### Decompose Multi-Phase Functions at Natural Boundaries
Split `parse -> validate -> transform -> persist` phases into small single-purpose helpers that read cleanly top-to-bottom without deep indentation.

## 4. Boundaries (Do NOT Use For)
- Do NOT use for greenfield discovery (`engineering-lifecycle`), CI/CD (`devops-and-reliability`), CSS/visual design (`master-frontend-ux`), or TypeScript/Vitest test setup specifics (`typescript-and-vitest`).
- Do NOT refactor code you have not read with its callers/tests, or micro-optimize measured hot loops without benchmarking (`performance-optimization`).

## Output Contract
Deliver strictly in order:
1. **Assumptions & Behavior Invariants** (target module/function scope, callers traced, invariants preserved).
2. **Surgical Diff Summary** (scoped edits, deduplicated helpers, error/resource cleanup applied).
3. **Verification Results** (caller check + exact test/typecheck/lint commands run after final edit).

