import json, re, sys, urllib.request, pathlib
src, out = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]
body = json.dumps({"text": src.read_text(encoding="utf-8"), "mode": "gfm", "context": "myselfusman/myselfusman"}).encode()
req = urllib.request.Request("https://api.github.com/markdown", data=body, headers={"Accept": "application/vnd.github+json", "Content-Type": "application/json", "User-Agent": "readme-preview"})
html = urllib.request.urlopen(req, timeout=30).read().decode()
assets = src.parent / "assets"
html = re.sub(r'(src|srcset)="[^"]*?/assets/([\w.-]+\.svg)"', lambda m: f'{m.group(1)}="file://{assets / m.group(2)}"', html)
page = f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>README preview - myselfusman</title>
<link id="css" rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.8.1/github-markdown-light.min.css">
<style>body{{background:#0d1117;margin:0;font-family:sans-serif}} body.light{{background:#fff}} body.light .wrap{{border-color:#d0d7de}}
.wrap{{max-width:896px;margin:16px auto 40px;border:1px solid #30363d;border-radius:6px;padding:24px}}
.wrap .markdown-body{{background:transparent}}
.bar{{max-width:946px;margin:16px auto 0;font-size:14px;color:#8b949e;display:flex;justify-content:space-between;align-items:center}}
button{{cursor:pointer;padding:6px 14px;border-radius:6px;border:1px solid #30363d;background:#21262d;color:#c9d1d9}}</style></head>
<body class="light"><div class="bar"><span>myselfusman / README.md: preview (GitHub renderer)</span>
<button onclick="var l=document.body.classList.toggle('light');document.getElementById('css').href='https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.8.1/github-markdown-'+(l?'light':'dark')+'.min.css'">Toggle light / dark</button></div>
<div class="wrap"><article class="markdown-body">{html}</article></div></body></html>"""
open(out, "w", encoding="utf-8").write(page)
print("ok; local assets:", len(re.findall(r'file://', page)))
