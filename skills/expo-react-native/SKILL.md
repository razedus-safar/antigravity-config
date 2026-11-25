---
name: expo-react-native
description: "Expo and React Native mobile engineering skill covering Expo Router navigation, project structure, EAS builds, and native UI patterns. Use when building or debugging Expo apps, Expo Router routes, tabs/modals, or EAS updates. Do NOT use for Flutter/Dart apps or pure web Next.js."
license: MIT
---

# Expo & React Native Mobile Engineering

Official patterns adapted from `expo/skills` for Expo Router, project layout, New Architecture native UI, secure storage, and EAS workflows.

---

## 1. Core Rules & Project Structure
* **Do NOT Restructure Existing Apps:** Apply `src/app/` + `src/components/` + `src/screens/` conventions only to greenfield Expo projects; preserve existing directory layouts in established repos.
* **Confirm Expo / EAS Context First:** Inspect `package.json`, `app.json`/`app.config.ts`, and installed `node_modules/` types for the exact Expo SDK version (e.g., SDK 53–58+), React Native New Architecture (`newArchEnabled`), and NativeWind version before coding. Never mix bare React Native CLI commands (`react-native run-ios`) into Expo managed/CNG projects when `npx expo` / `eas` applies.
* **Security & Mobile UI Safety:** Store auth tokens/secrets only in `expo-secure-store` (never `AsyncStorage`), handle keyboard/notches via `SafeAreaView` + `KeyboardAvoidingView`, and validate external API payloads cleanly at boundaries.
* **Kebab-Case & Typed Routes:** Use kebab-case filenames (`comment-card.tsx`), clean up orphaned route files after navigation changes, and enable Expo Router `experiments.typedRoutes` with `tsconfig.json` path aliases.

## 2. Expo Router Navigation & Native Patterns
* **File-Based Routing:** Keep `src/app/` strictly for route files, `_layout.tsx` wrappers, `+api.ts` API routes, and platform suffixes (`.web.tsx`, `.ios.tsx`, `.android.tsx`).
* **Native Navigation Primitives:** Prefer `Stack`, `NativeTabs`, `Link` context menus/previews, modals/form sheets, and header search bars (`useSearch`).
* **References (Load On Demand):**
  - [Route Structure & Dynamic Groups](references/route-structure.md)
  - [NativeTabs & Tab Navigation](references/tabs.md)
  - [Stack Headers & Toolbars](references/toolbar-and-headers.md)
  - [Form Sheets & Modals](references/form-sheet.md)
  - [Header Search Bars](references/search.md)
  - [Apple Zoom Transitions](references/zoom-transitions.md)

## 3. EAS Build, Updates & Verification
* Verify `npx expo-doctor` and `npx tsc --noEmit` before shipping changes; use project-local auth skills (e.g. `clerk-expo` when present) if integrating managed mobile auth.
* Use `eas build` / `eas update` (OTA) profiles from `eas.json`; never hardcode signing keys, keystore passwords, or private API secrets in `app.json` / `app.config.ts`.

## Boundaries (Do NOT Use For)
* Do NOT use for Flutter/Dart (`flutter-*` skills) or desktop/web-only React (`vercel-react-best-practices`).

## Output Contract
Deliver strictly in order:
1. **Expo SDK & Layout Context** (detected `expo` / New Architecture setup, existing vs greenfield layout).
2. **Route & Component Implementation** (typed Expo Router files, platform variants, native controls, safe area/secure storage hygiene).
3. **Verification Results** (`npx tsc --noEmit`, `npx expo-doctor`, and simulator/device notes).
