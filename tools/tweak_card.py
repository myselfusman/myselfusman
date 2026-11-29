"""Post-process the kgnio stats card (midnight theme) in place.

- brightens the small grey text and makes it slightly larger
- replaces the "max N" label on the 30-day graph with
  "total TOTAL · peak N", where TOTAL is summed from the graph points

Usage: python3 -I tweak_card.py card.svg
"""
import re
import sys
from pathlib import Path

path = Path(sys.argv[1])
svg = path.read_text(encoding="utf-8")

# readability
for old, new in [('fill="#6B7280"', 'fill="#D1D5DB"'), ('fill="#9CA3AF"', 'fill="#F3F4F6"'),
                 ('font-size="11"', 'font-size="13"'), ('font-size="12"', 'font-size="14"')]:
    svg = svg.replace(old, new)

# 30-day total from the line graph: y=TOP is the peak value, y=BASE is zero
TOP, BASE = 14.0, 82.0
m_max = re.search(r">\s*max\s+(\d+)\s*<", svg)
m_path = re.search(r'<path d="(M\s*14\.00[^"]+)"', svg)
if m_max and m_path:
    peak = int(m_max.group(1))
    ys = [float(y) for y in re.findall(r"[ML]\s*[\d.]+\s+([\d.]+)", m_path.group(1))]
    if 20 <= len(ys) <= 40 and peak > 0:
        total = sum(round(peak * (BASE - y) / (BASE - TOP)) for y in ys)
        label = f"total {total} · peak {peak}"
        svg = svg[:m_max.start()] + m_max.group(0).replace(f"max {peak}", label) + svg[m_max.end():]
        print(f"30-day total: {total} (peak {peak}, {len(ys)} days)")
    else:
        print("graph not recognised; label left unchanged")
else:
    print("graph not found; label left unchanged")

path.write_text(svg, encoding="utf-8")
