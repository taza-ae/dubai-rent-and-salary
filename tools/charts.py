#!/usr/bin/env python3
"""Draw the README charts (img/) and the plain charts for reuse (figures/) from data/*.csv.

    python tools/charts.py

Standard library only. Charts are drawn from the published city tables, nothing else.
"""
import csv
import os
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["studio", "1br", "2br", "3br"]
LABEL = {"studio": "Studio", "1br": "1 bedroom", "2br": "2 bedrooms", "3br": "3 bedrooms"}
FONT = "'DejaVu Sans', 'Liberation Sans', Arial, Helvetica, sans-serif"

THEMES = {
    "light": dict(bg="#ffffff", ink="#14233a", ink2="#5a6677", grid="#e2e7ee", soft="#cfe2fb", mid="#84b9f3",
                  main="#1757ac", accent="#f47230"),
    "dark": dict(bg="#0d1117", ink="#eef2f7", ink2="#a3afbf", grid="#2a3647", soft="#22395a", mid="#2f5f99",
                 main="#4a9af0", accent="#e0661f"),
    "plain": dict(bg="#ffffff", ink="#202122", ink2="#54595d", grid="#dcdcdc", soft="#d6e6fa", mid="#84b9f3",
                  main="#1757ac", accent="#f47230"),
}


def rows(name):
    with open(os.path.join(ROOT, "data", name), newline="") as f:
        return list(csv.DictReader(f))


def write_if_changed(path, text):
    data = text.encode("utf-8")
    if os.path.exists(path) and open(path, "rb").read() == data:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    print("written", os.path.relpath(path, ROOT))


def t(s):
    return escape(str(s))


def k(v):
    return f"{int(round(v / 1000)):,}k"


def ranges_chart(theme, title=True, source="Data: Taza (taza.ae) from Dubai Land Department rent contracts"):
    c = THEMES[theme]
    city = {r["size"]: r for r in rows("city_rents.csv")}
    pct = {}
    for r in rows("city_rent_percentiles.csv"):
        pct.setdefault(r["size"], {})[int(r["percentile"])] = int(r["aed_year"])
    W, H = 1200, 620
    L, R = 190, 60
    top = 185 if title else 70
    MAX = 400000
    X = lambda v: L + min(v, MAX) / MAX * (W - L - R)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
           f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>']
    if title:
        out.append(f'<text x="40" y="58" font-size="30" font-weight="700" fill="{c["ink"]}">Yearly rent of new flat leases in Dubai</text>')
        out.append(f'<text x="40" y="92" font-size="19" fill="{c["ink2"]}">Registered contracts starting 1 Dec 2025 to 30 Nov 2026: new leases, one home, residential flats</text>')
    for g in range(0, MAX + 1, 50000):
        out.append(f'<line x1="{X(g):.1f}" x2="{X(g):.1f}" y1="{top - 10}" y2="{H - 80}" stroke="{c["grid"]}" stroke-width="1"/>')
        out.append(f'<text x="{X(g):.1f}" y="{H - 56}" font-size="16" text-anchor="middle" fill="{c["ink2"]}">{k(g) if g else "0"}</text>')
    out.append(f'<text x="{W - R}" y="{H - 24}" font-size="16" text-anchor="end" fill="{c["ink2"]}">AED a year</text>')
    step = (H - 80 - top) / 4
    for i, s in enumerate(ORDER):
        y = top + step * i + step / 2
        p = pct[s]
        r = city[s]
        p25, med, p75 = int(r["p25_aed_year"]), int(r["median_aed_year"]), int(r["p75_aed_year"])
        out.append(f'<text x="{L - 24}" y="{y - 2:.1f}" font-size="21" font-weight="700" text-anchor="end" fill="{c["ink"]}">{LABEL[s]}</text>')
        out.append(f'<text x="{L - 24}" y="{y + 22:.1f}" font-size="15" text-anchor="end" fill="{c["ink2"]}">{int(r["contracts"]):,} leases</text>')
        out.append(f'<rect x="{X(p[5]):.1f}" y="{y - 16:.1f}" width="{X(p[95]) - X(p[5]):.1f}" height="32" rx="4" fill="{c["soft"]}"/>')
        out.append(f'<rect x="{X(p25) + 1:.1f}" y="{y - 16:.1f}" width="{X(p75) - X(p25) - 2:.1f}" height="32" rx="4" fill="{c["mid"]}"/>')
        out.append(f'<rect x="{X(med) - 2.5:.1f}" y="{y - 24:.1f}" width="5" height="48" rx="2" fill="{c["main"]}" stroke="{c["bg"]}" stroke-width="2"/>')
        out.append(f'<text x="{X(med):.1f}" y="{y - 32:.1f}" font-size="18" font-weight="700" text-anchor="middle" fill="{c["ink"]}">{med:,}</text>')
    lx = 40
    ly = 140
    if title:
        for col, lab in ((c["soft"], "middle 90%"), (c["mid"], "middle half"), (c["main"], "middle rent")):
            w = 22 if col != c["main"] else 5
            out.append(f'<rect x="{lx}" y="{ly - 13}" width="{w}" height="16" rx="2" fill="{col}"/>')
            out.append(f'<text x="{lx + w + 8}" y="{ly}" font-size="16" fill="{c["ink2"]}">{lab}</text>')
            lx += w + 8 + 9 * len(lab) + 26
    out.append(f'<text x="40" y="{H - 24}" font-size="15" fill="{c["ink2"]}">{t(source)}</text>')
    out.append("</svg>")
    return "\n".join(out)


def by_year_chart():
    c = THEMES["plain"]
    data = rows("by_year.csv")
    periods = []
    for r in data:
        p = (r["period_start"], r["period_end"])
        if p not in periods:
            periods.append(p)
    names = {p: f"Dec {p[0][:4]} – Nov {p[1][:4]}" for p in periods}
    cols = ["#b8d4f5", "#84b9f3", "#1757ac"]
    W, H, L, R, top, bot = 1200, 600, 90, 40, 110, 110
    MAX = 160000
    Y = lambda v: H - bot - v / MAX * (H - bot - top)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
           f'<text x="40" y="50" font-size="28" font-weight="700" fill="{c["ink"]}">Median yearly rent of new flat leases in Dubai</text>',
           f'<text x="40" y="82" font-size="18" fill="{c["ink2"]}">Three 12-month periods; new leases, one home, residential flats; AED a year</text>']
    for g in range(0, MAX + 1, 40000):
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(g):.1f}" y2="{Y(g):.1f}" stroke="{c["grid"]}"/>')
        out.append(f'<text x="{L - 12}" y="{Y(g) + 6:.1f}" font-size="16" text-anchor="end" fill="{c["ink2"]}">{k(g) if g else "0"}</text>')
    gw = (W - L - R) / 4
    bw = 56
    for i, s in enumerate(ORDER):
        cx = L + gw * i + gw / 2
        for j, p in enumerate(periods):
            v = next(int(r["median_aed_year"]) for r in data if r["size"] == s and (r["period_start"], r["period_end"]) == p)
            x = cx + (j - 1) * (bw + 4) - bw / 2
            out.append(f'<path d="M{x:.1f},{Y(0):.1f} V{Y(v) + 4:.1f} q0,-4 4,-4 h{bw - 8} q4,0 4,4 V{Y(0):.1f} Z" fill="{cols[j]}"/>')
            out.append(f'<text x="{x + bw / 2:.1f}" y="{Y(v) - 8:.1f}" font-size="15" text-anchor="middle" fill="{c["ink"]}">{k(v)}</text>')
        out.append(f'<text x="{cx:.1f}" y="{H - bot + 30}" font-size="19" font-weight="700" text-anchor="middle" fill="{c["ink"]}">{LABEL[s]}</text>')
    lx = L
    for j, p in enumerate(periods):
        out.append(f'<rect x="{lx}" y="{H - 52}" width="22" height="16" rx="3" fill="{cols[j]}"/>')
        out.append(f'<text x="{lx + 30}" y="{H - 38}" font-size="16" fill="{c["ink2"]}">{names[p]}</text>')
        lx += 230
    out.append(f'<text x="{W - R}" y="{H - 14}" font-size="14" text-anchor="end" fill="{c["ink2"]}">Data: Taza (taza.ae) from Dubai Land Department rent contracts · CC BY 4.0</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    write_if_changed(os.path.join(ROOT, "img", "rents-light.svg"), ranges_chart("light"))
    write_if_changed(os.path.join(ROOT, "img", "rents-dark.svg"), ranges_chart("dark"))
    write_if_changed(os.path.join(ROOT, "figures", "Dubai_new_flat_lease_rents_by_size_2026.svg"),
                     ranges_chart("plain", source="Data: Taza (taza.ae) from Dubai Land Department rent contracts · CC BY 4.0"))
    write_if_changed(os.path.join(ROOT, "figures", "Dubai_new_flat_lease_median_rent_by_year.svg"), by_year_chart())
