#!/usr/bin/env python3
"""Check a folder of dataset JSON files against the shapes the page expects.

Usage: python3 scripts/validate_data.py ./my-data
Prints one line per problem and exits 1 if any were found.
"""
import json, pathlib, re, sys

DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
REQUIRED = {
    'actions': ['id', 'priority', 'item', 'detail', 'due', 'link'],
    'insights': ['id', 'big', 'text', 'kind', 'link'],
    'labels': ['order', 'label', 'new', 'hot', 'headline', 'items'],
    'upcoming': ['date', 'what', 'kind', 'amount', 'note', 'link'],
    'travel': ['start', 'what', 'detail', 'link'],
    'deliveries': ['what', 'carrier', 'status', 'date', 'link'],
    'events': ['what', 'when', 'status', 'link'],
    'info': ['item', 'detail', 'link'],
    'security': ['what', 'date', 'note', 'link'],
    'stats': ['metric', 'value'],
    'unsubscribe': ['sender', 'emails', 'note'],
    'newsletters': ['topic', 'headline', 'point', 'source', 'date', 'link'],
    'money': ['kind', 'what', 'amount', 'date', 'note', 'link'],
    'subscriptions': ['name', 'via', 'amount', 'cadence', 'next', 'status', 'note'],
    'spending': ['id', 'date', 'shop', 'item', 'qty', 'amount', 'currency', 'category', 'return_by', 'status', 'note', 'link'],
}
ENUMS = {
    ('actions', 'priority'): {'Urgent', 'This week', 'When you can'},
    ('insights', 'kind'): {'Money', 'Deadline', 'Heads up', 'Pattern'},
    ('upcoming', 'kind'): {'Appointment', 'Event', 'Payment', 'Renewal', 'Expiry', 'Delivery'},
    ('subscriptions', 'status'): {'Active', 'Check', 'Cancelled'},
}
DATE_FIELDS = {('upcoming', 'date'), ('spending', 'date'), ('newsletters', 'date'), ('deliveries', 'date'), ('security', 'date')}


def main(folder):
    problems = []
    for name, fields in REQUIRED.items():
        f = pathlib.Path(folder) / (name + '.json')
        if not f.exists():
            problems.append(f'{name}: file missing (the section will show as empty)')
            continue
        try:
            rows = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            problems.append(f'{name}: not valid JSON ({e})')
            continue
        if not isinstance(rows, list):
            problems.append(f'{name}: must be a JSON array of rows')
            continue
        for i, r in enumerate(rows):
            for k in fields:
                if k not in r:
                    problems.append(f'{name}[{i}]: missing "{k}"')
            for (ds, k), ok in ENUMS.items():
                if ds == name and k in r and r[k] not in ok:
                    problems.append(f'{name}[{i}].{k} = {r[k]!r}, expected one of {sorted(ok)}')
            for (ds, k) in DATE_FIELDS:
                if ds == name and r.get(k) and not DATE.match(str(r[k])):
                    problems.append(f'{name}[{i}].{k} = {r[k]!r}, expected YYYY-MM-DD')
            link = r.get('link')
            if link and not str(link).startswith('https://'):
                problems.append(f'{name}[{i}].link must start with https://')
            if name == 'spending' and r.get('amount') is not None and not isinstance(r.get('amount'), (int, float)):
                problems.append(f'spending[{i}].amount must be a number or null')
            if name == 'insights' and re.fullmatch(r'[£$€+\-\d.,\s%]+|\d+ (days?|weeks?)|\d{1,2} \w{3}', str(r.get('big', ''))):
                problems.append(f'insights[{i}].big = {r["big"]!r} is a bare number or date; write a full statement')
    for p in problems:
        print(p)
    print('OK' if not problems else f'{len(problems)} problem(s)')
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'data')
