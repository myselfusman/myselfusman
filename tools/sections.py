import re, sys, pathlib, textwrap, json
from html import escape as esc

icons_dir, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
MONO = "'JetBrains Mono','Fira Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
SANS = "'Segoe UI','Inter',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
BG, PANEL, LINE, TEXT, MUTED, DIM = "#0d1117", "#161b22", "#30363d", "#e6edf3", "#c9d1d9", "#a1aab4"
GREEN, BLUE = "#3fb950", "#58a6ff"

def icon(name):
    return re.search(r'<path d="([^"]+)"', (icons_dir / f"{name}.svg").read_text()).group(1)

def t(x, y, s, size=20, fill=TEXT, font=SANS, weight="400", anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'

def frame(w, h, num, path, color, body, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <defs><clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath>
  <pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity="0.025"/></pattern></defs>
  <g clip-path="url(#c)">
    <rect width="{w}" height="{h}" fill="{BG}"/><rect width="{w}" height="{h}" fill="url(#g)"/>
    <rect width="{w}" height="48" fill="{PANEL}"/><rect y="48" width="{w}" height="1" fill="{LINE}"/>
    <rect y="47" width="160" height="2" fill="{color}"/>
    <circle cx="26" cy="24" r="6.5" fill="#ff5f57"/><circle cx="48" cy="24" r="6.5" fill="#febc2e"/><circle cx="70" cy="24" r="6.5" fill="#28c840"/>
    {t(100, 30, f'<tspan fill="{DIM}">~/usman/</tspan>{esc(path)}', 16, MUTED, MONO)}
    {t(w-28, 31, num, 18, color, MONO, "700", "end")}
    {body}
  </g>
  <rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="16" fill="none" stroke="{LINE}" stroke-width="1.5"/>
</svg>
'''

def prompt(x, y, cmd):
    return t(x, y, f'<tspan fill="{GREEN}">➜</tspan>  <tspan fill="{BLUE}">~</tspan>  {esc(cmd)}', 20, TEXT, MONO)

def chip(x, y, s, color, size=15, pad=14, h=30):
    w = len(s) * size * 0.6 + pad * 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.45"/>'
            + t(x + w / 2, y + h / 2 + size * 0.35, esc(s), size, color, MONO, "500", "middle")), w

# ---------------------------------------------------------------- 01 about
def about():
    C = "#22d3ee"
    b = [prompt(40, 100, "cat about.md")]
    para = [
        f'I\'m a <tspan font-weight="700" fill="#ffffff">DevOps Engineer</tspan> working with Linux, AWS, Docker, CI/CD, Jenkins, GitHub Actions and Nginx.',
        f'Since 2021 I\'ve built and maintained the infrastructure behind <tspan font-weight="700" fill="#ffffff">100+ WordPress and WooCommerce</tspan>',
        'websites: hosting, DNS, MySQL, deployments and keeping live sites running.',
        'I moved into DevOps to automate the work I\'d been doing by hand.',
    ]
    for i, line in enumerate(para):
        b.append(t(40, 150 + i * 34, line, 21, "#c9d1d9"))
    facts = [("BASED IN", "Rahim Yar Khan, PK"), ("LOOKING FOR", "Onsite (PK) or remote"),
             ("LANGUAGES", "English C1 · Urdu · Punjabi"), ("LEARNING", "Kubernetes · IaC")]
    for i, (k, v) in enumerate(facts):
        x = 40 + i * 285
        b.append(f'<rect x="{x}" y="290" width="270" height="78" rx="12" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x}" y="302" width="3" height="54" rx="1.5" fill="{C}"/>')
        b.append(t(x + 20, 320, k, 13, C, MONO, "700", extra='letter-spacing="1.5"'))
        b.append(t(x + 20, 350, esc(v), 18, TEXT, SANS, "600"))
    b.append(world_map(40, 400, C))
    return frame(1200, 880, "01", "about.md", C, "\n    ".join(b), "About: DevOps Engineer working with Linux, AWS, Docker, CI/CD, Jenkins, GitHub Actions and Nginx. Since 2021 built and maintained infrastructure behind 100+ WordPress and WooCommerce websites. Based in Pakistan, with clients in the USA, Canada, UK, France, Morocco, Ghana, Cameroon, Azerbaijan, UAE, Saudi Arabia and Australia.")

# ---------------------------------------------------------------- client world map
import json as _json
GEO = pathlib.Path(__file__).resolve().parent / "geo" / "land.geojson"

def _rings():
    rings = []
    for f in _json.loads(GEO.read_text())["features"]:
        g = f["geometry"]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for poly in polys:
            rings.append(poly[0])
    return rings

def _inside(lon, lat, ring):
    hit = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit

def world_map(x0, y0, C):
    W, top, bot = 1120, 75, -50
    PAD = 14
    MW = W - 2 * PAD
    MH = MW * (top - bot) / 360
    H = MH + 2 * PAD + 44
    mx, my = x0 + PAD, y0 + 44 + PAD
    P = lambda lat, lon: (mx + (lon + 180) / 360 * MW, my + (top - lat) / (top - bot) * MH)
    out = [f'<rect x="{x0}" y="{y0}" width="{W}" height="{H:.0f}" rx="14" fill="{PANEL}" stroke="{LINE}"/>',
           t(x0 + 20, y0 + 30, "CLIENTS FROM", 13, C, MONO, "700", extra='letter-spacing="1.5"'),
           t(x0 + W - 20, y0 + 30, "11 COUNTRIES · 5 CONTINENTS · REMOTE", 13, MUTED, MONO, "700", "end", 'letter-spacing="1.5"'),
           f'<rect x="{x0}" y="{y0 + 44}" width="{W}" height="1" fill="{LINE}"/>']
    rings = _rings()
    boxes = [(min(p[0] for p in r), max(p[0] for p in r), min(p[1] for p in r), max(p[1] for p in r), r) for r in rings]
    step = 9
    dots = []
    yy = my
    while yy <= my + MH:
        lat = top - (yy - my) / MH * (top - bot)
        xx = mx
        while xx <= mx + MW:
            lon = (xx - mx) / MW * 360 - 180
            if any(a <= lon <= b and c <= lat <= d and _inside(lon, lat, r) for a, b, c, d, r in boxes):
                dots.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="2.2"/>')
            xx += step
        yy += step
    out.append(f'<g fill="#2b3445">{"".join(dots)}</g>')
    home = P(30, 70)
    clients = [("USA", 39, -98, 12, 20, "start"), ("CANADA", 56, -106, 12, -8, "start"), ("UK", 54, -2, -12, -6, "end"),
               ("FRANCE", 46.5, 2.5, -12, 14, "end"), ("MOROCCO", 32, -6, -12, 6, "end"), ("GHANA", 7.9, -1, -12, 8, "end"),
               ("CAMEROON", 5.7, 12.5, 12, 12, "start"), ("AZERBAIJAN", 40.3, 47.7, 10, -12, "start"),
               ("SAUDI ARABIA", 24, 45, -12, 16, "end"), ("UAE", 24, 54, 10, 18, "start"), ("AUSTRALIA", -25, 134, 12, 5, "start")]
    arcs, pins, labels = [], [], []
    for i, (name, lat, lon, dx, dy, anc) in enumerate(clients):
        x, y = P(lat, lon)
        hx, hy = home
        dist = ((x - hx) ** 2 + (y - hy) ** 2) ** 0.5
        cx, cy = (x + hx) / 2, (y + hy) / 2 - dist * 0.32
        arcs.append(f'<path d="M{hx:.1f} {hy:.1f} Q{cx:.1f} {cy:.1f} {x:.1f} {y:.1f}" fill="none" stroke="{C}" stroke-opacity="0.55" stroke-width="1.6" stroke-dasharray="5 7">'
                    f'<animate attributeName="stroke-dashoffset" from="0" to="-24" dur="1.2s" repeatCount="indefinite"/></path>')
        d = f"{(i % 6) * 0.4:.1f}s"
        pins.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{C}" stroke-width="2">'
                    f'<animate attributeName="r" values="5;16" dur="2.4s" begin="{d}" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="0.8;0" dur="2.4s" begin="{d}" repeatCount="indefinite"/></circle>'
                    f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{C}" stroke="{BG}" stroke-width="2"/>')
        labels.append(t(f"{x + dx:.1f}", f"{y + dy:.1f}", name, 13, "#e6edf3", MONO, "700", anc,
                        f'stroke="{BG}" stroke-width="4" paint-order="stroke" letter-spacing="0.5"'))
    hx, hy = home
    pins.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="9" fill="none" stroke="{GREEN}" stroke-width="2.5">'
                f'<animate attributeName="r" values="9;26" dur="2s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0.9;0" dur="2s" repeatCount="indefinite"/></circle>'
                f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="8" fill="{GREEN}" stroke="{BG}" stroke-width="3"/>')
    labels.append(t(f"{hx + 16:.1f}", f"{hy - 12:.1f}", "PAKISTAN · HOME", 14, GREEN, MONO, "800", "start",
                    f'stroke="{BG}" stroke-width="4" paint-order="stroke" letter-spacing="0.5"'))
    lg = y0 + H - 22
    out.append(f'<circle cx="{x0 + 24}" cy="{lg - 4:.0f}" r="5" fill="{GREEN}"/>' + t(x0 + 36, f"{lg:.0f}", "home base", 12, MUTED, MONO))
    out.append(f'<circle cx="{x0 + 140}" cy="{lg - 4:.0f}" r="5" fill="{C}"/>' + t(x0 + 152, f"{lg:.0f}", "client", 12, MUTED, MONO))
    return "".join(out + arcs + pins + labels)

# ---------------------------------------------------------------- 02 experience
def experience():
    C = "#3fb950"
    jobs = [
        ("OCT 2025 — DEC 2026", "DevOps Engineer (Internship)", "BuiltinSoft · Rahim Yar Khan", "CI/CD pipelines, Docker & Compose, Linux/VPS servers, Nginx reverse proxy, DNS, SSH and AWS.", True),
        ("MAR 2024 — PRESENT", "WordPress Developer", "Freelance · Self-employed", "WordPress & WooCommerce builds, hosting, migrations and maintenance for international clients.", True),
        ("SEP 2021 — APR 2024", "WordPress Developer / Designer", "Elite Commerce · Social Buzz · Xpert Tech", "Client sites end to end: requirements, build, launch, client training and support.", True),
        ("2018 — 2023", "BS Computer Science", "KFUEIT · Khwaja Fareed University of Engineering & IT", "", False),
    ]
    b = [prompt(40, 100, "git log --oneline career")]
    y0, step = 150, 104
    b.append(f'<rect x="69" y="{y0 + 4}" width="2" height="{step * (len(jobs) - 1)}" fill="{LINE}"/>')
    for i, (date, role, org, desc, work) in enumerate(jobs):
        y = y0 + i * step
        if work:
            b.append(f'<circle cx="70" cy="{y}" r="9" fill="{BG}" stroke="{C}" stroke-width="3"/><circle cx="70" cy="{y}" r="3.5" fill="{C}"/>')
        else:
            b.append(f'<circle cx="70" cy="{y}" r="9" fill="{BG}" stroke="{BLUE}" stroke-width="3"/>')
        b.append(t(100, y + 7, esc(role), 24, "#ffffff", SANS, "700"))
        b.append(t(1160, y + 6, date, 15, C if work else BLUE, MONO, "700", "end", 'letter-spacing="1"'))
        b.append(t(100, y + 36, esc(org), 18, C if work else BLUE, SANS, "600"))
        if desc:
            b.append(t(100, y + 64, esc(desc), 17, MUTED))
    return frame(1200, y0 + step * (len(jobs) - 1) + 80, "02", "experience.log", C, "\n    ".join(b),
                 "Experience: DevOps Engineer (Internship) at BuiltinSoft, Oct 2025 to Dec 2026. Freelance WordPress Developer since Mar 2024. WordPress Developer / Designer at Elite Commerce, Social Buzz and Xpert Tech, 2021 to 2024. BS Computer Science, KFUEIT, 2018 to 2023.")

# ---------------------------------------------------------------- 03 stack
def stack():
    C = "#a78bfa"
    rows = [
        ("CLOUD & SERVERS", [("linux", "Linux", "#FCC624"), ("ubuntu", "Ubuntu", "#E95420"), ("amazonaws", "AWS", "#FF9900"), ("cloudflare", "Cloudflare", "#F38020"), ("nginx", "Nginx", "#22B14C")]),
        ("CONTAINERS & CI/CD", [("docker", "Docker", "#2496ED"), ("jenkins", "Jenkins", "#E3634D"), ("githubactions", "Actions", "#2088FF"), ("git", "Git", "#F05032"), ("github", "GitHub", "#ffffff"), ("pm2", "PM2", "#a78bfa")]),
        ("WEB & SCRIPTING", [("wordpress", "WordPress", "#5aa9e6"), ("woocommerce", "WooCommerce", "#b07fd6"), ("elementor", "Elementor", "#e2498a"), ("mysql", "MySQL", "#5b9bd5"), ("python", "Python", "#FFD43B"), ("gnubash", "Bash", "#4EAA25"), ("nextdotjs", "Next.js", "#ffffff")]),
        ("LEARNING NEXT", [("kubernetes", "Kubernetes", "#4f8ff7"), ("terraform", "Terraform", "#9c6ade"), ("ansible", "Ansible", "#ff5a5a"), ("prometheus", "Prometheus", "#E6522C"), ("grafana", "Grafana", "#F46800")]),
    ]
    b = [prompt(40, 100, "ls ~/stack --group")]
    y = 135
    for label, items in rows:
        learning = label == "LEARNING NEXT"
        b.append(t(40, y + 44, esc(label), 14, C if not learning else MUTED, MONO, "700", extra='letter-spacing="1.5"'))
        for i, (ic, name, col) in enumerate(items):
            x = 290 + i * 124
            dash = ' stroke-dasharray="5 4"' if learning else ""
            b.append(f'<rect x="{x}" y="{y}" width="108" height="92" rx="14" fill="{PANEL}" stroke="{LINE}"{dash}/>')
            b.append(f'<g transform="translate({x + 38} {y + 14}) scale(1.333)"><path d="{icon(ic)}" fill="{col}"/></g>')
            b.append(t(x + 54, y + 78, name, 13, "#c9d1d9", MONO, "500", "middle"))
        y += 116
    return frame(1200, y + 14, "03", "stack/", C, "\n    ".join(b),
                 "Stack: Linux, Ubuntu, AWS, Cloudflare, Nginx, Docker, Jenkins, GitHub Actions, Git, GitHub, PM2, WordPress, WooCommerce, Elementor, MySQL, Python, Bash, Next.js. Learning: Kubernetes, Terraform, Ansible, Prometheus, Grafana.")

# ---------------------------------------------------------------- section bar
def bar(num, path, title, sub, color):
    body = (t(40, 110, esc(title), 30, "#ffffff", SANS, "800") + t(40, 142, esc(sub), 17, MUTED))
    return frame(1200, 172, num, path, color, body, f"{title}. {sub}")

# ---------------------------------------------------------------- 04 project cards
# live branch info (written by fetch_branches.py; falls back to main / 1)
_BR_FILE = pathlib.Path(__file__).resolve().parent / "branches.json"
_BR = json.loads(_BR_FILE.read_text()) if _BR_FILE.exists() else {}
def br(repo):
    d, n = _BR.get(repo, ["main", 1])
    return (d, int(n))

BRANCH_ICON = "M9.5 3.25a2.25 2.25 0 1 1 3 2.122V6A2.5 2.5 0 0 1 10 8.5H6a1 1 0 0 0-1 1v1.128a2.251 2.251 0 1 1-1.5 0V5.372a2.25 2.25 0 1 1 1.5 0v1.836A2.493 2.493 0 0 1 6 7h4a1 1 0 0 0 1-1v-.628A2.25 2.25 0 0 1 9.5 3.25Zm-6 0a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Zm8.25-.75a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5ZM4.25 12a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Z"

def branch_badge(right, y, branch, count):
    """GitHub-style: [branch-icon main]  N branch(es), right-aligned at `right`."""
    label = f"{count} branch" + ("" if count == 1 else "es")
    lw = len(label) * 8.4
    pw = 34 + len(branch) * 8.4 + 12
    px = right - lw - 14 - pw
    return (f'<rect x="{px:.0f}" y="{y - 22}" width="{pw:.0f}" height="30" rx="8" fill="{PANEL}" stroke="{LINE}"/>'
            f'<g transform="translate({px + 11:.0f} {y - 15}) scale(1)"><path d="{BRANCH_ICON}" fill="{MUTED}"/></g>'
            + t(f"{px + 34:.0f}", y - 2, esc(branch), 14, "#ffffff", MONO, "700")
            + t(right, y - 2, f'<tspan fill="#ffffff" font-weight="700">{count}</tspan> {label.split(" ", 1)[1]}', 14, MUTED, MONO, "500", "end"))

def card(name, desc, tags, foot, color, label, bullets=None, branch=None):
    W, H = 590, 360
    b = [t(30, 100, esc(name), 26, "#ffffff", SANS, "800")]
    if branch:
        b.append(branch_badge(W - 30, 100, *branch))
    y = 140
    if bullets:
        for line in bullets:
            b.append(f'<circle cx="38" cy="{y - 6}" r="3.5" fill="{color}"/>')
            for j, part in enumerate(textwrap.wrap(line, 50)):
                b.append(t(54, y + j * 26, esc(part), 18, "#c9d1d9"));
            y += 26 * len(textwrap.wrap(line, 50)) + 10
    else:
        for part in textwrap.wrap(desc, 52):
            b.append(t(30, y, esc(part), 18, "#c9d1d9")); y += 27
    x = 30
    for tg in tags:
        s, w = chip(x, 262, tg, color, 13, 10, 26); b.append(s); x += w + 8
    b.append(f'<rect x="0" y="306" width="{W}" height="1" fill="{LINE}"/>')
    b.append(t(30, 338, esc(foot), 15, color, MONO, "600"))
    return frame(W, H, "04", label, color, "\n    ".join(b), f"{name}: {desc or ' '.join(bullets)}")

# ---------------------------------------------------------------- 05 certifications (tickets)
def certs():
    C = "#f0b429"
    b = [prompt(40, 100, "ls ~/certs --verified")]
    # featured
    feat = [("Information Technology Specialist", "Python", "Certiport · Pearson VUE · CertNexus", "JAN 2026", "#3776AB"),
            ("EF SET English Certificate", "C1 Advanced · 70/100", "EF Standard English Test", "VERIFIED", "#ff7a59")]
    for i, (title, sub, issuer, when, col) in enumerate(feat):
        x, y, w, h = 40 + i * 570, 128, 550, 150
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{C}" stroke-opacity="0.55" stroke-width="1.5"/>')
        cx, cy = x + 78, y + 75
        b.append(f'<circle cx="{cx}" cy="{cy}" r="48" fill="none" stroke="{C}" stroke-width="2" stroke-dasharray="3 5"/>')
        b.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{C}" fill-opacity="0.14" stroke="{C}" stroke-width="2"/>')
        b.append(f'<path d="M{cx-15} {cy+1} l10 10 l21 -22" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
        b.append(t(x + 150, y + 50, esc(title), 21, "#ffffff", SANS, "800"))
        b.append(t(x + 150, y + 80, esc(sub), 19, C, SANS, "700"))
        b.append(t(x + 150, y + 112, esc(issuer), 15, MUTED, MONO))
        b.append(t(x + w - 20, y + h - 18, when, 12, C, MONO, "700", "end", 'letter-spacing="1.5"'))
    # tickets
    DIP = ("DEVOPS", "#3fb950", None, "DevOps Internship Program")
    LI = ("in", "#0a66c2", "linkedin", "LinkedIn Learning")
    CO = ("C", "#2a73cc", "coursera", "Coursera")
    tickets = [("Docker Fundamentals", DIP, ""), ("Linux Essentials", DIP, ""), ("Git & GitHub", DIP, ""),
               ("Docker", LI, ""), ("GitHub", LI, ""), ("GitLab", LI, ""),
               ("WordPress for Beginners", CO, "2020"), ("Introduction to Google SEO", CO, "2021"), ("Optimizing a Website for Google Search", CO, "2021")]
    for i, (title, (code, col, ic, issuer), yr) in enumerate(tickets):
        x, y, w, h = 40 + (i % 3) * 380, 302 + (i // 3) * 112, 360, 96
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x}" y="{y}" width="84" height="{h}" rx="12" fill="{col}" fill-opacity="0.16"/>')
        # perforation + notches
        b.append(f'<line x1="{x + 84}" y1="{y + 10}" x2="{x + 84}" y2="{y + h - 10}" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 5"/>')
        b.append(f'<circle cx="{x + 84}" cy="{y}" r="8" fill="{BG}" stroke="{LINE}"/><circle cx="{x + 84}" cy="{y + h}" r="8" fill="{BG}" stroke="{LINE}"/>')
        if ic:
            b.append(f'<g transform="translate({x + 28} {y + 22}) scale(1.167)"><path d="{icon(ic)}" fill="{col if ic != "coursera" else "#5b9bf0"}"/></g>')
        else:
            b.append(t(x + 42, y + 56, "&gt;_", 26, col, MONO, "800", "middle"))
        b.append(t(x + 42, y + h - 12, yr or "CERT", 11, MUTED, MONO, "700", "middle", 'letter-spacing="1"'))
        lines = textwrap.wrap(title, 24)
        ty = y + (42 if len(lines) == 1 else 32)
        for j, part in enumerate(lines):
            b.append(t(x + 104, ty + j * 24, esc(part), 18, "#ffffff", SANS, "700"))
        b.append(t(x + 104, y + h - 20, esc(issuer), 14, col if col != "#0a66c2" else "#4d9be6", MONO, "600"))
    H = 302 + 3 * 112 + 14
    return frame(1200, H, "05", "certifications/", C, "\n    ".join(b),
                 "Certifications: Information Technology Specialist Python (Certiport, Jan 2026); EF SET English C1 Advanced 70/100; Docker Fundamentals, Linux Essentials, Git & GitHub (DevOps Internship Program); Docker, GitHub, GitLab (LinkedIn Learning); WordPress for Beginners, Introduction to Google SEO, Optimizing a Website for Google Search (Coursera).")

# ---------------------------------------------------------------- 07 contact
def contact():
    C = "#f778ba"
    b = [prompt(40, 100, "cat .env")]
    rows = [("STATUS", "open_to_work", "# DevOps roles · onsite (PK) or remote"),
            ("EMAIL", "contact@myselfusman.com", ""),
            ("PHONE", "+92 304 6101141", "# WhatsApp too"),
            ("LINKEDIN", "linkedin.com/in/myself-usman", ""),
            ("PORTFOLIO", "devops.myselfusman.com", ""),
            ("FREELANCE", "docker · ci/cd · vps · wordpress hosting", "")]
    for i, (k, v, cm) in enumerate(rows):
        y = 145 + i * 38
        b.append(t(40, y, f'<tspan fill="{C}" font-weight="700">{k}</tspan><tspan fill="{MUTED}">=</tspan><tspan fill="#a5d6ff">"{esc(v)}"</tspan>  <tspan fill="{DIM}">{esc(cm)}</tspan>', 20, TEXT, MONO))
    return frame(1200, 145 + len(rows) * 38 + 20, "07", ".env", C, "\n    ".join(b),
                 "Contact: open to DevOps roles, onsite in Pakistan or remote. Email contact@myselfusman.com, phone and WhatsApp +92 304 6101141, linkedin.com/in/myself-usman, devops.myselfusman.com")

# ---- skillicons-style tiles (inserted into sections.py before `files = {`)
SKILL_DIR = icons_dir.parent / "skill"

def skill(name, x, y, size):
    """Inline a skillicons.dev icon as a nested <svg> at (x, y)."""
    raw = (SKILL_DIR / f"{name}.svg").read_text()
    inner = re.search(r'<g transform="translate\(0, 0\)">\s*(<svg.*</svg>)\s*</g>', raw, re.S).group(1)
    for i in set(re.findall(r'id="([^"]+)"', inner)):
        inner = inner.replace(f'id="{i}"', f'id="{name}-{i}"').replace(f'url(#{i})', f'url(#{name}-{i})').replace(f'href="#{i}"', f'href="#{name}-{i}"')
    head, rest = inner.split('>', 1)
    head = re.sub(r'\s(width|height|x|y)="[^"]*"', '', head)
    return head.replace('<svg', f'<svg x="{x}" y="{y}" width="{size}" height="{size}"', 1) + '>' + rest

def brand_tile(icon_name, bg, x, y, size, fg="#ffffff", tr="translate(52 52) scale(6.333)"):
    """Same shape as skillicons: 256 viewBox, rx 60, white glyph centred."""
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 256 256">'
            f'<rect width="256" height="256" rx="60" fill="{bg}"/>'
            f'<g transform="{tr}"><path d="{icon(icon_name)}" fill="{fg}"/></g></svg>')

def text_tile(top, bottom, bg, x, y, size):
    return (f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 256 256">'
            f'<rect width="256" height="256" rx="60" fill="{bg}"/>'
            f'<text x="128" y="138" text-anchor="middle" font-family="{SANS}" font-size="104" font-weight="900" fill="#fff">{top}</text>'
            f'<text x="128" y="206" text-anchor="middle" font-family="{MONO}" font-size="44" font-weight="700" fill="#fff" fill-opacity="0.85">{bottom}</text></svg>')

def any_tile(key, x, y, size):
    custom = {
        "woocommerce": lambda: brand_tile("woocommerce", "#7F54B3", x, y, size, tr="translate(24 24) scale(8.667)"),
        "elementor": lambda: brand_tile("elementor", "#92003B", x, y, size),
        "pm2": lambda: brand_tile("pm2", "#2B037A", x, y, size),
        "google": lambda: brand_tile("google", "#4285F4", x, y, size),
        "efset": lambda: text_tile("EN", "C1", "#E8562A", x, y, size),
    }
    return custom[key]() if key in custom else skill(key, x, y, size)

def stack():
    C = "#a78bfa"
    rows = [
        ("CLOUD & SERVERS", [("linux", "Linux"), ("ubuntu", "Ubuntu"), ("aws", "AWS"), ("cloudflare", "Cloudflare"), ("nginx", "Nginx")]),
        ("CONTAINERS & CI/CD", [("docker", "Docker"), ("jenkins", "Jenkins"), ("githubactions", "Actions"), ("git", "Git"), ("github", "GitHub"), ("pm2", "PM2")]),
        ("WEB & SCRIPTING", [("wordpress", "WordPress"), ("woocommerce", "WooCommerce"), ("elementor", "Elementor"), ("mysql", "MySQL"), ("python", "Python"), ("bash", "Bash"), ("nextjs", "Next.js")]),
        ("LEARNING NEXT", [("kubernetes", "Kubernetes"), ("terraform", "Terraform"), ("ansible", "Ansible"), ("prometheus", "Prometheus"), ("grafana", "Grafana")]),
    ]
    b = [prompt(40, 100, "ls ~/stack --group")]
    y = 135
    for label, items in rows:
        learning = label == "LEARNING NEXT"
        b.append(t(40, y + 42, esc(label), 15, "#ffffff", MONO, "800", extra='letter-spacing="1.5"'))
        for i, (key, name) in enumerate(items):
            x = 290 + i * 124
            op = ' opacity="0.55"' if learning else ""
            b.append(f'<g{op}>{any_tile(key, x + 18, y, 72)}</g>')
            b.append(t(x + 54, y + 98, name, 14, "#ffffff", MONO, "600", "middle"))
        y += 124
    return frame(1200, y + 10, "03", "stack/", C, "\n    ".join(b),
                 "Stack: Linux, Ubuntu, AWS, Cloudflare, Nginx, Docker, Jenkins, GitHub Actions, Git, GitHub, PM2, WordPress, WooCommerce, Elementor, MySQL, Python, Bash, Next.js. Learning: Kubernetes, Terraform, Ansible, Prometheus, Grafana.")

def certs():
    C = "#f0b429"
    b = [prompt(40, 100, "ls ~/certs --verified")]
    feat = [("python", "Information Technology Specialist", "Python", "Certiport · Pearson VUE · CertNexus", "JAN 2026"),
            ("efset", "EF SET English Certificate", "C1 Advanced · 70/100", "EF Standard English Test", "C1 ADVANCED")]
    for i, (key, title, sub, issuer, when) in enumerate(feat):
        x, y, w, h = 40 + i * 570, 128, 550, 150
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{PANEL}" stroke="{C}" stroke-opacity="0.55" stroke-width="1.5"/>')
        b.append(any_tile(key, x + 26, y + 27, 96))
        # verified seal on the icon corner
        sx, sy = x + 112, y + 34
        b.append(f'<circle cx="{sx}" cy="{sy}" r="15" fill="{C}" stroke="{PANEL}" stroke-width="4"/>'
                 f'<path d="M{sx-6} {sy} l4 4 l8 -9" fill="none" stroke="#0d1117" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        b.append(t(x + 150, y + 52, esc(title), 21, "#ffffff", SANS, "800"))
        b.append(t(x + 150, y + 82, esc(sub), 19, C, SANS, "700"))
        b.append(t(x + 150, y + 114, esc(issuer), 15, MUTED, MONO))
        b.append(t(x + w - 20, y + h - 18, when, 12, C, MONO, "700", "end", 'letter-spacing="1.5"'))
    DIP = ("DevOps Internship Program", "#3fb950")
    LI = ("LinkedIn Learning", "#4d9be6")
    CO = ("Coursera", "#5b9bf0")
    tickets = [("docker", "Docker Fundamentals", DIP, ""), ("linux", "Linux Essentials", DIP, ""), ("git", "Git & GitHub", DIP, ""),
               ("docker", "Docker", LI, ""), ("github", "GitHub", LI, ""), ("gitlab", "GitLab", LI, ""),
               ("wordpress", "WordPress for Beginners", CO, "2020"), ("google", "Introduction to Google SEO", CO, "2021"),
               ("google", "Optimizing a Website for Google Search", CO, "2021")]
    for i, (key, title, (issuer, col), yr) in enumerate(tickets):
        x, y, w, h = 40 + (i % 3) * 380, 302 + (i // 3) * 112, 360, 96
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x}" y="{y}" width="90" height="{h}" rx="12" fill="#ffffff" fill-opacity="0.03"/>')
        b.append(f'<line x1="{x + 90}" y1="{y + 10}" x2="{x + 90}" y2="{y + h - 10}" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 5"/>')
        b.append(f'<circle cx="{x + 90}" cy="{y}" r="8" fill="{BG}" stroke="{LINE}"/><circle cx="{x + 90}" cy="{y + h}" r="8" fill="{BG}" stroke="{LINE}"/>')
        b.append(any_tile(key, x + 21, y + 14, 48))
        b.append(t(x + 45, y + h - 12, yr or "CERT", 11, MUTED, MONO, "700", "middle", 'letter-spacing="1"'))
        lines = textwrap.wrap(title, 24)
        ty = y + (42 if len(lines) == 1 else 32)
        for j, part in enumerate(lines):
            b.append(t(x + 110, ty + j * 24, esc(part), 18, "#ffffff", SANS, "700"))
        b.append(t(x + 110, y + h - 20, esc(issuer), 14, col, MONO, "600"))
    H = 302 + 3 * 112 + 14
    return frame(1200, H, "05", "certifications/", C, "\n    ".join(b),
                 "Certifications: Information Technology Specialist Python (Certiport, Jan 2026); EF SET English C1 Advanced 70/100; Docker Fundamentals, Linux Essentials, Git & GitHub (DevOps Internship Program); Docker, GitHub, GitLab (LinkedIn Learning); WordPress for Beginners, Introduction to Google SEO, Optimizing a Website for Google Search (Coursera).")


files = {
    "sec-about.svg": about(),
    "sec-experience.svg": experience(),
    "sec-stack.svg": stack(),
    "sec-projects.svg": bar("04", "projects/", "Projects", "Things I've built and run. Click a card to open the repo.", "#ff9f43"),
    "card-ec2.svg": card("github-actions-ec2-deploy", "GitHub Actions pipeline that deploys a Next.js app to AWS EC2 with versioned releases, atomic switching, PM2 reloads and health checks behind Nginx. Fixed real SSH auth errors, 502s and OOM crashes along the way.",
                         ["GitHub Actions", "EC2", "Nginx", "PM2"], "↗ github.com/myselfusman/github-actions-ec2-deploy", "#ff9f43", "projects/ec2-deploy", branch=br("github-actions-ec2-deploy")),
    "card-terminal.svg": card("DevOps-Terminal-Portfolio", "Portfolio website that works like a terminal: visitors type commands to see my projects, skills and experience.",
                              ["TypeScript", "Next.js", "Vercel"], "↗ terminal.myselfusman.com", "#ff9f43", "projects/terminal-portfolio", branch=br("DevOps-Terminal-Portfolio")),
    "card-portfolio.svg": card("hybrid-portfolio", "My main DevOps portfolio website, with projects, skills, certifications and a downloadable resume.",
                               ["TypeScript", "Next.js"], "↗ devops.myselfusman.com", "#ff9f43", "projects/hybrid-portfolio", branch=br("hybrid-portfolio")),
    "card-labs.svg": card("DevOps labs", "", ["Docker", "Compose", "Nginx", "Ubuntu"], "~ hands-on practice environments", "#ff9f43", "projects/labs",
                          bullets=["Docker Compose apps with custom bridge networks and service-to-service DNS",
                                   "Nginx reverse proxy and routing",
                                   "Ubuntu server administration over SSH"]),
    "sec-certs.svg": certs(),
    "sec-activity.svg": bar("06", "activity/", "Activity", "Last 30 days, commit streak and contribution graph. Refreshed every 6 hours by GitHub Actions.", "#58a6ff"),
    "sec-contact.svg": contact(),
}
for name, svg in files.items():
    (out / name).write_text(svg)
print("wrote", len(files))
