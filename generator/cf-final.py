#!/usr/bin/env python3
"""HamAfza - Cloudflare API final steps: project status, attach custom domains, zone check."""
import json, sys, urllib.request

TOKEN = None  # passed via env CF_TOKEN
import os
TOKEN = os.environ['CF_TOKEN']
ACC = os.environ.get('CF_ACCOUNT', '30d821e10d31d5a0b4b4cb517c524843')
API = 'https://api.cloudflare.com/client/v4'

def call(method, path, data=None):
    req = urllib.request.Request(API + path, method=method,
        headers={'Authorization': f'Bearer {TOKEN}', 'Content-Type': 'application/json'},
        data=json.dumps(data).encode() if data else None)
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return json.load(e)

print('=== Pages projects in account ===')
pr = call('GET', f'/accounts/{ACC}/pages/projects')
for p in (pr.get('result') or []):
    print('project:', p['name'], '| domains:', p.get('domains'), '| subdomain:', p.get('subdomain'))

print('\n=== attach businesslink.ir + www to project ===')
target = 'hamafza'
for dom in ['businesslink.ir', 'www.businesslink.ir']:
    r = call('POST', f'/accounts/{ACC}/pages/projects/{target}/domains', {'name': dom})
    ok = r.get('success')
    errs = r.get('errors') or []
    print(dom, '->', 'attached/ok' if ok else ('error: ' + '; '.join(f"{e.get('code')} {e.get('message')}" for e in errs)))
    if r.get('result') and isinstance(r['result'], dict):
        st = r['result'].get('status')
        vd = r['result'].get('validation_data') or {}
        if vd:
            print('   validation needed:', json.dumps(vd, ensure_ascii=False))

print('\n=== zone check ===')
zr = call('GET', '/zones?name=businesslink.ir')
zones = zr.get('result') or []
if zones:
    z = zones[0]
    print('zone businesslink.ir found:', z['id'], '| status:', z['status'], '| name servers:', z.get('name_servers'))
else:
    print('zone businesslink.ir NOT in this account -> domain must be added to Cloudflare (Add a site) and nameservers pointed to Cloudflare')

print('\n=== domain status after attach ===')
dr = call('GET', f'/accounts/{ACC}/pages/projects/{target}/domains')
for d in (dr.get('result') or []):
    print(d.get('name'), '| status:', d.get('status'), '| validation:', json.dumps(d.get('validation_data') or {}, ensure_ascii=False))
