"""Offline preflight or reconciliation of Postiz MCP video schedules. Never posts."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
from zoneinfo import ZoneInfo


def instant(value, *, postiz=False):
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        if not postiz:
            raise ValueError(f'Provide an explicit UTC offset for {value}')
        # The MCP postsListTool returns UTC even when publishDate has no suffix.
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def compare(requests, rows, before, now, zone):
    slots, contents = set(), set()
    counts = Counter(p.get('id') for p in rows)
    channels = {c: n for n, c in enumerate(dict.fromkeys(r['integrationId'] for r in requests), 1)}
    for i, request in enumerate(requests, 1):
        channel = request['integrationId']
        date = instant(request['date'])
        items = request['postsAndComments']
        if len(items) != 1:
            yield 'INVALID', f'{i:03d} expected one video post'
            continue
        item = items[0]
        text = item['content']
        opts = {pair['key']: pair['value'] for pair in request['settings']}
        slot = (channel, date)
        caption = (channel, text)
        label = f"{i:03d} {date.astimezone(zone):%Y-%m-%d %H:%M %Z}"
        matches = [p for p in rows if p['integrationId'] == channel]
        network = matches[0]['platform'] if matches else 'channel'
        label += f' {network} #{channels[channel]}'
        same_slot = [p for p in matches if instant(p['publishDate'], postiz=True) == date]
        if (request['type'] != 'schedule' or not channel or not text.strip()
                or len(item.get('attachments', [])) != 1 or not item['attachments'][0]):
            status = 'INVALID'
        elif slot in slots or caption in contents:
            status = 'DUPLICATE_PLAN'
        elif len(same_slot) > 1:
            status = 'DUPLICATE_SLOT'
        elif any(p['content'] == text and p not in same_slot for p in matches):
            status = 'REPEATED_CAPTION'
        elif not same_slot:
            status = ('FREE' if date > now else 'PAST') if before else 'MISSING'
        else:
            p = same_slot[0]
            if not p.get('id') or counts[p['id']] != 1:
                status = 'CHECK_ID'
            elif p['content'] != text:
                status = 'OCCUPIED'
            elif p['state'] != 'QUEUE' or p.get('error'):
                status = 'CHECK_STATE'
            elif any(p['settings'].get(k) != v for k, v in opts.items()):
                status = 'SETTINGS_CHANGED'
            else:
                status = 'ALREADY_QUEUED' if before else 'MATCH'
        slots.add(slot)
        contents.add(caption)
        yield status, label


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=['before', 'after'])
    parser.add_argument('queue', type=Path, help='postsListTool output containing posts')
    parser.add_argument('requests', nargs='+', type=Path, help='JSON payload(s) with socialPost')
    parser.add_argument('--expect', type=int, required=True, help='intended number of channel entries')
    parser.add_argument('--zone', default='Europe/Paris')
    args = parser.parse_args()
    rows = json.loads(args.queue.read_text())['posts']
    requests = [p for f in args.requests for p in json.loads(f.read_text())['socialPost']]
    if len(requests) != args.expect or not requests or not isinstance(rows, list):
        parser.error(f'Check queue and expected count ({len(requests)} requests, expected {args.expect})')
    before = args.phase == 'before'
    counts = Counter()
    for status, label in compare(requests, rows, before, datetime.now(timezone.utc), ZoneInfo(args.zone)):
        print(label, status)
        counts[status] += 1
    print(dict(counts))
    if counts['FREE' if before else 'MATCH'] != len(requests):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
