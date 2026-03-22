# Design System Specification: Editorial Precision & Fluid Depth

## 1. Overview & Creative North Star
The Creative North Star for this design system is **"The Digital Atelier."** 

This system moves beyond the generic "SaaS Blue" aesthetic to create a space that feels curated, quiet, and profoundly intentional. We lean into the Apple-inspired philosophy of "Reduction as Sophistication." By stripping away traditional structural UI elements—like borders and harsh shadows—we allow content to breathe within a high-end editorial framework. 

The goal is to break the "template" look. We achieve this through **Intentional Asymmetry** (using generous `spacing-24` on one side of a hero while tightening the other), **Overlapping Glass Layers**, and a typography scale that treats words as visual elements. This system doesn't just display information; it presents it with authority and grace.

---

## 2. Colors & Surface Philosophy
The palette is a sophisticated interplay of cool neutrals and a singular, high-performance primary blue.

### The "No-Line" Rule
**Explicit Instruction:** Designers are prohibited from using 1px solid borders to define sections. Layout boundaries must be established through background color shifts or tonal transitions. To separate a header from a body, transition from `surface` to `surface-container-low`.

### Surface Hierarchy & Nesting
Treat the interface as a physical stack of fine paper and frosted glass. Use the `surface-container` tiers to create depth without clutter:
*   **Base Layer:** `background` (#f9f9fe)
*   **Secondary Content Area:** `surface-container-low` (#f3f3f8)
*   **Floating Cards/Modules:** `surface-container-lowest` (#ffffff)
*   **Interactive Overlays:** `surface-container-high` (#e8e8ed)

### The Glass & Gradient Rule
To achieve a "Signature" look, floating navigation or top-level modals should utilize **Glassmorphism**. Apply a background blur (15px–30px) to `surface-container-lowest` at 80% opacity. 
*   **Signature Texture:** For primary CTAs, do not use a flat hex. Use a subtle linear gradient: `primary` (#0058bc) to `primary-container` (#0070eb) at a 135-degree angle. This adds "soul" and a tactile, premium feel.

---

## 3. Typography: The Editorial Voice
We utilize **Inter** as our typeface, leveraging its mathematical precision to mimic the high-end feel of SF Pro.

*   **Display (lg, md, sm):** Used for "Hero" moments. Use `display-lg` (3.5rem) with a negative letter-spacing of `-0.02em` to create a tight, authoritative editorial look.
*   **Headline (lg, md, sm):** The workhorse for section titles. Ensure `headline-lg` (2rem) has ample `spacing-8` of bottom margin to establish a clear hierarchy.
*   **Body (lg, md, sm):** For all long-form content. `body-lg` (1rem) is the standard for readability. Always use `on-surface-variant` (#414755) for body text to reduce eye strain and increase the "premium" softness.
*   **Labels:** `label-md` and `label-sm` should be used sparingly for metadata. When used, consider `font-weight: 600` and uppercase styling with `0.05em` letter spacing for a "branded" feel.

---

## 4. Elevation & Depth
In this system, depth is a feeling, not a feature.

*   **Tonal Layering:** Most hierarchy is achieved by "stacking." A card (`surface-container-lowest`) placed on a section (`surface-container-low`) provides a natural, soft lift.
*   **Ambient Shadows:** For elements that truly float (Modals, Popovers), use "Atmospheric Shadows." 
    *   *Value:* `0px 10px 40px rgba(26, 28, 31, 0.06)`. 
    *   Note the use of `on-surface` (#1a1c1f) as the shadow tint rather than pure black; this ensures the shadow feels like a natural obstruction of light.
*   **The Ghost Border:** If accessibility requires a container boundary, use a "Ghost Border": `outline-variant` (#c1c6d7) at **15% opacity**. It should be barely perceptible.
*   **Radii:** Follow the **Large Radius Principle**. Use `rounded-md` (1.5rem) for standard cards and `rounded-lg` (2rem) for large hero containers. This softness communicates approachability and high-end industrial design.

---

## 5. Components

### Buttons
*   **Primary:** Gradient-filled (`primary` to `primary-container`), `rounded-full`, with `on-primary` text. Padding: `spacing-3` (top/bottom) and `spacing-6` (sides).
*   **Secondary:** `surface-container-highest` background with `primary` text. No border.
*   **Tertiary:** Pure text using `primary` color, `font-weight: 600`, no background.

### Input Fields
*   **Styling:** Avoid boxes. Use a `surface-container-low` background with a `rounded-sm` (0.5rem) radius. 
*   **States:** On focus, transition the background to `surface-container-lowest` and add a subtle `primary` ghost border (20% opacity).

### Cards & Lists
*   **The Divider Forbiddance:** Never use line dividers between list items. Use `spacing-2` of vertical gap and subtle background hover states (`surface-container-high`) to define rows.
*   **Content Cards:** Use `rounded-lg`, `surface-container-lowest`, and an Ambient Shadow.

### Context-Specific Components: "The Glass Dock"
For mobile or dashboard views, use a floating navigation bar styled with **Glassmorphism**. 
*   **Backdrop Blur:** 20px.
*   **Color:** `surface-container-lowest` at 70% opacity.
*   **Shadow:** Atmospheric Shadow (see Section 4).

---

## 6. Do’s and Don’ts

### Do:
*   **Do** use asymmetrical white space. Push content to the edges of containers while keeping internal margins generous (`spacing-6` or `spacing-8`).
*   **Do** use `on-surface-variant` for secondary text to maintain a soft, professional contrast.
*   **Do** nest containers using the surface scale (`Lowest` inside `Low` inside `Background`).

### Don't:
*   **Don't** use 1px solid lines for decoration or sectioning.
*   **Don't** use pure black (#000000) for shadows or text; use the `on-surface` tokens to maintain tonal harmony.
*   **Don't** crowd the interface. If a screen feels busy, increase the spacing from `3` to `6` or `8`.
*   **Don't** use sharp corners. Every interactive element must have a minimum radius of `rounded-sm`.