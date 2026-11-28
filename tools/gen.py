import re, sys, pathlib
icons_dir, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])

MONO = "'JetBrains Mono','Fira Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
SANS = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"

THEMES = {
  "light": dict(bg="#ffffff", chrome="#f6f8fa", line="#d0d7de", grid="#000000", gridop="0.035",
                text="#1f2328", muted="#59636e", prompt="#1a7f37", path="#0969da", name="#1f2328",
                chipbg="#ddf4ff", chipst="#b6e3ff", chiptx="#0550ae", ok="#1a7f37", oktx="#1a7f37",
                glow1="#54aeff", glow2="#c297ff", glowop="0.13", card="#f6f8fa", num="#1f2328", accent="#0969da",
                cursor="#1f2328", label="#59636e"),
  "dark":  dict(bg="#0b111c", chrome="#0d1117", line="#30363d", grid="#ffffff", gridop="0.04",
                text="#e6edf3", muted="#8b949e", prompt="#3fb950", path="#58a6ff", name="#ffffff",
                chipbg="#0f2236", chipst="#1f3b57", chiptx="#9fdcf0", ok="#3fb950", oktx="#7ee787",
                glow1="#22d3ee", glow2="#8b5cf6", glowop="0.17", card="#0d1117", num="#f0f6fc", accent="#22d3ee",
                cursor="#e6edf3", label="#c9d1d9"),
}

def prompt(t, x, y, cmd):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="20"><tspan fill="{t["prompt"]}">usman@devops</tspan>'
            f'<tspan fill="{t["muted"]}">:</tspan><tspan fill="{t["path"]}">~</tspan><tspan fill="{t["text"]}">$ {cmd}</tspan></text>')

def header(t):
    chips = ["docker", "nginx", "jenkins", "github-actions", "linux", "aws", "cloudflare", "wordpress"]
    x, parts = 60, []
    for c in chips:
        w = len(c) * 9 + 28
        parts.append(f'<rect x="{x}" y="292" width="{w}" height="30" rx="6" fill="{t["chipbg"]}" stroke="{t["chipst"]}"/>'
                     f'<text x="{x + w/2}" y="313" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{t["chiptx"]}">{c}</text>')
        x += w + 10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="440" viewBox="0 0 1200 440" role="img" aria-label="Usman Siddique. DevOps Engineer: Linux, AWS, Docker, CI/CD, Jenkins, GitHub Actions and Nginx. Open to onsite and remote roles.">
  <defs>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{t["grid"]}" stroke-opacity="{t["gridop"]}"/></pattern>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter>
    <clipPath id="clip"><rect width="1200" height="440" rx="18"/></clipPath>
    <style>
      .cursor {{ animation: blink 1s steps(1) infinite; }} @keyframes blink {{ 50% {{ opacity: 0 }} }}
      .pulse {{ animation: pulse 2s ease-in-out infinite; }} @keyframes pulse {{ 0%,100% {{ opacity: .95 }} 50% {{ opacity: .3 }} }}
    </style>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="1200" height="440" fill="{t["bg"]}"/>
    <rect width="1200" height="440" fill="url(#grid)"/>
    <circle cx="1060" cy="90" r="160" fill="{t["glow1"]}" opacity="{t["glowop"]}" filter="url(#blur)"/>
    <circle cx="900" cy="420" r="170" fill="{t["glow2"]}" opacity="{t["glowop"]}" filter="url(#blur)"/>
    <rect width="1200" height="44" fill="{t["chrome"]}"/>
    <rect y="44" width="1200" height="1" fill="{t["line"]}"/>
    <circle cx="28" cy="22" r="7" fill="#ff5f57"/><circle cx="52" cy="22" r="7" fill="#febc2e"/><circle cx="76" cy="22" r="7" fill="#28c840"/>
    <text x="600" y="27" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t["muted"]}">usman@devops: ~ — bash</text>
    {prompt(t, 60, 98, "whoami")}
    <text x="56" y="172" font-family="{SANS}" font-size="68" font-weight="800" fill="{t["name"]}" letter-spacing="-1">Usman Siddique</text>
    <text x="60" y="214" font-family="{SANS}" font-size="23" fill="{t["text"]}"><tspan font-weight="700">DevOps Engineer</tspan><tspan fill="{t["muted"]}">  |  </tspan>Linux, AWS, Docker, CI/CD, Jenkins, GitHub Actions &amp; Nginx</text>
    {prompt(t, 60, 276, 'docker ps --format "{{.Names}}"')}
    {"".join(parts)}
    <circle cx="74" cy="356" r="7" fill="{t["ok"]}" class="pulse"/>
    <text x="92" y="362" font-family="{MONO}" font-size="19" fill="{t["oktx"]}">open to onsite &amp; remote roles</text>
    <text x="446" y="362" font-family="{MONO}" font-size="19" fill="{t["muted"]}">│  Rahim Yar Khan, Pakistan  │  5+ yrs in production</text>
    {prompt(t, 60, 408, "")}
    <rect x="254" y="390" width="11" height="22" fill="{t["cursor"]}" class="cursor"/>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="439" rx="18" fill="none" stroke="{t["line"]}"/>
</svg>
'''

def stats(t):
    items = [("5+", "YEARS IN PRODUCTION"), ("100+", "WEBSITES SHIPPED"), ("11", "COUNTRIES SERVED"), ("11", "CERTIFICATIONS")]
    cards = []
    for i, (n, l) in enumerate(items):
        x = 1 + i * 305; cx = x + 141
        cards.append(f'''<rect x="{x}" y="1" width="282" height="166" rx="14" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>
  <clipPath id="c{i}"><rect x="{x}" y="1" width="282" height="166" rx="14"/></clipPath>
  <rect x="{x}" y="1" width="282" height="4" fill="{t["accent"]}" clip-path="url(#c{i})"/>
  <text x="{cx}" y="92" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="58" fill="{t["num"]}">{n}</text>
  <text x="{cx}" y="132" text-anchor="middle" font-family="{MONO}" font-size="17" letter-spacing="1" fill="{t["label"]}">{l}</text>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="170" viewBox="0 0 1200 170" role="img" aria-label="5+ years in production, 100+ websites shipped, 11 countries served, 11 certifications">
  {"".join(cards)}
</svg>
'''

def footer(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="90" viewBox="0 0 1200 90" role="img" aria-label="Thanks for visiting.">
  <style>.cursor {{ animation: blink 1s steps(1) infinite; }} @keyframes blink {{ 50% {{ opacity: 0 }} }}</style>
  <rect x="0.5" y="0.5" width="1199" height="89" rx="14" fill="{t["bg"]}" stroke="{t["line"]}"/>
  {prompt(t, 40, 53, 'echo "Thanks for visiting."')}
  <rect x="562" y="36" width="11" height="22" fill="{t["cursor"]}" class="cursor"/>
</svg>
'''

def si(name):
    return re.search(r'<path d="([^"]+)"', (icons_dir / f"{name}.svg").read_text()).group(1)
GLOBE = '<g fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2c3 3.2 4.5 6.5 4.5 10s-1.5 6.8-4.5 10M12 2C9 5.2 7.5 8.5 7.5 12s1.5 6.8 4.5 10"/></g>'
DOC = '<g fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M12 18v-6M9 15l3 3 3-3"/></g>'

def button(label, icon, color, w):
    g = icon if icon.startswith("<g") else f'<path d="{icon}" fill="#fff"/>'
    W, H = w + 12, 60
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
  <defs><filter id="s" x="-20%" y="-30%" width="140%" height="180%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="{color}" flood-opacity="0.35"/></filter></defs>
  <rect x="6" y="4" width="{w}" height="46" rx="23" fill="{color}" filter="url(#s)"/>
  <rect x="7" y="5" width="{w-2}" height="22" rx="11" fill="#ffffff" opacity="0.10"/>
  <rect x="6.5" y="4.5" width="{w-1}" height="45" rx="22.5" fill="none" stroke="#ffffff" stroke-opacity="0.18"/>
  <g transform="translate(26 17) scale(0.833)">{g}</g>
  <text x="56" y="33" font-family="{SANS}" font-size="16" font-weight="700" fill="#ffffff" letter-spacing="0.3">{label}</text>
</svg>
'''

for name, t in THEMES.items():
    suf = "" if name == "light" else "-dark"
    (out / f"header{suf}.svg").write_text(header(t))
    (out / f"stats{suf}.svg").write_text(stats(t))
    (out / f"footer{suf}.svg").write_text(footer(t))
for key, label, icon, color, w in [
    ("portfolio", "Portfolio", GLOBE, "#1f2328", 146),
    ("resume", "Resume", DOC, "#8250df", 130),
    ("linkedin", "LinkedIn", si("linkedin"), "#0a66c2", 140),
    ("email", "Email", si("gmail").replace('fill="#fff"', ''), "#d93025", 116),
    ("whatsapp", "WhatsApp", si("whatsapp"), "#1fa855", 150),
]:
    (out / f"btn-{key}.svg").write_text(button(label, icon, color, w))
print("generated")
