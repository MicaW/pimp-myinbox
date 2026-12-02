# Design notes

The template's look is called "concrete and safety orange": an east London, zine-meets-print feel. It was arrived at through several rounds of feedback, and the lessons below are worth keeping when you change it.

## Tokens

All tokens are defined on `.mx` in `templates/index.html`.

| Token | Value | Used for |
| --- | --- | --- |
| `--con` | #CFCAC1 | Concrete background, with a 24px grid in `--grid` #bcb6ab |
| `--ink` | #121212 | Text, dark cards, tab bar |
| `--or` | #FF4F12 | Safety orange: the lead insight, selected tab, urgent tags, ticks |
| `--ork` | #A82B00 | Orange text on light backgrounds (return dates, errors) |
| `--card` | #EDEAE3 | Light boxes |
| `--paper` | #FFFEFA | Receipt and calendar paper |

The newspaper uses its own variables on `.np`: `--np-bg` #F3EFE6 (newsprint), `--np-ink`, `--np-box`, `--np-rule`, `--np-bar` and `--np-barfg`. To recolour the News tab, change those six only.

## Fonts

All fonts are OFL-licensed and shipped in `assets/fonts`.

- **Archivo** (400, 500, 800) for UI and headlines.
- **Space Mono** (400, 700) for small labels, dates and the receipt.
- **Oswald 700** for newspaper headlines and the masthead.
- **Libre Caslon Text** for newspaper body text.

## Structure

- **Sticky header** (`.k-top`): the `[ pimp my inbox ]` mono line with the date, the "Hello, Name" heading and the 4-tab bar. Content scrolls under it.
- **Tabs** are CSS-only radio inputs. Panes show with `.mx:has(#mx-tN:checked)`.
- **Layout adapts with container queries**, not media queries, because the page sits inside the dashboard frame. Under 640px the calendar becomes a day list. From 760px some sections go side by side and the insight cards go 4 across.

## Lessons from user feedback

- **Phone first.** Check every change at 400px wide.
- **Insight cards must make sense on their own.** "£286" or "16 days" means nothing. "£286 on home and DIY since October" works.
- **Use one column for long text on phones.** Two narrow columns zig-zag the eye.
- **The calendar should say what's on each day**, using labelled chips, not dots.
- **Watch colour clashes.** Pastels and a pink newspaper fought the orange. Newsprint off-white with black type sits calmly beside it.
- **Section names need a different treatment from headlines.** The newspaper uses dark bars for sections so they don't blur into the lead headline.
- **Give sections room.** 40px between newspaper sections made it read top to bottom.
- **Ticks should feel satisfying.** The number turns into an orange tick, the item is crossed out and moves to the bottom.
- **When the direction is unclear, show options.** Render 2 or 3 small samples side by side (for example with `preview.py` plus a CSS override) and let the person pick before restyling the whole page.

## Page rules

The page is pasted as a JSON string, so:

- Use single quotes in HTML attributes and JS strings. No double quotes anywhere, and no backslashes.
- Use real characters (`£`, `→`, `·`, `—`) instead of escape codes.
- Don't hardcode currency outside `window.mx.money` and `mxSym`. For non-UK users, change `£` there.
- Every `<text>` value from data is set with `textContent`, never `innerHTML`. Only links starting with `https://` are clickable.
