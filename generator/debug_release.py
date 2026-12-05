#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Debug: try creating v2.7.0 release and print the 422 body."""
import json, sys, urllib.request, subprocess
GH_TOKEN = sys.argv[1].strip()
API = 'https://api.github.com/repos/BusinessLinkIR/BusinessLink'
H = {'Authorization': f'token {GH_TOKEN}', 'Accept': 'application/vnd.github+json',
     'Content-Type': 'application/json'}
sha = subprocess.check_output(['git', 'rev-parse', 'aadc901'], text=True).strip()[:10]
body = {'tag_name': 'v2.7.0', 'target_commitish': sha, 'name': 'HamAfza / BusinessLink v2.7.0',
        'body': 'test', 'draft': False, 'prerelease': False}
r = urllib.request.Request(API + '/releases', method='POST', data=json.dumps(body).encode(), headers=H)
try:
    with urllib.request.urlopen(r) as res:
        print('OK', res.status)
except urllib.error.HTTPError as e:
    print('ERR', e.code, e.read().decode()[:400])
