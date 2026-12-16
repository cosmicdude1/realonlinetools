#!/usr/bin/env python3
"""Submit every sitemap URL to IndexNow (Bing, Yandex, Seznam, Naver...).

Run AFTER a deploy is live:   python3 scripts/indexnow.py
Google does not use IndexNow - for Google, submit sitemap.xml in Search Console.
The key file /9acc0dee73e6a64caffa7ddb21fb77e6.txt must be deployed at the site root.
"""
import json, os, re, urllib.request

KEY = "9acc0dee73e6a64caffa7ddb21fb77e6"
HOST = "realonlinetools.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

urls = re.findall(r"<loc>(.*?)</loc>", open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(f"IndexNow: HTTP {r.status} for {len(urls)} URLs (200/202 = accepted)")
