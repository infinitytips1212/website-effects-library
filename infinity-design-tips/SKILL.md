---
name: infinity-design-tips
description: "A practical UI design procedure for building or reviewing web screens. Covers typography, spacing, colour, components, forms, interface copy, empty states and landing-page CTAs. Use when creating, styling or reviewing any screen, form, table, dialog, empty state or landing page, or when a UI feels inconsistent or unfinished."
---

# Infinity Design Tips

A practical checklist for making interfaces feel intentional, readable and consistent. Use these rules when building a screen or auditing an existing one. Treat them as defaults rather than laws: when a rule is deliberately broken, document the reason.

The guidance in this skill is adapted from the 20-tip compilation published in Charles Liu's `charles-design-tips`, drawing on design guidance by Dan Liu and Emil Kowalski. See the credits and licence in this folder.

## Workflow

1. **Match the project's design system.** Inspect its framework, tokens, components and styling conventions first. Prefer fixing shared tokens and components over adding isolated values.
2. **Inventory the screen.** List text styles, colours, controls, spacing relationships, forms, tables, empty states and calls to action before editing.
3. **Review in order:** typography, spacing and layout, colour, components and forms, copy, then states and pages.
4. **Measure rendered values.** Use browser DevTools or source styles. Record pixel values, colour values and contrast ratios rather than relying on visual guesses.
5. **Verify at real sizes.** Check desktop and a 375px-wide viewport, and check every supported theme.

## Review mode

When asked to review rather than build, do not change files. Return:
- A short inventory of the screen and its relevant components.
- A findings table sorted by severity and tip number.
- Problems not covered by these rules.
- Checks that could not be run and what they would verify.

Use these severity levels:
- **Broken:** risks accidental destructive actions, inaccessible text, or a blocked task.
- **Friction:** makes reading, scanning or completing a task unnecessarily difficult.
- **Polish:** visual inconsistency that does not materially block use.

| Severity | Tip | Location | Current | Recommended |
|---|---|---|---|---|
| friction | 1 — Align long text left | `Component.tsx:24` | Three-line paragraph centered | Left-align paragraph and its heading |

## Typography

### 1. Left-align long paragraphs
Left-align text that runs beyond two lines. Centered text is suitable for short headings or short messages, but a heading should follow the alignment of the content it introduces.

**Check:** blocks of three or more lines are left-aligned (or start-aligned in RTL layouts).

### 2. Keep body text regular
Use approximately 400 weight for paragraphs, descriptions, helper text and table cells. Reserve semibold or bold weights for headings, labels and a single important value within a block.

**Check:** body copy is not unnecessarily bold, and emphasis has a clear hierarchy.

### 3. Use tighter line height for headlines
Use a line-height ratio around 1.1–1.3 for headings and display text, and around 1.4–1.5 for body copy and small labels. Larger headings generally need tighter line height.

**Check:** heading and body styles have deliberate, distinct line-height values.

### 4. Align mixed text sizes on the baseline
When different text sizes share a line—such as a price and its billing period—use baseline alignment. Center icons, avatars and controls against adjacent content where appropriate.

**Check:** mixed-size text reads along one baseline rather than appearing vertically misaligned.

## Spacing and layout

### 5. Size buttons in proportion to their labels
A useful starting point is a control height near twice the label's line height. For a 15px label at 1.4 line height, a height around 42px is a balanced starting point. Preserve a minimum 44px touch target on touch interfaces, expanding the hit area if needed.

**Check:** controls do not look excessively tall or cramped, and touch targets remain usable.

### 6. Give controls more horizontal than vertical padding
For buttons, fields, chips, tabs and menu items, start with roughly twice as much horizontal padding as vertical padding. Cards and panels should have balanced internal spacing.

**Check:** labels have enough breathing room on both axes.

### 7. Separate destructive actions from primary actions
Keep Delete, Remove, Revoke and similar destructive actions visually and spatially separate from Save or other primary actions. In a footer, place the destructive action at the opposite end. In a destructive confirmation dialog, keep Cancel distinct and make it the safe default focus.

**Check:** accidental clicks are less likely and keyboard order follows the visual order.

### 8. Give headings more space above than below
A heading should sit closer to the content it introduces than to the content before it. A useful starting point is 48px above and 8px below for section headings, adjusted to the component scale. Avoid doubled margins between a heading and its following element.

**Check:** the spacing makes the heading's relationship to its content obvious.

### 9. Space stacked text according to the smaller line
For a large value with a short label beneath it, start with a gap near the smaller text's font size. When two text sizes are close, treat them as one typographic block and use consistent line spacing instead.

**Check:** labels do not feel jammed against large values or detached from them.

## Colour and depth

### 10. Avoid untinted neutral greys in a cool palette
A subtle hue in a neutral scale can make an interface feel more cohesive. If the product uses cool colours, a slight blue tint may work; if it uses a warm brand palette, keep the neutrals warm. Do not mix unrelated neutral systems.

**Check:** neutral colours belong to one intentional palette.

### 11. Use text colours that belong to coloured surfaces
On a coloured background, use white when it meets contrast requirements. Otherwise use a sufficiently dark tone from the same colour family. Aim for at least 4.5:1 contrast for normal text and 3:1 for large text and meaningful graphical elements, following applicable accessibility guidance.

**Check:** text and icons remain legible on every coloured surface.

### 12. Keep hue consistent across shades of one colour
A colour scale should generally retain the same hue while lightness and saturation change. Intentional hue shifts can work, but they should be systematic, remain recognisably within the same colour family and be documented.

**Check:** shades do not drift into unrelated colours without a deliberate design reason.

### 13. Reduce brand-colour intensity in dark mode
Dark themes often benefit from lower chroma in brand and accent colours. Preserve hue where possible, and adjust lightness only as needed for readable text and controls.

**Check:** accents feel integrated into the dark surface rather than overly vivid or visually vibrating.

### 14. Build shadows from subtle layers
Prefer a restrained combination of an edge, a close contact shadow and a softer lift shadow over one large, dark blur. Example starting point:

```css
box-shadow:
  0 0 0 1px rgb(0 0 0 / 0.06),
  0 2px 4px rgb(0 0 0 / 0.06),
  0 12px 28px -6px rgb(0 0 0 / 0.16);
```

**Check:** shadows are subtle, consistent and do not make surfaces look like floating stickers.

## Components, forms and tables

### 15. Put persistent labels above form fields
Inputs, selects and textareas should have visible labels associated programmatically with their controls. Use placeholders only for examples or hints, not as the only label. A search field may use a visible search icon and placeholder, but still needs an accessible name.

**Check:** users can identify each field even after entering a value, and assistive technology can identify it.

### 16. Right-align comparable numeric table values
Right-align quantities such as prices, counts, percentages and durations. Use tabular numerals and consistent decimal precision. Keep identifiers such as phone numbers and order IDs as text.

**Check:** digits and decimal places line up for easy comparison.

## Interface copy

### 17. Use sentence case
Use sentence case for buttons, labels, headings, menus and tabs. Capitalise the first word, proper nouns and acronyms; avoid title case for every word.

**Check:** UI labels are consistent and easy to scan.

### 18. Make button labels describe the outcome
Use a clear verb and the action's result: “Save changes”, “Create account” or “Send invite”. Avoid vague labels such as “Submit”, “OK” or “Confirm” when a more specific label is possible. Include the amount on payment actions.

**Check:** a user can predict what happens before pressing the button.

## States and landing pages

### 19. Give every empty state a next step
An empty state should explain what is empty, why the area exists or what belongs there, and provide a relevant next action. Choose the action based on the cause:
- Nothing created yet → create the first item.
- Search or filter has no results → clear filters or revise the search.
- Everything is complete → view history or the next relevant area.
- Access or loading problem → request access or retry.

**Check:** empty screens are not dead ends and their actions work.

### 20. Make the primary landing-page CTA unmistakable
On marketing and landing-page hero sections, make the primary call to action clearly more prominent than the secondary action. As a starting point, its font size may be around 1.5–1.7 times the secondary button's size, with padding and radius scaling proportionally. Do not apply this rule to ordinary product-screen controls.

**Check:** the primary action is visually obvious, the label fits on a 375px viewport, and the page has a clear action hierarchy.

## Final verification

- Render the screen at its intended size and at 375px wide.
- Inspect typography, control heights, padding and heading spacing.
- Check colour tokens, text contrast and dark-mode accents.
- Test every form field after typing.
- Test empty states and their actions.
- Search UI copy for inconsistent casing and vague button labels.
- Check destructive-action placement, table number alignment and landing-page CTA hierarchy.
- List any checks that could not be performed; never claim visual or interaction checks were completed if they were not.

## Credits and provenance

This skill is an independently edited and reorganised adaptation of the 20-tip checklist in **Charles Liu's `charles-design-tips`** skill. The underlying design guidance credits:
- **Dan Liu** — typography and colour guidance from his threads on text layout and colour selection.
- **Emil Kowalski** — design rules published at **aiforui.dev**.
- **Charles Liu** — original compilation and workflow framing.

This repository's version is named **Infinity Design Tips**. The original creators and sources are credited here; this branding does not imply that the underlying ideas originated with Infinity Tips.

## Licence

The source skill is distributed under the MIT License. The applicable copyright and permission notice is retained in the accompanying `LICENSE` file. See the source project for its original context and updates.
