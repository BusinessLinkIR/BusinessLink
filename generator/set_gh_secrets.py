#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Set GitHub Actions secrets for BusinessLinkIR/BusinessLink (run once)."""
import base64, json, sys, urllib.request
from pathlib import Path
from nacl import encoding, public

GH_TOKEN = sys.argv[1].strip()
CF_TOKEN = Path('/home/z/my-project/scripts/.secrets/cf_token').read_text().strip()
CF_ACCOUNT = '30d821e10d31d5a0b4b4cb517c524843'
REPO = 'BusinessLinkIR/BusinessLink'
API = f'https://api.github.com/repos/{REPO}'

def req(path, data=None, method='GET'):
    r = urllib.request.Request(API + path, method=method,
        data=json.dumps(data).encode() if data else None,
        headers={'Authorization': f'token {GH_TOKEN}', 'Accept': 'application/vnd.github+json',
                 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r) as res:
        return res.status, res.read()

status, body = req('/actions/secrets/public-key')
pk = json.loads(body)
k = public.SealedBox(public.PublicKey(pk['key'].encode(), encoding.Base64Encoder()))

def put_secret(name, value):
    enc = base64.b64encode(k.encrypt(value.encode())).decode()
    st, _ = req(f'/actions/secrets/{name}', {'encrypted_value': enc, 'key_id': pk['key_id']}, 'PUT')
    print(name, '->', 'set' if st in (201, 204) else f'HTTP {st}')

put_secret('CLOUDFLARE_API_TOKEN', CF_TOKEN)
put_secret('CLOUDFLARE_ACCOUNT_ID', CF_ACCOUNT)
print('done')
