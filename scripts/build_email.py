"""Baut aus data.json eine E-Mail-Version des Dashboards (email.html).

Nur Tabellen und Inline-Styles, damit Gmail, Outlook und Apple Mail sie ohne Klick anzeigen.
Aufruf: python scripts/build_email.py [data.json] [email.html]
"""
import json, sys, html, datetime as dt
from pathlib import Path

root = Path(__file__).resolve().parent.parent
src = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "data.json"
out = Path(sys.argv[2]) if len(sys.argv) > 2 else root / "email.html"
D = json.loads(src.read_text(encoding="utf-8"))
E = lambda s: html.escape(str(s or ""))


def U(u):
    """Escaped link, only http(s); anything else becomes '#'."""
    u = str(u or "").strip()
    return E(u) if u.lower().startswith(("http://", "https://")) else "#"
F = "font-family:Arial,Helvetica,sans-serif;"
INK, MUTED, LINE, BRAND = "#1a1a2e", "#5c5c70", "#e3e3ea", "#180048"
SHORT = {"n-tv.de": "n-tv", "NDR.de": "NDR", "DIE ZEIT": "ZEIT", "pv magazine Deutschland": "pv magazine", "bundesregierung.de": "Bundesregierung"}
MONTHS = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]

def de_date(s):
    try:
        d = dt.date.fromisoformat(s); return f"{d.day:02d}.{d.month:02d}."
    except Exception:
        return E(s)

def num(x, d=1):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def mix(a, b, t):
    return "#%02x%02x%02x" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

def sent_color(s):
    red, yel, grn = (229, 72, 77), (242, 201, 76), (46, 158, 91)
    s = max(-1, min(1, s))
    return mix(red, yel, s + 1) if s < 0 else mix(yel, grn, s)

def h2(t, sub=""):
    return (f'<tr><td style="padding:28px 0 6px;{F}"><div style="font-size:19px;font-weight:bold;color:{BRAND}">{t}</div>'
            + (f'<div style="font-size:13px;color:{MUTED};padding-top:3px">{sub}</div>' if sub else "") + "</td></tr>")

parts = []
parts.append(f'<tr><td style="background:{BRAND};padding:22px 24px;{F}color:#fff">'
             f'<div style="font-size:22px;font-weight:bold">Octopus Energy Deutschland: Wochenüberblick</div>'
             f'<div style="font-size:13px;opacity:.85;padding-top:4px">Woche {E(D.get("week"))} · Stand {de_date(D.get("updated"))}{E(str(D.get("updated",""))[:4])}</div></td></tr>')

# 1. Markt
parts.append(h2("Top 5 Themen im deutschen Energiemarkt", "Gerankt nach der Zahl deutscher Medien, die berichtet haben."))
for m in D["market"]:
    alt = " · ".join(f'<a href="{U(a["l"])}" style="color:{BRAND}">{E(SHORT.get(a["s"], a["s"]))}</a>' for a in m.get("alt", [])[:5])
    c = m.get("comms") or {}
    comms = ""
    if c:
        comms = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:8px;background:#f4f1fb;border-left:3px solid {BRAND}"><tr><td style="padding:8px 10px;{F}font-size:12px;color:{INK};line-height:1.45">'
                 f'<b>So kann Octopus das Thema nutzen</b> <span style="color:{MUTED}">(Vorschlag von Claude)</span><br>'
                 f'<b>Haltung:</b> {E(c.get("stance"))}<br><b>Angebote:</b> {E(c.get("services"))}<br><b>Mögliche Botschaft:</b> {E(c.get("message"))}</td></tr></table>')
    parts.append(f'<tr><td style="padding:10px 0;border-bottom:1px solid {LINE};{F}">'
                 f'<div style="font-size:15px;font-weight:bold;color:{INK}">{m["rank"]}. <a href="{U(m["url"])}" style="color:{INK};text-decoration:none">{E(m["title"])}</a></div>'
                 f'<div style="font-size:12px;color:{MUTED};padding:2px 0 4px">{E(m["source"])} · {de_date(m["date"])} · {m.get("coverage","")} Medien berichten</div>'
                 f'<div style="font-size:13px;color:{INK};line-height:1.45">{E(m.get("why"))}</div>'
                 + (f'<div style="font-size:12px;color:{MUTED};padding-top:5px">Weitere Quellen: {alt}</div>' if alt else "")
                 + comms + "</td></tr>")

# 2. Octopus in den Medien
rows = "".join(
    f'<tr><td style="padding:8px 6px;border-bottom:1px solid {LINE};{F}font-size:13px;color:{INK};vertical-align:top;line-height:1.4">'
    f'<a href="{U(o["url"])}" style="color:{INK};font-weight:bold;text-decoration:none">{E(o["title"])}</a><br>'
    f'<span style="font-size:11px;color:{MUTED}">{E(o["source"])} · {de_date(o["date"])} · {E(o.get("type"))}</span><br>{E(o.get("summary"))}</td>'
    f'<td style="padding:8px 6px;border-bottom:1px solid {LINE};{F}font-size:12px;color:#1e7a46;vertical-align:top;width:22%">{E(o.get("pro"))}</td>'
    f'<td style="padding:8px 6px;border-bottom:1px solid {LINE};{F}font-size:12px;color:#b3261e;vertical-align:top;width:22%">{E(o.get("con"))}</td></tr>'
    for o in D["octopus"])
parts.append(h2("Octopus Energy in den Medien", f"Zeitraum {E(D.get('octopusWindow'))}, {len(D['octopus'])} Artikel."))
parts.append(f'<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0">'
             f'<tr><th align="left" style="{F}font-size:12px;color:{MUTED};padding:4px 6px;border-bottom:2px solid {LINE}">Artikel</th>'
             f'<th align="left" style="{F}font-size:12px;color:#1e7a46;padding:4px 6px;border-bottom:2px solid {LINE}">+</th>'
             f'<th align="left" style="{F}font-size:12px;color:#b3261e;padding:4px 6px;border-bottom:2px solid {LINE}">−</th></tr>{rows}</table></td></tr>')

# 3. Kundenfeedback
R = D["reviews"]; H = R.get("history", [])
def score_at(name, before=None):
    pts = [h for h in H if h.get(name) is not None and (before is None or h["date"] <= before)]
    return pts[-1][name] if pts else None
tiles = []
for s in R["sources"]:
    if s.get("score") is None: continue
    first = next((h[s["name"]] for h in H if h.get(s["name"]) is not None), None)
    delta = "" if first is None else (f'{"+" if s["score"]-first>=0 else "−"}{num(abs(s["score"]-first),2)} ggü. erstem Wert' )
    tiles.append(f'<td width="25%" style="padding:4px;vertical-align:top"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid {LINE};border-radius:6px">'
                 f'<tr><td style="padding:10px;{F}"><div style="font-size:12px;color:{MUTED}">{E(s["name"])}</div>'
                 f'<div style="font-size:24px;font-weight:bold;color:{INK}">{num(s["score"])}</div>'
                 f'<div style="font-size:11px;color:{MUTED}">{num(s["count"],0)} Bewertungen<br>{delta or "kein Verlauf"}</div></td></tr></table></td>')
parts.append(h2("Kundenfeedback", "Durchschnittliche Sternebewertung (1–5)."))
parts.append(f'<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{"".join(tiles)}</tr></table></td></tr>')
# monthly table
names = [s["name"] for s in R["sources"] if any(h.get(s["name"]) is not None for h in H)]
months = sorted({h["date"][:7] for h in H})
if names and months:
    head = "".join(f'<th style="{F}font-size:11px;color:{MUTED};padding:4px;border-bottom:2px solid {LINE}">{MONTHS[int(m[5:])-1]}</th>' for m in months)
    body = ""
    for n in names:
        cells = ""
        for m in months:
            v = score_at(n, m + "-31")
            cells += f'<td align="center" style="{F}font-size:12px;color:{INK};padding:4px;border-bottom:1px solid {LINE}">{num(v) if v is not None else "–"}</td>'
        body += f'<tr><td style="{F}font-size:12px;color:{INK};padding:4px;border-bottom:1px solid {LINE}">{E(n)}</td>{cells}</tr>'
    parts.append(f'<tr><td style="padding-top:10px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><th align="left" style="{F}font-size:11px;color:{MUTED};padding:4px;border-bottom:2px solid {LINE}">Verlauf (Monatsende)</th>{head}</tr>{body}</table>'
                 f'<div style="{F}font-size:11px;color:{MUTED};padding-top:6px">{E(R.get("historyNote"))}</div></td></tr>')

# 4. Social Media
S = D["social"]
def topic_table(title, block):
    tps = sorted(block["topics"], key=lambda t: -t["engagement"])
    mx = max(t["engagement"] for t in tps) or 1
    rows = ""
    for t in tps:
        w = max(2, round(100 * t["engagement"] / mx))
        c = sent_color(t["sentiment"])
        rows += (f'<tr><td style="{F}font-size:12px;color:{INK};padding:5px 6px;border-bottom:1px solid {LINE};width:38%">{E(t["topic"])}<br><span style="font-size:11px;color:{MUTED}">{t["posts"]} Beiträge</span></td>'
                 f'<td style="padding:5px 6px;border-bottom:1px solid {LINE}"><table role="presentation" width="{w}%" cellpadding="0" cellspacing="0"><tr><td style="background:{c};height:16px;border-radius:3px;font-size:1px;line-height:1px">&nbsp;</td></tr></table>'
                 f'<span style="{F}font-size:11px;color:{MUTED}">{num(t["engagement"],0)} Interaktionen</span></td>'
                 f'<td align="right" style="{F}font-size:12px;font-weight:bold;color:{INK};padding:5px 6px;border-bottom:1px solid {LINE};width:12%">{"+" if t["sentiment"]>0 else ""}{num(t["sentiment"],2)}</td></tr>')
    return (f'<tr><td style="padding-top:12px;{F}font-size:14px;font-weight:bold;color:{INK}">{title}</td></tr>'
            f'<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0">{rows}</table></td></tr>')
parts.append(h2("Social Media: Themen und Stimmung",
                "Balkenlänge = Interaktionen (Reaktionen, Kommentare, Reposts). Farbe und Zahl = Stimmung gegenüber Octopus von −1 (rot) über 0 (gelb) bis +1 (grün)."))
parts.append(topic_table(f'LinkedIn · {S["li"]["posts"]} Beiträge', S["li"]))
parts.append(topic_table(f'Facebook · {S["fb"]["posts"]} Beiträge', S["fb"]))

# 5. Weitere Unternehmen (Unternehmensauswahl im Dashboard)
BRANDS = {"1komma5": "#141414", "enpal": "#0a1f44", "tibber": "#0b1f3a", "mobilityhouse": "#000022"}
ACCENTS = {"1komma5": "#2ed3b0", "enpal": "#ffd400", "tibber": "#23b0e6", "mobilityhouse": "#9a9aff"}
for cid, C in (D.get("companies") or {}).items():
    bg, acc = BRANDS.get(cid, BRAND), ACCENTS.get(cid, "#f050f8")
    rv = " · ".join(f'{E(r["name"])} {num(r["score"])} ({num(r["count"],0)} Bewertungen)' for r in C["reviews"]["sources"] if r.get("score") is not None)
    parts.append(f'<tr><td style="padding:30px 0 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="background:{bg};border-left:6px solid {acc};padding:14px 16px;{F}color:#fff">'
                 f'<div style="font-size:18px;font-weight:bold">{E(C["name"])}</div><div style="font-size:13px;padding-top:4px;line-height:1.45">{E(C.get("headline"))}</div>'
                 f'<div style="font-size:12px;opacity:.85;padding-top:4px">{rv}</div></td></tr></table></td></tr>')
    parts.append(f'<tr><td style="padding:8px 0;{F}font-size:13px;color:{INK};line-height:1.45">{E(C.get("lede"))}</td></tr>')
    rows = "".join(
        f'<tr><td style="padding:6px;border-bottom:1px solid {LINE};{F}font-size:12px;color:{INK};vertical-align:top;line-height:1.4">'
        f'<a href="{U(o["url"])}" style="color:{INK};font-weight:bold;text-decoration:none">{E(o["title"])}</a><br><span style="font-size:11px;color:{MUTED}">{E(o["source"])} · {de_date(o["date"])}</span></td>'
        f'<td style="padding:6px;border-bottom:1px solid {LINE};{F}font-size:11px;color:#1e7a46;vertical-align:top;width:25%">{E(o.get("pro"))}</td>'
        f'<td style="padding:6px;border-bottom:1px solid {LINE};{F}font-size:11px;color:#b3261e;vertical-align:top;width:25%">{E(o.get("con"))}</td></tr>'
        for o in C.get("news", []))
    parts.append(f'<tr><td><div style="{F}font-size:13px;font-weight:bold;color:{INK};padding:4px 0">In den Medien ({E(C.get("window"))})</div>'
                 f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{rows}</table></td></tr>')
    msgs = "".join(f'<li style="padding:2px 0">{E(m["title"][:70])}{"…" if len(m["title"])>70 else ""}: {E((m.get("commsBy") or {}).get(cid, {}).get("message"))}</li>'
                   for m in D["market"] if (m.get("commsBy") or {}).get(cid))
    if msgs:
        parts.append(f'<tr><td style="padding-top:8px;{F}font-size:12px;color:{INK};line-height:1.45"><b>Mögliche Botschaften zu den Top-5-Themen</b> <span style="color:{MUTED}">(Vorschlag von Claude)</span><ul style="margin:4px 0 0 18px;padding:0">{msgs}</ul></td></tr>')

parts.append(f'<tr><td style="padding:26px 0 8px;{F}font-size:11px;color:{MUTED};line-height:1.5">'
             "<b>Hinweis:</b> Nur zur Veranschaulichung. Die Daten stammen aus öffentlich zugänglichen Quellen; der Autor übernimmt keine Gewähr für Richtigkeit, Vollständigkeit oder Aktualität. "
             "Zusammenfassungen, Stimmungen und Kommunikationsvorschläge hat Claude erstellt; bitte stichprobenartig prüfen. "
             "Die Kommunikationsvorschläge sind keine offiziellen Positionen der Unternehmen. "
             "Rohdaten als Excel im Repo energy-news-tracker unter exports/.</td></tr>")

doc = ('<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
       '<title>Octopus Energy Deutschland: Wochenüberblick</title></head>'
       f'<body style="margin:0;padding:0;background:#f6f6f9"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f6f6f9"><tr><td align="center" style="padding:16px 8px">'
       f'<table role="presentation" width="680" cellpadding="0" cellspacing="0" style="max-width:680px;width:100%;background:#ffffff"><tr><td style="padding:0 20px 20px">'
       f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{"".join(parts)}</table>'
       '</td></tr></table></td></tr></table></body></html>')
out.write_text(doc, encoding="utf-8")
print(f"{out} ({len(doc.encode()):,} bytes)")
