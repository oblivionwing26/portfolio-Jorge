#!/usr/bin/env python3
"""Minimal fal queue client: falrun.py <endpoint> <json-input-file|-> <outdir> [name]
Submits, polls, saves response JSON and downloads every URL it finds."""
import json, sys, time, os, urllib.request, re

ep, inp, out = sys.argv[1], sys.argv[2], sys.argv[3]
name = sys.argv[4] if len(sys.argv) > 4 else 'out'
os.makedirs(out, exist_ok=True)
data = json.load(sys.stdin if inp == '-' else open(inp))
H = {'Authorization': 'Key dummy', 'Content-Type': 'application/json'}

def req(url, body=None, method=None):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, headers=H, method=method)
    with urllib.request.urlopen(r, timeout=120) as f:
        return json.loads(f.read())

sub = req(f'https://queue.fal.run/{ep}', data)
rid = sub['request_id']
print('request', rid, flush=True)
t0 = time.time()
while True:
    st = req(sub['status_url'])
    if st['status'] == 'COMPLETED':
        break
    if time.time() - t0 > 1500:
        print('timeout'); sys.exit(1)
    time.sleep(4)
res = req(sub['response_url'])
json.dump(res, open(f'{out}/{name}.json', 'w'), indent=1)
urls = re.findall(r'https://[^"\s]+', json.dumps(res))
for i, u in enumerate(dict.fromkeys(urls)):
    ext = os.path.splitext(u.split('?')[0])[1] or '.bin'
    fn = f'{out}/{name}{"" if i == 0 else "_" + str(i)}{ext}'
    try:
        urllib.request.urlretrieve(u, fn)
        print('saved', fn, os.path.getsize(fn))
    except Exception as e:
        print('fail', u, e)
with open(f'{out}/fal_manifest.jsonl', 'a') as f:
    f.write(json.dumps({'endpoint': ep, 'input': data, 'request_id': rid, 'name': name, 'secs': round(time.time() - t0)}) + '\n')
print('done in', round(time.time() - t0), 's')
