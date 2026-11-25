---
name: vercel-react-best-practices
description: "Unified React 19 and Next.js 16 engineering guide covering scalable component composition (compound components, context providers, boolean prop refactoring, React 19 APIs) and performance optimization (async waterfalls, bundle size, server rendering, and re-renders). Use when writing, designing, or refactoring React or Next.js components. Do NOT use for CSS visual systems (master-frontend-ux), Expo mobile native views (expo-react-native), or Flutter."
license: MIT
metadata:
  author: vercel
  version: "2.0.0"
---

# Vercel React & Next.js Engineering (Composition + Performance)

Unified architectural and performance standard maintained from Vercel Engineering (`78` granular rules across composition architecture + performance optimization), updated for **React 19.2/19.3** and **Next.js 16**.

## 0. Modern React 19 & Next.js 16 Guardrails
- **Verify Package Versions First:** Inspect `package.json` for React `18` vs `19.x` and Next.js `15` vs `16.x` before applying version-gated APIs.
- **React 19.2/19.3:** Pass `ref` directly as a prop (no `forwardRef`), read promises/context conditionally with `use()`, isolate non-reactive event reads inside `useEffectEvent`, and use `<Activity mode={visible ? 'visible' : 'hidden'}>` to preserve off-screen state cleanly.
- **Next.js 16:** Use `proxy.ts` for network boundary routing (superseding legacy middleware files), explicit `"use cache"` directives where configured, Turbopack by default, and rely on React Compiler (when enabled) rather than littering trivial `React.memo`/`useMemo` wrappers.

## Rule Categories by Priority

| Priority | Category | Impact | Rule Prefixes |
|---|---|---|---|
| 1 | Component Composition & State Architecture | HIGH | `architecture-`, `state-`, `patterns-`, `react19-` |
| 2 | Eliminating Waterfalls | CRITICAL | `async-` |
| 3 | Bundle Size Optimization | CRITICAL | `bundle-` |
| 4 | Server-Side Performance (RSC / Actions / Next.js) | HIGH | `server-` |
| 5 | Client-Side Data Fetching | MEDIUM-HIGH | `client-` |
| 6 | Re-render Optimization | MEDIUM | `rerender-` |
| 7 | Rendering Performance | MEDIUM | `rendering-` |
| 8 | JavaScript & Advanced Hook Patterns | LOW-MEDIUM | `js-`, `advanced-` |

## Quick Reference (`rules/*.md` — Open Only Matching Rules)

### Component Architecture & Composition (8 Rules — Merged)
- `architecture-avoid-boolean-props` — Replace boolean flag sprawl with compound components
- `architecture-compound-components` — Structure multi-part UI with shared context
- `state-decouple-implementation` — Keep state internals inside the provider boundary
- `state-context-interface` — Export generic `{ state, actions, meta }` context contracts for DI
- `state-lift-state` — Lift state into providers for sibling/header-footer access
- `patterns-explicit-variants` — Use explicit variant components over mode booleans
- `patterns-children-over-render-props` — Prefer `children`/slots over `renderX` props
- `react19-no-forwardref` — Pass `ref` directly as a prop; use `use()` instead of `useContext()` *(React 19+ only)*

### 1. Eliminating Waterfalls (CRITICAL)
- `async-cheap-condition-before-await` · `async-defer-await` · `async-parallel` (`Promise.all`) · `async-dependencies` (`better-all`) · `async-api-routes` · `async-suspense-boundaries`

### 2. Bundle Size Optimization (CRITICAL)
- `bundle-barrel-imports` · `bundle-analyzable-paths` · `bundle-dynamic-imports` (`next/dynamic`) · `bundle-defer-third-party` · `bundle-conditional` · `bundle-preload`

### 3. Server-Side Performance (HIGH)
- `server-auth-actions` · `server-cache-react` (`React.cache`) · `server-cache-lru` · `server-dedup-props` · `server-hoist-static-io` · `server-no-shared-module-state` · `server-serialization` · `server-parallel-fetching` · `server-parallel-nested-fetching` · `server-after-nonblocking`

### 4. Client-Side Data Fetching (MEDIUM-HIGH)
- `client-swr-dedup` · `client-event-listeners` · `client-passive-event-listeners` · `client-localstorage-schema`

### 5. Re-render Optimization (MEDIUM)
- `rerender-defer-reads` · `rerender-memo` · `rerender-memo-with-default-value` · `rerender-dependencies` · `rerender-derived-state` · `rerender-derived-state-no-effect` · `rerender-functional-setstate` · `rerender-lazy-state-init` · `rerender-simple-expression-in-memo` · `rerender-split-combined-hooks` · `rerender-move-effect-to-event` · `rerender-transitions` · `rerender-use-deferred-value` · `rerender-use-ref-transient-values` · `rerender-no-inline-components`

### 6. Rendering Performance (MEDIUM)
- `rendering-animate-svg-wrapper` · `rendering-content-visibility` · `rendering-hoist-jsx` · `rendering-svg-precision` · `rendering-hydration-no-flicker` · `rendering-hydration-suppress-warning` · `rendering-activity` · `rendering-conditional-render` · `rendering-usetransition-loading` · `rendering-resource-hints` · `rendering-script-defer-async`

### 7. JavaScript & Advanced Patterns (LOW-MEDIUM)
- `js-batch-dom-css` · `js-index-maps` · `js-cache-property-access` · `js-cache-function-results` · `js-cache-storage` · `js-combine-iterations` · `js-length-check-first` · `js-early-exit` · `js-hoist-regexp` · `js-min-max-loop` · `js-set-map-lookups` · `js-tosorted-immutable` · `js-flatmap-filter` · `js-request-idle-callback`
- `advanced-effect-event-deps` · `advanced-event-handler-refs` · `advanced-init-once` · `advanced-use-latest`

## How to Use On Demand
Read matching individual files in `rules/<rule-id>.md` (e.g., `rules/architecture-compound-components.md`, `rules/async-parallel.md`) rather than dumping the full [AGENTS.md](./AGENTS.md) compiled reference into context unless deep cross-file review requires it.

## Boundaries (Do NOT Use For)
- Do NOT use for visual design/WCAG/CSS tokens (`master-frontend-ux`), Expo native mobile UI (`expo-react-native`), or Flutter/Dart (`flutter-*`).

## Output Contract
Deliver strictly in order:
1. **React/Next.js Version & Scope** (detected `react`/`next` versions, Server vs Client boundary choices).
2. **Composition & Performance Changes** (compound/slot component API, waterfall elimination, serialization/re-render fixes).
3. **Verification Results** (`npx tsc --noEmit`, build/bundle check, unit/Browser Mode tests, and live UI check if visual behavior changed).
