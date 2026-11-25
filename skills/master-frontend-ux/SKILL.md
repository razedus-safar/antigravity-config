---
name: master-frontend-ux
description: "Unified frontend design and UX engineering skill for web, mobile, and desktop UIs. Covers audience flows, interactive states, WCAG 2.2 AA accessibility, anti-slop tokens, Tailwind v4, sloplint, and multi-viewport verification. Use when designing, building, or auditing UI/UX. Do NOT use for backend APIs or database SQL."
---

# Master Frontend & UX Design Engine

> Complete, non-redundant frontend intelligence: Landing pages, marketing websites, web applications, and portfolios.
> Every rule below is **contextual**. First infer the brief and read the room, then apply only what fits.

---

## 0. CORE PHILOSOPHY & ANTI-DEFAULT POSTURE

1. **Spend Boldness in One Place**: Let one signature element be the unforgettable moment (the hero asset, an interactive simulator, or bold typography). Keep everything else quiet, disciplined, and refined. As Coco Chanel advised: *before leaving the house, take a look in the mirror and remove one accessory.*
2. **Ground Designs in Subject Matter**: Authentic visual identities come from the subject's industry, materials, and vernacular. A fintech trading terminal differs radically from a toy store or an artisanal bakery. Never apply generic SaaS templates across different domains.
3. **Distinctiveness over Cliché**: AI-generated design tends to converge on specific defaults: cream backgrounds with terracotta accents, AI-purple button glows, tracked uppercase eyebrows on every header, and generic 3-card feature rows. Actively push past these defaults.

---

## 1. BRIEF INFERENCE & DISCOVERY (Read the Room)

Before writing any code or styles, infer what the project genuinely requires:

### 1.A The 4 Discovery Signals
1. **Material Inventory**:
   * *Real*: Screenshots of working code, actual brand assets, exact metrics, genuine customer quotes.
   * *Pictures*: Visual assets needed (use image generation tools or descriptive placeholder seeds; never fake screenshots with divs).
   * *Absent*: Facts or assets not supplied (never invent numbers, fake case studies, or mock testimonials).
2. **Audience**: Technical B2B buyers vs. consumer retail vs. design recruiters vs. regulated public-sector users.
3. **Primary Use**: The single conversion action the screen drives (e.g., subscribe, purchase, test live demo, sign up).
4. **Tone & Genre**:
   * **`modern-minimal`**: SaaS, developer tools, B2B platforms, enterprise APIs.
   * **`atmospheric`**: AI tools, creative studios, media, audio/video, dark tech.
   * **`editorial`**: High-end consumer, journalism, publishing, luxury, portfolio.
   * **`playful`**: Consumer social, education, kids, gaming, community apps.

### 1.B The Mandatory One-Line "Design Read"
Before generating code, declare your design read in one line:
> **"Reading this as: \<page kind> for \<audience>, with a \<vibe> language, leaning toward \<design system or aesthetic family>."**

*If ambiguous:* Ask **exactly one** clarifying question. If you can confidently deduce the intent from context, declare the read and proceed without interrupting.

---

## 2. THE THREE DIALS (Core Configuration)

Set three dials to govern layout asymmetry, interaction physics, and information density:

* **`DESIGN_VARIANCE: 8`** (1 = Symmetrical Grid, 10 = Asymmetric / Expressive)
* **`MOTION_INTENSITY: 6`** (1 = Completely Static, 10 = Kinetic / Spring Physics)
* **`VISUAL_DENSITY: 4`** (1 = Airy Art Gallery, 10 = Compact Cockpit / Data-Dense)

### Dial Presets by Use Case
| Category | VARIANCE | MOTION | DENSITY | Primary Rationale |
|---|---|---|---|---|
| Mainstream SaaS Landing | 7 | 6 | 4 | Clear hierarchy with subtle entrance reveals |
| Creative Agency / Portfolio | 9 | 8 | 3 | High asymmetry, kinetic type, expressive space |
| Luxury / Premium Consumer | 7 | 6 | 3 | Generous whitespace, restrained motion, rich imagery |
| Developer Portfolio | 6 | 5 | 4 | Clean typography, focused technical showcases |
| Editorial / Publication | 6 | 4 | 3 | Strong serif/sans contrast, article rhythm |
| Dashboard / Data App | 3 | 2 | 8-9 | Symmetrical grids, tight data spacing, zero fluff |
| Public Sector / Accessible | 3 | 2 | 5 | Utmost predictability, WCAG AAA contrast |
| Redesign (Preserve) | Match existing | +1 | Match existing | Modernize styling while preserving existing layout |
| Redesign (Overhaul) | +2 | +2 | Match existing | Fresh visual language over existing information architecture |

---

## 3. MACROSTRUCTURES & ANATOMY

Avoid default feature-card runs. Select a deliberate layout archetype from Hallmark's 21 macrostructures:

1. **Split-Screen Scroll**: 50/50 division; pinned media asset on one side, scrolling narrative on the other.
2. **Asymmetric Split Hero**: Strong headline + subtext on left, dominant product asset offset right.
3. **Editorial Manifesto**: Type-driven poster hero; oversized display headline, no immediate image clutter.
4. **Bento Grid**: Asymmetric, rhythmic tile grouping (mix of 1x1, 2x1, and 2x2 cells with visual variation).
5. **Sticky Scroll Stack**: Cards pin and physically scale/stack as the user scrolls vertically.
6. **Horizontal Pan**: Vertical scroll mapped to horizontal ribbon traverse via GSAP ScrollTrigger.
7. **Curtain Reveal**: Hero layer parts vertically on scroll to reveal underlying content.
8. **Index / Directory First**: Direct tabular or structured listing for catalogs and archives.

*Detailed macrostructure guides and templates live in `references/macrostructures.md`.*

---

## 4. LOCAL SEARCHABLE DESIGN INTELLIGENCE & REFERENCE GUIDES

Use the offline search tool to retrieve curated palettes, font pairings, chart specs, and stack guidance without guessing (`$env:MFU_SKILL_DIR` = this skill directory):

```powershell
# Query product styles, palettes, fonts, UX rules, or validate dataset integrity
python "$env:MFU_SKILL_DIR\scripts\search.py" "<query>" --domain <domain>
python "$env:MFU_SKILL_DIR\scripts\validate_data.py"
```

### Supported Domains
* **`product`**: Product archetypes, recommended styles, and color directions (`saas`, `fintech`, `ecommerce`, `portfolio`).
* **`color`**: Complete 18-token semantic palettes (Primary, Secondary, Accent, Background, Card, Destructive).
* **`typography`**: Curated font pairings, mood fit, display/body roles, and recommended CSS scales.
* **`style`**: 79 searchable design styles (Glassmorphism, Bento, Brutalism, Swiss Minimal, Flat Design, etc.).
* **`ux`**: 119 WCAG-grounded UX guidelines with rationale and implementation checklists.
* **`icons`**: Curated Phosphor icon naming and semantic mapping.
* **`chart`**: Data visualization selection, threshold limits, and accessibility grades.
* **`stack`**: Stack-specific patterns across 22 technologies (`react`, `nextjs`, `vue`, `svelte`, `tailwind`, `flutter`).

### On-Demand Reference Guides (`references/`)
Load only the specific guide your task needs:
- **Visual Direction & Systems:** [direction.md](references/direction.md), [design-md.md](references/design-md.md), [brand-truth.md](references/brand-truth.md), [dark-mode.md](references/dark-mode.md), [fonts.md](references/fonts.md), [texture.md](references/texture.md), [imagery.md](references/imagery.md), [themes/](references/themes/README.md), [genres/modern-minimal.md](references/genres/modern-minimal.md)
- **Layout, Flows & Components:** [anatomy.md](references/anatomy.md), [layout.md](references/layout.md), [responsive.md](references/responsive.md), [flow.md](references/flow.md), [interaction-and-states.md](references/interaction-and-states.md), [microinteractions.md](references/microinteractions.md), [scroll-choreography.md](references/scroll-choreography.md), [macrostructures.md](references/macrostructures.md), [data-viz.md](references/data-viz.md)
- **Patterns, Reviews & Exports:** [patterns.md](references/patterns.md), [comp.md](references/comp.md), [craft.md](references/craft.md), [pro-rules.md](references/pro-rules.md), [redesign.md](references/redesign.md), [gates.md](references/gates.md), [review-hero.md](references/review-hero.md), [review-finish.md](references/review-finish.md), [quick-reference.md](references/quick-reference.md), [export-formats.md](references/export-formats.md)
- **React Component Code Pairing:** Use `vercel-react-best-practices` for React compound components, hooks, async waterfalls, and RSC performance.

---

## 5. DESIGN SYSTEM MAPPING

Always use official, maintained design systems when the brief calls for one:

| Brief Flavor | Recommended Foundation | Implementation Notes |
|---|---|---|
| Enterprise SaaS / Admin | `@fluentui/react-components` | Official Microsoft Fluent 2 tokens |
| Enterprise Analytics / B2B | `@carbon/react` + `@carbon/styles` | IBM Carbon data-dense patterns |
| Google / Android-flavored | `@material/web` | Material 3 web components |
| Shopify App Ecosystem | `@shopify/polaris` | Standard Polaris components |
| Developer / GitHub Style | `@primer/react-brand` | Official GitHub brand marketing kit |
| Public Sector (UK / US) | `govuk-frontend` / `uswds` | Legally mandated accessibility |
| Custom Modern React / SaaS | `shadcn/ui` + Tailwind v4 | Owned components; customize radii and tokens |
| Utility-First Web | Tailwind v4 + CSS variables | Modern standard; `@tailwindcss/vite` (Vite) or `@tailwindcss/postcss` (Next.js) + `@import "tailwindcss";` |

**Rule of Isolation:** Use exactly **one** design system per project tree. Never mix Fluent with Carbon or shadcn with Material 3.

---

## 6. TYPOGRAPHIC & SPATIAL ENGINEERING

### 6.A Typography Discipline
* **Body Line Length**: Default to `max-w-[65ch]` (never exceed 80 characters per line).
* **Sans-Serif Defaults**: Avoid plain `Inter` unless explicitly requested. Default to `Geist`, `Satoshi`, `Cabinet Grotesk`, or `Outfit`.
* **Serif Discipline**:
  * Serif is **strictly discouraged as a default**. Only use it when the brand is explicitly editorial, luxury, publication, or heritage.
  * Banned LLM defaults: `Fraunces` and `Instrument_Serif`. Rotate among `PP Editorial New`, `Tiempos Headline`, `Cormorant Garamond`, `Reckless Neue`, or `Playfair Display`.
* **Italic Descender Clearance**: When italic display type has descenders (`y, g, j, p, q`), enforce `leading-[1.1]` minimum and `pb-1` to prevent clipping.
* **Single-Family Emphasis**: Emphasize words using italic or bold of the **same font family**. Never inject an orphaned serif word into a sans headline.

### 6.B Spatial & Layout Hygiene
* **Viewport Stability**: Never use `h-screen` for hero sections. Always use `min-h-[100dvh]` to prevent mobile Safari address-bar jumps.
* **Horizontal Overflow**: Enforce `overflow-x: clip` on both `html` and `body` (never `hidden`, never `100vw`).
* **Image Grid Tracks**: Use `minmax(0, 1fr)` for responsive image tracks to prevent blowouts.
* **Display Head Wrapping**: Apply `overflow-wrap: break-word; min-width: 0` to all large headline containers.
* **Hero Top Padding Cap**: Max `pt-24` desktop padding. Hero headlines, subtext, and CTAs must be visible above the fold without scrolling at 1280x800.
* **Hero Stack Discipline**: Max 4 text elements: (1) Optional small eyebrow, (2) Headline (max 2 lines), (3) Subtext (max 20 words), (4) Action buttons (1 primary + max 1 secondary).

---

## 7. COLOR, MATERIALITY & ACCESSIBILITY

* **One Primary Accent**: Max 1 accent color with saturation < 80%. Never fluctuate between warm and cool neutrals on the same screen.
* **The Lila Rule**: No automatic neon purple/blue glowing buttons or generic AI mesh blobs. Use refined neutral bases (Zinc, Slate, Stone) with a high-contrast accent.
* **Banned Cliché Palettes**: For artisan/cookware/luxury goods, avoid the default warm cream (`#f5f1ea`) + brass/oxblood (`#b08947`) + espresso (`#1a1714`) combo. Reach instead for:
  * *Cold Luxury*: Silver-grey + brushed chrome + crisp smoke.
  * *Forest & Amber*: Deep emerald + bone + warm amber.
  * *Cobalt & Paper*: High-contrast cobalt blue on crisp neutral white.
* **Shape Consistency Lock**: Pick one corner-radius family and enforce it everywhere (e.g., all-sharp `rounded-none`, all-soft `rounded-xl`, or pill `rounded-full`). Never mix round buttons with square cards.
* **WCAG 2.2 AA Compliance**:
  * Body text contrast >= 4.5:1; large headings & non-text UI controls >= 3:1.
  * Always verify button text contrast against button backgrounds (no white text on light buttons).
  * Visible `:focus-visible` rings on all interactive elements (and focus not obscured by sticky headers/overlays).
  * Touch/pointer target size minimum >= 24x24 CSS px; accessible authentication (allow password managers/paste/passkeys; no cognitive-puzzle gates).
* **Complete Screen & Component States**:
  * Every interactive view and control must explicitly cover `default`, `hover`, `focus`, `active`, `disabled`, `loading`, `success`, `empty`, `validation`, and `error` states as applicable.

---

## 8. INTERACTION & MOTION ENGINEERING

* **Motivated Motion**: Every animation must communicate something real: hierarchy, narrative progression, action feedback, or state transition. Never add animation merely because it is possible.
* **Client Island Isolation**: Keep server components static. Isolate interactive animations in dedicated client leaf components with `'use client'`.
* **Reduced Motion (Mandatory)**: Always wrap motion in `useReducedMotion()` or `@media (prefers-reduced-motion: reduce)` fallbacks.
* **Spring Physics**: Use natural spring physics (`type: "spring", stiffness: 100, damping: 20`) instead of generic linear easing.
* **Never use `window.addEventListener('scroll')`**: Use Motion's `useScroll()` or GSAP `ScrollTrigger` with proper context cleanup.

### Canonical GSAP Sticky-Stack Skeleton
```tsx
"use client";
import { useRef, useEffect } from "react";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useReducedMotion } from "motion/react";

gsap.registerPlugin(ScrollTrigger);

export function StickyStack({ cards }: { cards: React.ReactNode[] }) {
  const ref = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();

  useEffect(() => {
    if (reduce || !ref.current) return;
    const ctx = gsap.context(() => {
      const cardEls = gsap.utils.toArray<HTMLElement>(".stack-card");
      cardEls.forEach((card, i) => {
        if (i === cardEls.length - 1) return;
        ScrollTrigger.create({
          trigger: card,
          start: "top top",
          endTrigger: cardEls[cardEls.length - 1],
          end: "top top",
          pin: true,
          pinSpacing: false,
        });
        gsap.to(card, {
          scale: 0.92,
          opacity: 0.55,
          ease: "none",
          scrollTrigger: {
            trigger: cardEls[i + 1],
            start: "top bottom",
            end: "top top",
            scrub: true,
          },
        });
      });
    }, ref);
    return () => ctx.revert();
  }, [reduce]);

  return (
    <div ref={ref} className="relative">
      {cards.map((card, i) => (
        <div key={i} className="stack-card sticky top-0 min-h-[100dvh] flex items-center justify-center">
          {card}
        </div>
      ))}
    </div>
  );
}
```

---

## 9. ANTI-SLOP DISCIPLINE & FORBIDDEN AI TELLS

* 🚫 **ZERO Em-Dashes (`—`) or En-Dashes (`–`) as Separators**: The #1 dead giveaway of LLM writing. Use hyphens (`-`), periods, commas, or clean line breaks.
* 🚫 **No Eyebrow Overload**: Max 1 uppercase tracked eyebrow per 3 page sections. Let headings speak for themselves.
* 🚫 **No Middle-Dot Chains**: Max 1 middle-dot (`·`) per metadata strip. Do not string together `A · B · C · D`.
* 🚫 **No Decorative Status Dots**: No green/colored circles before nav items or list rows unless reporting real server status.
* 🚫 **No Div-Based Fake Screenshots**: Do not build mock dashboards or terminals using `<div>` rectangles. Use real screenshots, generated imagery, or omit the preview.
* 🚫 **No Generic 3-Card Feature Rows**: Replace with asymmetric bentos, 2-column alternating layouts, or tabbed feature switches.
* 🚫 **No Duplicate CTA Intent**: Do not mix "Get in touch" and "Let's talk" on the same page. Pick one label and stick with it.
* 🚫 **No CTA Button Text Wrapping**: CTA buttons must fit on one line at desktop.

---

## 10. UX COPYWRITING & MICRO-COPY

* **Active Voice & User Centricity**: Label actions by what happens: "Create account", not "Submit"; "Save invoice", not "Process data".
* **One Verb Per Action**: If the deletion action is labeled "Delete", use "Delete" everywhere (never mix "Delete", "Remove", and "Trash" for the identical action).
* **Errors Don't Apologize**: Explain plainly what occurred and how to resolve it without conversational fluff ("Card expired. Enter a valid expiration date.").
* **Emptiness is an Invitation**: Empty states must direct users forward with clear CTAs rather than displaying blank containers.

---

## 11. REDESIGN & REFERENCE CODIFICATION

* **Preserve Mode vs. Overhaul Mode**:
  * *Preserve*: Maintain URL slugs, SEO meta tags, navigation structure, and brand colors; modernize typography, spacing, and micro-interactions.
  * *Overhaul*: Restructure visual design from scratch while keeping core information architecture stable.
* **Measure, Don't Describe**: When given an image or URL reference, extract literal values (exact hex colors, exact padding in px, aspect ratios, corner radii). Never rely on vague verbal descriptions like "clean and airy".
* **Falsifiable Rule Tests**: Turn reference findings into pass/fail tests (e.g., *"Is every section padding exactly 64px?"*).

---

## 12. MECHANICAL VERIFICATION (Sloplint Linter)

Run the built-in Hallmark linter on your markup before delivering to catch mechanical design slips:

```powershell
# Run sloplint against the generated HTML/JSX
node "$env:MFU_SKILL_DIR\scripts\sloplint.mjs" <path-to-file> --render
```

All `FAIL` items must be fixed before the task is complete.

---

## 13. FINAL QUALITY GATE & OUTPUT CONTRACT

Verify before finishing:
- [ ] One-line **Design Read** + **Three Dials** (`VARIANCE`, `MOTION`, `DENSITY`) stated up front
- [ ] **Zero Em/En-Dashes (`—`/`–`)** in UI copy/alt text, unified theme & single accent/radius scale, hero fits above fold (`max pt-24`, CTA on one line, <= 4 hero elements, no div-based fake screenshots, restrained eyebrows)
- [ ] **WCAG 2.2 AA** (contrast >= 4.5:1 / >= 3:1 controls, `:focus-visible`, >= 24px targets), `prefers-reduced-motion`, plus all interactive states (`loading`, `empty`, `error`, `disabled`, `validation`)
- [ ] Verified in a real browser across mobile/tablet/desktop widths (`0` horizontal overflow, `0` console/network errors) AND `sloplint.mjs` passes cleanly

### Output Contract
Deliver strictly in order:
1. **Design Direction & Dial Settings** (audience/task brief + `VARIANCE`, `MOTION`, `DENSITY` + semantic token palette).
2. **Component & State Implementation** (semantic HTML/Tailwind v4 covering all interactive states + WCAG 2.2 AA compliance).
3. **Verification Results** (`sloplint.mjs` output + real browser mobile/tablet/desktop viewport, keyboard, console, and network check results).

