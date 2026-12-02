# The 15 datasets

Each dataset is a JSON array of rows saved as `<id>.json`. The page reads them by id. `templates/sample-data/` has a made-up example of every one; copy their shape exactly.

General rules:

- `link` is a Gmail link to the thread: `https://mail.google.com/mail/?authuser=<their address>#all/<threadId>`. Use the thread id from `search_threads` or `get_thread`.
- Dates are `YYYY-MM-DD`. Times, where needed, are `YYYY-MM-DDTHH:MM` in local time.
- Amounts in `spending` and `subscriptions` are numbers (no currency sign). Elsewhere `amount` is display text such as `£12.50`.
- Write every human-facing string (`item`, `detail`, `text`, `headline`, `point`, `note`) as a plain sentence a friend would say. No em dashes.
- Drop anything already in the past unless the field says otherwise.
- Keep ids stable from week to week (same thing, same id), because the person's ticks are keyed on `actions[].id`.

## Reading Gmail efficiently

- `search_threads` with `THREAD_VIEW_SUMMARY` or `IDS_ONLY` to find threads. Previews can be incomplete, so use `get_thread` before relying on details.
- `get_thread` with `MINIMAL` gives subject and snippet. That's often enough for PayPal and Apple receipt amounts, and it's cheap.
- `get_thread` with `PLAIN_TEXT` gives the body. If a result is too big for the chat it is saved to a file. Parse it with Python and keep only what you need.
- Work in batches and save progress to files as you go.

## Today tab

### insights: the hero cards
`{id, big, text, kind, link}`, 4 to 6 rows, most important first.
- `big` must make sense on its own: who or what, plus the key number or date, in 3 to 7 words. Good: "Pulse Gym owes you £35", "Return the boots by 19 Dec". Never a bare number or date ("£35", "17 days"). The validator rejects those.
- `text`: one or two sentences, under 25 words, giving the detail and the next step.
- `kind`: Money, Deadline, Heads up or Pattern.
- Build these last, from the other datasets: money owed to them, a return window closing, a price rise, a charge after cancelling, a credit about to expire, their biggest spending category.

### actions: the to-do list
`{id, priority, item, detail, due, area, link}`
- `priority`: Urgent, This week, or When you can. Urgent and This week show first. The rest sit under "N more, when you have time".
- `item` starts with a verb ("Reply to Jo about…", "Check your council tax bill").
- `due` is short display text ("Waiting since 18 Nov", "Renews 6 Dec").
- Where to look: starred emails, the Needs Action label, personal emails with no reply from them (compare with `in:sent`), invoices, renewals, "action required", "please confirm", unanswered complaints, and promised payments that are now overdue.
- Personal replies the person is waiting to send are often the most important item, so ask yourself who is waiting on them.

### labels: what's new in each label
`{order, label, new, hot, headline, items:[{text, link}]}`
- One row per label they use, in a sensible order (action and people labels first, newsletters and promotions near the end).
- `new` counts threads with `label:"<name>" newer_than:7d`. For parent labels with sublabels, add up the sublabels.
- `hot` is true for labels that need them (Needs Action, Friends & Family), or when a row holds a renewal or a waiting personal email.
- `headline` names real senders or subjects in one sentence, under 25 words. Use "Quiet this week." when the count is 0.
- `items`: up to 3 useful emails. Leave it empty for newsletters, promotions and labels with no new emails.

### info: also in your inbox
`{item, detail, link}`, 3 to 6 rows. Useful news that needs no action: a complaint upheld, a bill unchanged, a case update.

### security: account alerts
`{what, date, note, link}`. New sign-ins, password resets and security warnings from the last 30 days. `note` says whether to act ("Nothing to do if it was you"). Flag anything that looks like phishing in `note`.

### stats
`{metric, value}`, exactly these metrics:
- Emails in the last 30 days
- Marketing emails in the last 30 days
- Starred as needing action
- Unread

## Calendar tab

### upcoming: things on a date
`{date, what, kind, amount, note, calendar, link}`
- `kind`: Appointment, Event, Payment, Renewal, Expiry or Delivery. It sets the chip colour.
- Sources include direct debit notices, renewal letters, appointment confirmations, voucher and credit expiries, return deadlines and expected deliveries.
- A payment worked out from a previous one gets `note: "Estimate, based on <date> payment"`.
- Cover today to about 60 days ahead.

### travel: bookings
`{start, end, what, detail, ref, link}`
- Flights, trains, hotels, festivals and tickets. `start` can include a time.
- `detail` holds what they need on the day: terminals, gates, apps to activate tickets, baggage.
- `ref` is the booking reference as display text.

### deliveries: parcels
`{what, carrier, status, date, link}`. The last 14 days of shipping and delivery emails, one row per parcel, with the latest status.

### events: might interest you
`{what, when, status, note, link}`. Events from newsletters and venues they follow. Set `status` to "Booked" for ones they have tickets for, which are hidden here because they show under Bookings.

## News tab

### newsletters: the newspaper
`{topic, headline, point, source, date, link}`, 15 to 25 rows from the last 7 days.
- Group them into 3 to 6 topics that fit the person (for example AI, Design and ideas, Wellbeing, Causes you follow).
- `headline`: a short newspaper headline in your own words.
- `point`: the one thing worth knowing, in one or two sentences, in your own words. Never copy paragraphs.
- Skip pure sales emails. Use one row per story, so a digest newsletter can give several rows.

### unsubscribe: who shouts loudest
`{sender, emails, note}`, the top 12 marketing senders in the last 30 days. `note` gives a short, neutral verdict ("Sales", "Keep if you use the points"). The page never unsubscribes anyone.

## Money tab

### spending: the itemised receipt
`{id, date, shop, item, qty, amount, currency, category, return_by, status, note, link}`
- One row per item, not per order. Read order confirmations, receipts and PayPal receipts.
- `amount` is the line price as a number, or `null` if the email doesn't give it (some Apple receipts don't). `currency` is GBP, EUR, USD and so on.
- `category`: a short word such as Home, Clothes, Food, Pets, Tech, Gifts or Beauty. Put subscriptions under `Subscriptions` (the receipt skips them).
- `return_by`: a date if the email states one or you can work it out, otherwise "Not returnable" or empty.
  - Set `status: "Estimate"` when you worked it out.
  - UK defaults: 14 days from delivery for online orders, Amazon 30 days, John Lewis 35 days. Check the shop's own policy when you can.
- `id` should be stable, for example `shop-date-n`.
- Weekly runs add new rows and keep old ones. Never drop history.

### subscriptions: regular costs
`{name, group, via, amount, cadence, next, status, note}`
- `cadence`: Monthly, Yearly or Weekly. `via`: Direct debit, Card, PayPal or Apple.
- `status`: Active, Check or Cancelled. Use Check for anything that looks forgotten or still charging after cancelling.
- `next` is the next charge date (estimated if needed).

### money: money back and price changes
`{kind, what, amount, date, note, link}`
- `kind`: "Money owed to you", "Price rise", "Charged after cancelling", "Refund on the way" or "Credit expiring".
- Look for complaints upheld, promised refunds, renewal letters with new prices, and charges after a cancellation email.

## Store documents (Data artifact)

Each dataset also needs a document at `datasets/<id>`:

```json
{
  "title": "Things that need you",
  "description": "Action items Claude picked out of your Gmail: replies owed, bills to check, deadlines.",
  "schedule": "Rewritten weekly by Claude from your Gmail (Sunday evening).",
  "source": {"kind": "file", "url": "/_blob/<id from upload_asset>", "name": "actions.json", "format": "json"},
  "staleAfterHours": 336,
  "updated": {"at": "<ISO time>", "by": "Claude (read from Gmail)"}
}
```

Give each a short, plain `title` such as "Key insights", "What's new in each label", "Things on a date", "Bookings", "Parcels", "Events", "Also in your inbox", "Account alerts", "Inbox counts", "Busiest marketing senders", "Newsletter stories", "Money back and price changes", "Regular costs" or "Everything you bought".
