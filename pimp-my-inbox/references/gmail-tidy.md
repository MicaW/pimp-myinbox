# Step 3: sort Gmail into labels

Do this after the person says yes (step 2 asks). Labels are added. Nothing is archived, deleted or moved out of the inbox.

## 1. Agree the label set

Start from this set and adjust it to their life (skip, rename or add):

| Label | What goes in it |
| --- | --- |
| Needs Action | Something they must do: pay, reply, confirm, chase. Also star these. |
| Friends & Family | Emails from real people they know. |
| Bills & Receipts | Recurring or owed money: energy, phone, broadband, council tax, insurance renewals, invoices, statements, subscriptions. |
| Purchases & Receipts | One-off order confirmations, receipts and delivery tracking only. |
| Admin & Accounts | Sign-ins, security, password resets, terms updates, banking app notices, council, appointments, property alerts. |
| Health | Medical, prescriptions, dental, optician. |
| Car | Repairs, insurance, finance, MOT. |
| Holidays & Retreats | Travel, flights, hotels, retreats. |
| Events & Courses | Tickets, workshops, webinars, festivals. |
| Jobs & Career | Job alerts, recruiters, applications. |
| Newsletters/<topic> | Newsletters they chose to get, split by 2 to 4 topics (for example AI, Design, Business, Other). |
| Promotional Materials | All other marketing: sales, new collections, review requests. |

Create missing labels with `create_label`. Keep the ids from `list_labels`.

## 2. Label existing mail

- Work through `in:inbox newer_than:12m` in batches of about 50 (`search_threads`, then `label_thread`).
- Judge by sender and subject first. Open a thread only when unsure.
- Use one main label per thread. Needs Action can sit alongside another label.
- Log progress to a file so a long job can resume.
- Report clear scams (phishing, fake prizes, impersonation) to the person in a list. Only mark them as spam if they say yes.

## 3. Keep new mail sorted with filters

The Gmail connector can't create filters, but Gmail can import them. Build a `mailFilters.xml` with one `<entry>` per rule:

```xml
<?xml version='1.0' encoding='UTF-8'?>
<feed xmlns='http://www.w3.org/2005/Atom' xmlns:apps='http://schemas.google.com/apps/2006'>
  <title>Mail Filters</title>
  <entry>
    <category term='filter'/>
    <title>Mail Filter</title>
    <apps:property name='from' value='bills@energy-company.example OR billing@phone-company.example'/>
    <apps:property name='label' value='Bills &amp; Receipts'/>
    <apps:property name='shouldNeverSpam' value='true'/>
  </entry>
</feed>
```

- Group senders by label, at most about 20 per `from` rule.
- Never use `shouldArchive` or `shouldTrash`.
- Send the person the file. They import it in Gmail: Settings, then Filters and Blocked Addresses, then Import filters.
- Escape `&` as `&amp;`.
