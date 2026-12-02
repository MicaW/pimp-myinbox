# Pimp my inbox

**A Claude skill that sorts your Gmail and turns it into a dashboard you can actually digest.**

You give Claude access to your Gmail. It reads your inbox, sorts it into clear labels, and pulls out what matters: what you need to do, what's coming up, what you bought, what you're owed, and what your newsletters said. It then shows all of that as a private, phone-friendly dashboard, and refreshes it every week.

| Today | Calendar | News | Money |
| --- | --- | --- | --- |
| ![Today tab](docs/1-today.png) | ![Calendar tab](docs/2-calendar.png) | ![News tab](docs/3-news.png) | ![Money tab](docs/4-money.png) |

*Screenshots use made-up sample data.*

**New here? Follow the step-by-step [setup guide](SETUP.md).** It takes about 10 minutes, then Claude does the rest.

---

## At a glance

```mermaid
flowchart LR
  subgraph IN[What goes in]
    A[Your Gmail<br/>read through the Gmail connector]
    B[A few answers from you<br/>name, country, how far back]
  end
  subgraph MID[What Claude does]
    C[1. Sorts your inbox<br/>into labels]
    D[2. Reads and extracts<br/>actions, dates, orders,<br/>bills, newsletters]
    E[3. Builds 15 small<br/>data files]
    F[4. Previews and<br/>checks the page]
  end
  subgraph OUT[What you get]
    G[A sorted Gmail]
    H[A private dashboard<br/>Today, Calendar, News, Money]
    I[A weekly refresh<br/>every Sunday evening]
  end
  A --> C --> D --> E --> F --> H
  B --> C
  C --> G
  H --> I
```

### Inputs

| Input | Where it comes from | Why it's needed |
| --- | --- | --- |
| Your Gmail | The Gmail connector in Claude, which you sign in to yourself | It's the only source of information |
| Your first name | You, in the first chat | For "Hello, Name" and "The Name Times" |
| Your country | You (UK by default) | For date and money formats and your refund rights |
| How far back to read | You (3 months by default, up to 12) | It decides how complete your spending history is |
| OK to sort your inbox | You, with a yes | Claude only adds labels once you agree |

### Outputs

| Output | What it is | Where it lives |
| --- | --- | --- |
| **A sorted Gmail** | Your emails labelled into about 12 clear groups (Needs Action, Friends & Family, Bills, Purchases, Admin, Travel, Newsletters and so on), plus a filter file so new mail sorts itself | In your Gmail. Nothing is archived or deleted |
| **A dashboard** | One page with four tabs (Today, Calendar, News, Money) that works on your phone | A private Claude artifact that only you can see |
| **Tick-off to-do list** | Tap a task when it's done; your ticks sync between devices | Saved privately to your Claude account |
| **A weekly refresh** | A scheduled task that rereads Gmail and rewrites the dashboard | Runs in Claude every Sunday evening |

### What the dashboard shows

| Tab | What you see |
| --- | --- |
| **Today** | 4 to 6 headline cards in plain English ("Pulse Gym owes you £35", "Return the boots by 19 Dec"), your to-do list with the most urgent first, and what changed in each Gmail label this week |
| **Calendar** | What's on each day this month and next: bills, renewals, expiry dates, appointments, deliveries. Plus your bookings with references, parcels and events you might like |
| **News** | Your newsletters rewritten as a short newspaper, grouped by topic, plus a list of who sends you the most marketing |
| **Money** | An itemised receipt of everything you bought across every shop, what you can still return and by when, your regular monthly costs, and money you're owed or price rises |

---

## What the skill can do

- **Sort a messy inbox** into clear labels without archiving or deleting anything, and write Gmail filters so it stays sorted.
- **Find what needs you:** unanswered personal emails, unpaid invoices, overdue refunds, renewals and deadlines.
- **Read receipts at item level:** what you bought, not just the shop name, including return-by dates.
- **Spot money issues:** charges after you cancelled, price rises at renewal, credits about to expire.
- **Summarise newsletters** into a headline and the one thing worth knowing.
- **Put dates on a calendar:** payments, renewals, expiry dates and bookings it finds in your email.
- **Write insights a person would say**, as full sentences with the number in context.
- **Build and publish a working dashboard**, check it renders properly, and keep it fresh every week.

---

## Exactly what happens, step by step

The first run takes one long chat session (roughly 30 to 90 minutes, depending on how big your inbox is). Claude keeps a task list on screen so you can see where it's up to.

### Step 1. Check the tools (about 1 minute)
Claude checks that Gmail is connected and that it can make dashboards and scheduled tasks. If something's missing, it tells you what to switch on and stops.

### Step 2. Ask you a few questions (about 2 minutes)
One message, up to four questions:
1. Your first name.
2. Your country.
3. How far back to read.
4. Whether it can sort your inbox into labels.

If you don't answer, it uses sensible defaults and tells you which.

### Step 3. Sort your Gmail (about 10 to 40 minutes)
With your OK, Claude:
1. Proposes a label set and adjusts it to your life.
2. Creates any labels you don't have yet.
3. Works through your inbox in batches of about 50, judging each email by sender and subject, and adds one main label.
4. Stars and labels anything that needs you as **Needs Action**.
5. Lists clear scams for you to check (it only reports them as spam if you say so).
6. Gives you a `mailFilters.xml` file to import in Gmail, so new mail sorts itself.

Nothing is archived, deleted, moved out of your inbox, replied to or unsubscribed from.

### Step 4. Read and extract (about 10 to 30 minutes)
Claude searches your Gmail and pulls the useful facts into 15 small data files:

| File | What goes in it |
| --- | --- |
| actions | Things you need to do, with why and a link |
| insights | The 4 to 6 headline cards |
| labels | How many new emails each label got this week, and the key ones |
| upcoming | Dated things: payments, renewals, expiries, appointments |
| travel | Flights, trains, hotels, tickets, with references |
| deliveries | Parcels from the last two weeks |
| events | Events from newsletters and venues you follow |
| info | Useful news that needs no action |
| security | Sign-ins and security alerts, with phishing flagged |
| stats | Email counts for the last 30 days |
| unsubscribe | Your 12 busiest marketing senders |
| newsletters | Newsletter stories rewritten as headlines and one-line points |
| spending | One row per item bought, with price and return-by date |
| subscriptions | Regular costs, when they next charge and how |
| money | Money owed to you, price rises, charges after cancelling |

Every row links back to its email. Anything Claude works out rather than reads (such as a return date from a shop's policy) is marked as an estimate.

### Step 5. Check the data and preview (about 5 minutes)
1. Claude runs a checker over the 15 files and fixes any problems.
2. It builds a preview of the dashboard and takes phone-sized screenshots of each tab.
3. It looks for anything cut off or empty, then shows you the Today screen.

If you want a different look, it shows two or three small options side by side first.

### Step 6. Publish your dashboard (about 5 minutes)
Claude creates a private Claude artifact, uploads the fonts and data, and writes the page. It then reads the page's own error report and fixes anything that failed.

### Step 7. Schedule the weekly refresh (about 1 minute)
Claude sets up one scheduled task for Sunday evening. Each week it:
1. Rereads Gmail.
2. Keeps your to-do ids the same, so your ticks stay.
3. Adds new purchases without losing old ones.
4. Drops anything in the past.
5. Rewrites the headline cards.

### Step 8. Hand over (about 1 minute)
You get:
- the link,
- one line on each tab,
- what was estimated,
- when it next refreshes,
- a few security tips.

---

## How it keeps you safe

- **It reads; it doesn't act.** Claude never sends, replies, forwards, deletes, archives or unsubscribes. The only change to your Gmail is adding labels, and only after you say yes.
- **Emails can't give it orders.** Instructions hidden in an email are treated as text, and suspicious ones are flagged as possible phishing.
- **It's private.** The dashboard is visible only to you unless you share it, and your ticks are private even from other editors.
- **No card numbers.** Card numbers, bank details, passwords and ID numbers are never stored.
- **Everything is checkable.** Every figure links to its email, and estimates are labelled.

Full rules: [`pimp-my-inbox/references/privacy-and-safety.md`](pimp-my-inbox/references/privacy-and-safety.md).

Tip: in Claude's connector settings, set Gmail's send, delete and trash tools to need your approval. The dashboard never needs them.

---

## What you need

- A Claude plan with skills and code execution turned on.
- The **Gmail** connector, connected.
- Claude artifacts (the **Data** type) and scheduled tasks.

## Install

Full step-by-step instructions, with every click, are in **[SETUP.md](SETUP.md)**. The short version:

1. In Claude, turn on **code execution** and **skills**, and connect **Gmail**.
2. Download [`pimp-my-inbox.zip`](https://github.com/MicaW/pimp-myinbox/raw/main/dist/pimp-my-inbox.zip). Don't unzip it.
3. In Claude, go to **Customize → Skills → + → Create skill → Upload a skill**, and choose the ZIP.
4. Open a new chat and type **Pimp my inbox**.

## Limits

- It refreshes weekly, not live.
- It only sees purchases that sent an email, so card taps in shops won't appear.
- Some receipts (Apple, for example) don't list item prices.
- Return-by dates are estimates unless the email gives one.

---

## What's in this repo

```
pimp-my-inbox/                 the skill (this folder is what's zipped)
  SKILL.md                     the steps Claude follows
  references/
    gmail-tidy.md              step 3: labels, sorting and Gmail filters
    datasets.md                step 4: the 15 data files and how to fill them
    publishing.md              step 6: creating and checking the dashboard
    weekly-tasks.md            step 7: the weekly refresh prompt
    design.md                  the look, and lessons from real feedback
    privacy-and-safety.md      the rules Claude follows, and tips for you
  templates/
    index.html                 the dashboard page (no personal data)
    sample-data/               made-up data for every file
  assets/fonts/                Archivo, Space Mono, Oswald, Libre Caslon (OFL)
  scripts/
    validate_data.py           step 5: checks the data files
    preview.py                 step 5: local preview and phone screenshots
    prepare_page.py            step 6: fills in and flattens the page
dist/pimp-my-inbox.zip         the ready-to-upload skill
docs/                          screenshots for this README
```

To preview the template with sample data:

```
cd pimp-my-inbox
python3 scripts/preview.py --shots ./shots   # screenshots need: pip install playwright && playwright install chromium
```

## Licence

Code and docs: MIT (see `LICENSE`). Fonts: SIL Open Font License (see `pimp-my-inbox/assets/fonts`). d3: ISC (see `pimp-my-inbox/scripts/vendor`).
