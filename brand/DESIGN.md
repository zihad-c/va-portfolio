# Brand: zihadchowdhury.com

Pulled from the live site on 2026-12-06 (`assets/css/tokens.css` and `assets/css/styles.css`).
The portfolio reuses these values so it reads as the same brand as the main site.

- `tokens.css`: the site's design tokens, copied verbatim. Load it first.
- `site-styles.reference.css`: the main site's full stylesheet, kept as a reference for components (not loaded as-is).
- `images/logo-96.png`, `images/favicon-192.png`: logo and favicon.

## Look

Light, warm and calm: off-white page, white cards with thin warm-grey borders, one navy brand colour, no gradients.
Real portrait photography, simple line icons, generous whitespace. Headings are short, plain statements
("The busywork, handled.").

## Colour

| Token | Value | Role |
|---|---|---|
| `--c-bg` | `#FAF8F4` | Page background (warm off-white) |
| `--c-surface` | `#FFFFFF` | Cards, proof strip, pills |
| `--c-surface-2` | `#F1EEE7` | Alternate sections, icon tiles, hover fill |
| `--c-border` | `#E4E0D6` | Card borders, dividers |
| `--c-text` | `#1B1D23` | Headings and body text |
| `--c-text-2` | `#555B66` | Secondary text, labels, nav links |
| `--c-primary` | `#1E3A8A` | Brand navy: primary buttons, icons, numbers, contact band |
| `--c-primary-hover` | `#172E6E` | Primary button hover |
| `--c-accent` | `#3B5BDB` | Text links, focus ring |
| `--c-on-primary` | `#FFFFFF` | Text on navy |
| `--c-success` / `--c-error` | `#1F7A4D` / `#B42318` | Status only |

## Type

- Headings: **Poppins** 600 (500 for FAQ questions), letter-spacing −0.015em (h1 −0.03em).
- Body: **Inter** 400 / 500 / 600, line-height 1.7.
- Google Fonts: `family=Inter:wght@400;500;600&family=Poppins:wght@500;600&display=swap`
- Sizes: h1 `clamp(2.5rem, 5vw, 3.75rem)`, h2 `2.25rem`, h3 `1.1875rem` in use, lead `1.25rem`,
  body `1.0625rem`, small `0.9375rem`, label `0.8125rem`.
- Section labels: Inter 500, uppercase, letter-spacing .08em, `--c-text-2`, above each h2.

## Space, shape, depth

- Spacing scale 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96 / 128 px (`--s-1` … `--s-10`).
- Container 1120px + 24px gutters. Section padding 96px (64px under 720px).
- Radius: 8px buttons and icon tiles, 16px cards, 24px photos, 999px pills.
- Shadow (photos and floating quote only): `0 1px 2px rgb(27 29 35 / .06), 0 8px 24px rgb(27 29 35 / .06)`.
- Cards are flat: white, 1px `--c-border`, 32px padding (24px on mobile).

## Components to reuse

- **Header**: sticky, 72px, page-colour background; border appears on scroll. Logo tile 40px + name in Poppins 600.
  Nav links in `--c-text-2`, then a small primary button. Hamburger under 820px.
- **Buttons**: 48px tall (40px small), 8px radius, Inter 500 15px.
  Primary navy / Secondary outlined in text colour / Light (white on navy band).
- **Case card** (already designed on the main site, hidden there): client type label, h3 title, then
  Problem / What I did / Result as a definition list with navy `dt`. This is the natural template for each assignment.
- **Tool pills**: white, bordered, fully rounded.
- **Contact band**: full-width navy, white h2, white "Book a free 20-min call" button.
- **Footer**: small grey text, © line left, email / LinkedIn / Facebook right.

## Links back to the main site

- Home: https://zihadchowdhury.com/
- Booking: https://calendly.com/zihadchowdhury/discovery-call
- Email: hello@zihadchowdhury.com · LinkedIn: https://www.linkedin.com/in/zihad-chowdhury/

## Accessibility already in the brand

Skip link, visible 3px `--c-accent` focus ring, reduced-motion respected, 44px+ touch targets.
Navy `#1E3A8A` on white and `#1B1D23` / `#555B66` on `#FAF8F4` all pass WCAG AA for body text.
