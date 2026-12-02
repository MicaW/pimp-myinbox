# Pimp my inbox

A Claude skill that turns your Gmail into a private, phone-first dashboard you'll actually want to open.

| Today | Calendar | News | Money |
| --- | --- | --- | --- |
| ![Today tab](docs/1-today.png) | ![Calendar tab](docs/2-calendar.png) | ![News tab](docs/3-news.png) | ![Money tab](docs/4-money.png) |

*Screenshots use made-up sample data.*

## What it does

- **Today:** a few plain-English insight cards ("Pulse Gym owes you £35", "Return the boots by 19 Dec"), a to-do list you can tick off, and what's new in each Gmail label this week.
- **Calendar:** what's on each day, with bills, renewals, expiry dates and appointments found in your email, plus bookings, parcels and events.
- **News:** the newsletters you never read, rewritten as a newspaper, plus who sends you the most marketing.
- **Money:** an itemised receipt across every shop (items, not just the shop name), what you can still return and by when, your regular costs, and refunds owed and price rises.

Claude builds it once from your inbox, then refreshes it every week with a scheduled task.

## How it stays safe

- **Read only.** It never sends, deletes, archives, unsubscribes or replies.
- **Private.** The dashboard is a private Claude artifact, and only you can see it unless you share it.
- **No card numbers.** Card and bank numbers are never stored, and everything links back to the original email.
- **Estimates are labelled**, such as return dates worked out from a shop's policy.

See [`pimp-my-inbox/references/privacy-and-safety.md`](pimp-my-inbox/references/privacy-and-safety.md) for the full rules and the security tips the skill gives you.

## What you need

- A Claude plan with skills and code execution turned on.
- The **Gmail** connector, connected in Claude.
- Artifacts with the **Data** type, and scheduled tasks (for the weekly refresh).

## Install

1. Download `dist/pimp-my-inbox.zip` from this repo.
2. In Claude, go to **Customize → Skills**, choose **+ → Create skill → Upload a skill**, and upload the ZIP.
3. Start a new chat and say **"Pimp my inbox"**.

Claude asks a few quick questions (your first name, country, how far back to read, and whether to tidy Gmail into labels first). Then it builds the dashboard, shows you a preview, publishes it and schedules the weekly refresh. The first build takes one long session.

If you use Claude Code, copy the `pimp-my-inbox` folder into your skills directory instead.

## What's in the skill

```
pimp-my-inbox/
  SKILL.md                     the steps Claude follows
  references/
    datasets.md                the 15 datasets, their fields and the Gmail searches that fill them
    publishing.md              how the Data artifact is created and checked
    weekly-tasks.md            the weekly refresh prompt
    design.md                  the look, and the lessons from real feedback
    gmail-tidy.md              optional: labels and importable Gmail filters
    privacy-and-safety.md      rules Claude follows and tips for you
  templates/
    index.html                 the dashboard page (no personal data)
    sample-data/               made-up data for every dataset
  assets/fonts/                Archivo, Space Mono, Oswald, Libre Caslon (OFL)
  scripts/
    preview.py                 local preview and phone screenshots
    validate_data.py           checks the datasets before publishing
    prepare_page.py            fills and flattens the page for publishing
```

To preview the template yourself:

```
cd pimp-my-inbox
python3 scripts/preview.py --shots ./shots   # screenshots need: pip install playwright && playwright install chromium
```

## Limits

- It refreshes weekly, not live.
- It only sees purchases that sent an email. Tapping a card in a shop won't show up.
- Some receipts (Apple, for example) don't list item prices.
- Return-by dates are estimates unless the email states one.

## Licence

Code and docs are under the MIT licence (see `LICENSE`). The fonts are under the SIL Open Font License (see `pimp-my-inbox/assets/fonts`). d3 is ISC-licensed (see `pimp-my-inbox/scripts/vendor`).
