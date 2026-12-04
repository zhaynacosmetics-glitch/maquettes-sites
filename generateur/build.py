#!/usr/bin/env python3
"""Générateur de maquettes : un fichier de prospects (CSV ou JSON) -> un site statique.

    python3 generateur/build.py generateur/prospects/vague1.json

Chaque prospect reçoit une page à une adresse non devinable (/nom-xxxxxxxxxx/),
une variante de mise en page (1 à 3) et toutes les pages sont en noindex.
Le chemin et la variante sont réécrits dans le fichier de prospects pour rester
identiques d'une génération à l'autre.
"""
import csv
import hashlib
import html
import json
import math
import re
import secrets
import shutil
import sys
import unicodedata
import zipfile
from pathlib import Path

from icones import I, ico

ICI = Path(__file__).resolve().parent
CSS = (ICI / "style.css").read_text(encoding="utf-8")
ART_PLOMBIER = (ICI / "art" / "plombier-hero.svg").read_text(encoding="utf-8")
COMMUNES = json.loads((ICI / "data" / "communes.json").read_text(encoding="utf-8"))
CODES_POSTAUX = json.loads((ICI / "data" / "codes-postaux.json").read_text(encoding="utf-8"))
SECTEURS = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ICI / "secteurs").glob("*.json"))}

# ---------------------------------------------------------------- identité visuelle
# Chaque secteur a sa propre palette (3 déclinaisons) et sa propre police.
# Une palette = 5 couleurs : fond sombre, couleur principale, accent sur fond sombre,
# bouton d'appel, fond clair. Les nuances secondaires du modèle GSH en sont déduites.
def _rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(c):
    return "".join(f"{max(0, min(255, round(v))):02x}" for v in c)


def _mix(a, b, t):
    a, b = _rgb(a), _rgb(b)
    return _hex([a[i] + (b[i] - a[i]) * t for i in range(3)])


def deriver(navy, blue, cyan, orange, bg):
    W, K = "ffffff", "000000"
    return {
        "0a1a33": navy, "10264a": _mix(navy, W, .06), "173463": _mix(navy, W, .14),
        "1557ff": blue, "22c3ee": cyan, "8be3f8": _mix(cyan, W, .5),
        "ff6a1a": orange, "ff8a47": _mix(orange, W, .2), "f3f7fc": bg,
        "dbe4ef": _mix(bg, navy, .12), "4b5d78": _mix(navy, W, .32), "c7d4e8": _mix(navy, W, .8),
        "e9f1ff": _mix(blue, W, .9), "c9500f": _mix(orange, K, .22), "fff2ea": _mix(orange, W, .9),
        "0b3fc0": _mix(blue, K, .25), "123063": _mix(navy, blue, .18), "0b1f3e": navy,
        "2a68ff": _mix(blue, W, .1), "0a3fc4": _mix(blue, K, .25), "06112a": _mix(navy, K, .35),
        "dbe6ff": _mix(blue, W, .82), "9fb0c9": _mix(navy, W, .6), "9aabc2": _mix(navy, W, .58),
        "f8fbff": _mix(bg, W, .6), "ff7a2e": _mix(orange, W, .08), "eef4fb": _mix(bg, blue, .04),
    }


RGB = {"34,195,238": "22c3ee", "21,87,255": "1557ff", "10,26,51": "0a1a33", "255,106,26": "ff6a1a"}
MONO = "family=IBM+Plex+Mono:wght@500;600&family=Manrope:wght@400;500;600;700;800"

VARIANTES = [
    {"inverse": False, "ordre": ["services", "feature", "steps", "reviews", "zone", "why", "faq", "contact"]},
    {"inverse": True, "ordre": ["reviews", "services", "why", "feature", "steps", "zone", "faq", "contact"]},
    {"inverse": False, "ordre": ["services", "steps", "feature", "reviews", "why", "zone", "faq", "contact"]},
]
CLAIRES = {"services", "steps", "reviews", "zone", "why", "faq"}


def appliquer_palette(page, pal):
    def hexrep(m):
        v = m.group(1).lower()
        return "#" + pal.get(v, v)

    def rgbrep(m):
        new = pal.get(RGB[m.group(1)], RGB[m.group(1)])
        return "rgba(" + ",".join(str(int(new[i:i + 2], 16)) for i in (0, 2, 4))

    page = re.sub(r"#([0-9a-fA-F]{6})\b", hexrep, page)
    page = re.sub(r"rgba\((" + "|".join(re.escape(k) for k in RGB) + r")", rgbrep, page)
    return page.replace("%230a1a33", "%23" + pal["0a1a33"]).replace("%2322c3ee", "%23" + pal["22c3ee"])


# ---------------------------------------------------------------- outils
def cle(t):
    t = unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"\bsainte\b", "ste", re.sub(r"\bsaint\b", "st", t))
    return re.sub(r"[^a-z0-9]", "", t)


def slug(t):
    t = unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", t)).strip("-")[:40]


def e(t):
    return html.escape(str(t), quote=True)


def tel_intl(t):
    d = re.sub(r"\D", "", t)
    return "+33" + d[1:] if d.startswith("0") else "+" + d


def tel_aff(t):
    d = re.sub(r"\D", "", t)
    if d.startswith("33"):
        d = "0" + d[2:]
    return " ".join(d[i:i + 2] for i in range(0, len(d), 2))


def note_fr(n):
    return (f"{n:.1f}".rstrip("0").rstrip(".")).replace(".", ",")


def dist_km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def trouver_commune(ville, cp):
    k = cle(ville)
    dep = (cp or "")[:2]
    cands = [c for c in COMMUNES if cle(c[0]) == k and (not dep or c[1] == dep)] or [c for c in COMMUNES if cle(c[0]) == k]
    if cands:
        return max(cands, key=lambda c: c[5])
    # village absent : on prend la plus grande commune du même code postal
    for nom in CODES_POSTAUX.get(cp or "", []):
        r = [c for c in COMMUNES if c[0] == nom]
        if r:
            return max(r, key=lambda c: c[5])
    if dep:
        r = [c for c in COMMUNES if c[1] == dep]
        if r:
            return max(r, key=lambda c: c[5])
    return None


def lire_ville(p):
    """Accepte « Chassieu 69680 », « Lyon 69 » ou des champs séparés."""
    ville, cp = p.get("ville", "").strip(), str(p.get("code_postal", "") or "").strip()
    m = re.match(r"^(.*?)\s+(\d{2,5})$", ville)
    if m:
        ville, cp = m.group(1).strip(), cp or m.group(2)
    return ville, cp


# ---------------------------------------------------------------- morceaux de page
PHONE_SVG = '<svg class="ring" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
CHECK_SVG = '<svg viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="11" fill="#22c3ee" opacity=".2"/><path d="M7 12.5l3 3 7-7" stroke="#22c3ee" stroke-width="2.4" stroke-linecap="round"/></svg>'
GOOGLE_SVG = '<svg width="20" height="20" viewBox="0 0 48 48"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3 0 5.8 1.1 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3 0 5.8 1.1 7.9 3l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>'
STAR = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l3 6.5 7 .9-5.2 4.8 1.4 7L12 17.8 5.8 21.2l1.4-7L2 9.4l7-.9z"/></svg>'


def art_generique(sec):
    big = I[sec["icone"]]
    orb = sec.get("orbite", [])[:4]
    pos = [(420, 95), (468, 280), (62, 330), (205, 468)]
    bulles = "".join(
        f'<g transform="translate({x} {y})"><g class="float" style="animation-delay:-{i * 1.3:.1f}s"><circle r="40" fill="#fff"/><circle r="40" fill="none" stroke="#22c3ee" stroke-opacity=".5" stroke-width="2"/><g transform="translate(-26.4 -26.4) scale(2.2)">{I[k]}</g></g></g>'
        for i, (k, (x, y)) in enumerate(zip(orb, pos)))
    return f'''<svg viewBox="0 0 520 520">
<defs><radialGradient id="halo"><stop offset="0" stop-color="#22c3ee" stop-opacity=".35"/><stop offset="1" stop-color="#22c3ee" stop-opacity="0"/></radialGradient></defs>
<circle cx="260" cy="270" r="230" fill="url(#halo)"/>
<g class="wheel" style="animation-duration:70s"><circle cx="260" cy="260" r="200" fill="none" stroke="#22c3ee" stroke-opacity=".45" stroke-width="2" stroke-dasharray="3 12"/></g>
<circle cx="260" cy="260" r="150" fill="none" stroke="#8be3f8" stroke-opacity=".18" stroke-width="1.5"/>
<rect x="156" y="166" width="220" height="220" rx="50" fill="#000" opacity=".25"/>
<rect x="150" y="150" width="220" height="220" rx="50" fill="#fff"/>
<g transform="translate(176 176) scale(7)">{big}</g>
{bulles}
</svg>'''


def art_scan(sec):
    big = I[sec["icone"]]
    label = e(sec["atout"].get("ping", "ICI"))
    w = max(92, 9 * len(label) + 22)
    return f'''<svg viewBox="0 0 520 520">
<defs><linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#22c3ee" stop-opacity="0"/><stop offset="1" stop-color="#22c3ee" stop-opacity=".55"/></linearGradient></defs>
<g fill="none" stroke="#22c3ee" stroke-opacity=".25"><circle cx="260" cy="260" r="80"/><circle cx="260" cy="260" r="150"/><circle cx="260" cy="260" r="220"/><path d="M260 40V480M40 260H480"/></g>
<g transform="translate(176 176) scale(7)" opacity=".55">{big}</g>
<path class="sweep" d="M260 260L480 260A220 220 0 0 0 415 104Z" fill="url(#sw)"/>
<g transform="translate(330 150)"><circle class="ping" r="16" fill="#ff6a1a" opacity=".9"/><circle r="6" fill="#fff"/></g>
<g transform="translate(330 150)"><g class="ping" style="animation-delay:.15s"><rect x="18" y="-34" width="{w}" height="30" rx="8" fill="#ff6a1a"/><text x="{18 + w / 2}" y="-14" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-size="13" font-weight="600" fill="#fff">{label}</text></g></g>
</svg>'''


def carte(centre, nom_court, rayon):
    la0, lo0 = centre[3], centre[4]
    k = 185 / (rayon / 111)
    kx = k * math.cos(math.radians(la0))
    P = lambda la, lo: (280 + (lo - lo0) * kx, 262 - (la - la0) * k)
    proches = [c for c in COMMUNES if dist_km((la0, lo0), (c[3], c[4])) <= rayon * 1.15 and c is not centre]
    proches.sort(key=lambda c: -c[5])
    s = ['<defs><clipPath id="mclip"><rect width="560" height="520" rx="16"/></clipPath></defs><g clip-path="url(#mclip)"><rect width="560" height="520" rx="16" fill="#eef4fb"/>',
         '<g stroke="#dbe4ef" stroke-width="1">' + "".join(f'<path d="M{i * 48} 0V520M0 {i * 48}H560"/>' for i in range(12)) + "</g>"]
    r = rayon / 111 * k
    s.append(f'<circle cx="280" cy="262" r="{r:.0f}" fill="rgba(21,87,255,.07)" stroke="#1557ff" stroke-width="2" stroke-dasharray="6 6"/>')
    s.append(f'<text x="280" y="{262 - r + 18:.0f}" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-size="11" fill="#1557ff" font-weight="600">≈ {rayon} km</text>')
    s.append('<circle class="home" cx="280" cy="262" r="22" fill="none" stroke="#ff6a1a" stroke-width="2"/>')
    boites = [(280 + 10, 262 + 10, 280 + 150, 262 + 42)]  # étiquette « chez nous »
    n = 0
    for c in proches:
        if n >= 16:
            break
        x, y = P(c[3], c[4])
        if not (14 < x < 546 and 14 < y < 506):
            continue
        n += 1
        lab = c[0].replace("Saint-", "St-").replace("Sainte-", "Ste-")
        if len(lab) > 18:
            lab = lab[:17] + "."
        wl = 6.6 * len(lab)
        texte = ""
        for gauche in (False, True):
            x1 = x - 9 - wl if gauche else x + 9
            b = (x1 - 2, y - 9, x1 + wl + 2, y + 7)
            if b[0] < 4 or b[2] > 556:
                continue
            if all(b[2] < o[0] or b[0] > o[2] or b[3] < o[1] or b[1] > o[3] for o in boites) and abs(x - 280) + abs(y - 262) > 26:
                boites.append(b)
                texte = f'<text x="{x + (-9 if gauche else 9):.1f}" y="{y + 4:.1f}" text-anchor="{"end" if gauche else "start"}" paint-order="stroke" stroke="#eef4fb" stroke-width="4">{e(lab)}</text>'
                break
        s.append(f'<g class="town"><circle class="d" cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#1557ff" stroke="#fff" stroke-width="2"/>{texte}</g>')
    s.append('<g class="town"><circle class="d" cx="280" cy="262" r="6" fill="#ff6a1a" stroke="#fff" stroke-width="2"/></g>')
    nc = nom_court if len(nom_court) <= 22 else nom_court[:21] + "…"
    wp = 7.4 * len(nc) + 26
    s.append(f'<g transform="translate({min(290, 548 - wp):.0f} 288)"><rect x="0" y="-14" width="{wp:.0f}" height="24" rx="12" fill="#0a1a33"/><text x="{wp / 2:.0f}" y="3" text-anchor="middle" font-family="Manrope,sans-serif" font-size="12" font-weight="800" fill="#fff">{e(nc)}</text></g>')
    villes = [centre[0]] + [c[0] for c in proches if dist_km((la0, lo0), (c[3], c[4])) <= rayon][:15]
    return "".join(s) + "</g>", villes


# ---------------------------------------------------------------- page
def rendre(p, sec, v):
    V = VARIANTES[v]
    nom = p["nom"].strip()
    ville, cp = lire_ville(p)
    tel, tela = tel_intl(p["telephone"]), tel_aff(p["telephone"])
    note = float(str(p["note"]).replace(",", ".")) if str(p.get("note") or "").strip() else None
    avis = int(float(p["avis"])) if str(p.get("avis") or "").strip() else None
    commune = trouver_commune(ville, cp)
    rayon = int(p.get("rayon_km") or sec.get("rayon_km", 25))
    D = {"nom": e(nom), "ville": e(ville), "tel": e(tela), "cp": e(cp), "rayon": rayon,
         "note": note_fr(note) if note else "", "avis": avis or "", "metier": e(sec["metier"])}

    def F(t):
        return t.format(**D) if isinstance(t, str) else t

    sous = e(p.get("sous_titre") or f'{ville.upper()} · {sec["metier"].upper()}')
    titre_h1 = sec["h1"][v % len(sec["h1"])]
    a_avis = bool(note and avis)

    # hero
    if a_avis:
        preuve1 = f'<span><span class="stars">{STAR * 5}</span> <b>{D["note"]}/5</b> · {avis} avis Google</span>'
        tag2 = f'<span>{D["note"]}/5 sur Google<small>{avis} avis clients</small></span>'
    else:
        preuve1 = f'<span>⭐ {F(sec["preuve_sans_avis"])}</span>'
        tag2 = f'<span>{F(sec["tag2_sans_avis"][0])}<small>{F(sec["tag2_sans_avis"][1])}</small></span>'
    art = ART_PLOMBIER if sec.get("art") == "plombier" else art_generique(sec)
    hero = f'''<section class="hero"><div class="wrap"><div>
<span class="live rv"><i></i><span>{F(sec["live"])}</span></span>
<h1 class="rv" style="--d:100ms"><span class="w">{F(titre_h1[0])}</span><span class="w c">{F(titre_h1[1])}</span><span class="w o">{F(titre_h1[2])}</span></h1>
<p class="sub rv" style="--d:200ms">{F(sec["sous_titre"])}</p>
<div class="hero-ctas rv" style="--d:300ms"><a href="tel:{tel}" class="btn btn-call">{PHONE_SVG}Appeler : {tela}</a><a href="#contact" class="btn btn-ghost">{F(sec["cta2"])}</a></div>
<div class="hero-proof rv" style="--d:400ms">{preuve1}<span>📍 {F(sec["preuve_lieu"])}</span><span>{F(sec["preuve3"])}</span></div>
</div>
<div class="hero-art rv" style="--d:200ms" aria-hidden="true">{art}
<div class="tag t1 float"><span class="ico" style="background:#fff2ea">{ico(sec["tag1"][2])}</span><span>{F(sec["tag1"][0])}<small>{F(sec["tag1"][1])}</small></span></div>
<div class="tag t2 float"><span class="ico" style="background:#e9f1ff"><svg viewBox="0 0 24 24" width="20" height="20" fill="#ffc23d"><path d="M12 2l3 6.5 7 .9-5.2 4.8 1.4 7L12 17.8 5.8 21.2l1.4-7L2 9.4l7-.9z"/></svg></span>{tag2}</div>
</div></div>
<svg class="wave-bottom" viewBox="0 0 1440 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30 C 240 70 480 0 720 36 S 1200 70 1440 30 V70 H0Z" fill="#f3f7fc"/></svg></section>'''

    maps = "https://www.google.com/maps/search/?api=1&query=" + html.escape(re.sub(r"\s+", "+", f"{nom} {ville}"))
    def lien(action):
        return {"maps": (maps, ' target="_blank" rel="noopener"', "Itinéraire"), "contact": ("#contact", "", "Écrire")}.get(action, (f"tel:{tel}", "", "Appeler"))
    q = sec["rapide"]
    items = ""
    for i, it in enumerate(q["items"]):
        href, extra, verbe = lien(it[2] if len(it) > 2 else "tel")
        items += f'<a class="rv" style="--d:{i * 60}ms" href="{href}"{extra}>{ico(it[0])}{F(it[1])}<span>{verbe}</span></a>'
    rapide = f'<section class="urg"><div class="wrap"><div class="urg-title rv"><h3>{F(q["titre"])}</h3><span class="eyebrow">{F(q["eyebrow"])}</span></div><div class="urg-grid">{items}</div></div></section>'

    sv = sec["services"]
    cartes = ""
    for i, it in enumerate(sv["items"]):
        big = len(it) > 3 and it[3]
        badge = f'<span class="badge">{F(it[4])}</span>' if len(it) > 4 and it[4] else ""
        cartes += f'<article class="svc rv {"big" if big else ""}" style="--d:{(i % 3) * 80}ms">{badge}<div class="svc-ico">{ico(it[0])}</div><h3>{F(it[1])}</h3><p>{F(it[2])}</p></article>'

    at = sec["atout"]
    checks = "".join(f'<li class="rv" style="--d:{i * 100}ms">{CHECK_SVG}<div><b>{F(b)}</b><span>{F(t)}</span></div></li>' for i, (b, t) in enumerate(at["points"]))
    st = sec["etapes"]
    etapes = "".join(f'<div class="step rv" style="--d:{i * 100}ms"><div class="n">{i + 1}</div><h3>{F(a)}</h3><p>{F(b)}</p></div>' for i, (a, b) in enumerate(st["items"]))

    recherche = html.escape(f"{nom} {ville} avis")
    if a_avis:
        score = f'''<div class="score rv"><span class="gmark">{GOOGLE_SVG}Avis Google</span>
<div><div class="big"><span>{D["note"]}</span><small>/5</small></div><div class="stars">{STAR * 5}</div></div>
<p><b data-count="{avis}">{avis}</b> avis clients sur Google. Merci à tous ceux qui ont pris le temps de partager leur expérience.</p></div>'''
        q1 = f'<div class="quote rv"><span class="stars">{STAR * 5}</span><p>Note moyenne de {D["note"]}/5 sur Google.</p><small>Calculée sur {avis} avis clients publics.</small></div>'
    else:
        score = f'''<div class="score rv"><span class="gmark">{GOOGLE_SVG}Avis Google</span>
<div><div class="big"><span>★</span></div></div><p>Vos avis nous aident à nous faire connaître à {D["ville"]}. Merci pour votre confiance.</p></div>'''
        q1 = ''
    q2 = f'<div class="quote rv" style="--d:100ms"><p>Lire tous les avis de nos clients sur Google.</p><a class="btn btn-ghost" style="min-height:44px;padding:10px 18px;font-size:14px;color:var(--ink);border-color:var(--line)" href="https://www.google.com/search?q={recherche}" target="_blank" rel="noopener">Voir les avis</a></div>'
    q3 = f'<div class="quote cta rv" style="--d:200ms"><p>Vous êtes client ? Votre avis nous aide beaucoup.</p><a class="btn btn-blue" href="https://www.google.com/search?q={recherche}" target="_blank" rel="noopener" style="min-height:44px;padding:10px 18px;font-size:14px">Laisser un avis</a></div>'

    zsvg, villes = carte(commune, nom, rayon) if commune else ("", [ville])
    chips = "".join(f'<span class="{"main" if i < 4 else ""}">{e(n)}</span>' for i, n in enumerate(villes))
    zone_map = f'<div class="map rv"><svg viewBox="0 0 560 520" role="img" aria-label="Carte de la zone autour de {D["ville"]}">{zsvg}</svg></div>' if zsvg else ""

    why_items = []
    for it in sec["pourquoi"]:
        if it[0] == "★":
            if not a_avis:
                continue  # pas d'avis vérifiés : on n'affirme rien
            it = [D["note"] + "/5", "Note Google", f"Sur {avis} avis clients."]
        why_items.append(it)
    why = "".join(f'<div class="rv" style="--d:{i * 100}ms"><strong>{F(a)}</strong><h3>{F(b)}</h3><p>{F(c)}</p></div>' for i, (a, b, c) in enumerate(why_items))
    marques = "".join(f"<span>{e(m)}</span>" for m in sec.get("marques", []))
    faq = "".join(f'<details class="rv"><summary>{F(a)}</summary><p>{F(b)}</p></details>' for a, b in sec["faq"])
    ct = sec["contact"]
    besoins = "".join(f'<input type="radio" name="need" id="n{i}" value="{e(n)}" {"checked" if i == 0 else ""}><label for="n{i}">{e(n)}</label>' for i, n in enumerate(ct["besoins"]))
    delais = ct.get("delais", ["🚨 Urgent", "Cette semaine", "Pas pressé"])
    delais_html = "".join(f'<input type="radio" name="delai" id="d{i}" value="{e(re.sub(r"^[^A-Za-zÀ-ÿ0-9]+", "", d))}" {"checked" if i == 1 else ""}><label for="d{i}">{e(d)}</label>' for i, d in enumerate(delais))

    S = {
        "services": f'<section class="pad" id="services"><div class="wrap"><span class="eyebrow rv">{F(sv["eyebrow"])}</span><h2 class="rv">{F(sv["h2"])}</h2><p class="lead rv">{F(sv["lead"])}</p><div class="svc-grid">{cartes}</div></div></section>',
        "feature": f'<section class="leak pad" id="{at["id"]}"><div class="wrap"><div><span class="eyebrow rv">{F(at["eyebrow"])}</span><h2 class="rv">{F(at["h2"])}</h2><p class="lead rv">{F(at["lead"])}</p><ul class="checks">{checks}</ul><a href="tel:{tel}" class="btn btn-call rv" style="margin-top:30px">{F(at["cta"])}</a></div><div class="scan rv" aria-hidden="true">{art_scan(sec)}</div></div></section>',
        "steps": f'<section class="pad"><div class="wrap" style="text-align:center"><span class="eyebrow rv">Comment ça se passe</span><h2 class="rv">{F(st["h2"])}</h2><div class="steps">{etapes}</div></div></section>',
        "reviews": f'<section class="pad" id="avis"><div class="wrap"><span class="eyebrow rv">Avis clients</span><h2 class="rv">Ils nous ont <em>fait confiance.</em></h2><div class="reviews">{score}<div class="quotes">{q1}{q2}{q3}</div></div></div></section>',
        "zone": f'<section class="zone pad" id="zone"><div class="wrap"><div><span class="eyebrow rv">{F(sec["zone"]["eyebrow"])}</span><h2 class="rv">{F(sec["zone"]["h2"])}</h2><p class="lead rv">{F(sec["zone"]["lead"])}</p><div class="towns rv">{chips}</div></div>{zone_map}</div></section>',
        "why": f'<section class="pad"><div class="wrap"><span class="eyebrow rv">Pourquoi {D["nom"]}</span><h2 class="rv">{F(sec["pourquoi_h2"])}</h2><div class="why" style="--n:{len(why_items)}">{why}</div>' + (f'<div class="brands rv">{marques}</div>' if marques else "") + "</div></section>",
        "faq": f'<section class="pad"><div class="wrap" style="text-align:center"><span class="eyebrow rv">Questions fréquentes</span><h2 class="rv">Vous vous <em>demandez…</em></h2><div class="faq" style="text-align:left">{faq}</div></div></section>',
        "contact": f'''<section class="contact pad" id="contact"><div class="wrap"><div>
<span class="eyebrow rv">Contact</span><h2 class="rv">{F(ct["h2"])}</h2><p class="lead rv">{F(ct["lead"])}</p>
<a class="big-phone rv" href="tel:{tel}"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>{tela}</a>
<p class="alt-phones rv" style="margin-top:14px">📍 {D["ville"]} {D["cp"]} · <a href="{maps}" target="_blank" rel="noopener">Itinéraire</a></p></div>
<form class="form rv" id="devis" novalidate><h3>{F(ct["titre_form"])}</h3><p class="hint">Votre demande part en SMS vers notre téléphone, on vous rappelle.</p>
<div class="f"><label>Votre besoin</label><div class="chips">{besoins}</div></div>
<div class="f-row"><div class="f"><label for="nom">Nom</label><input id="nom" autocomplete="name" placeholder="Votre nom"></div>
<div class="f"><label for="tel">Téléphone</label><input id="tel" type="tel" inputmode="tel" autocomplete="tel" placeholder="06 12 34 56 78"></div>
<div class="f"><label for="ville">Commune</label><input id="ville" list="villes" placeholder="{D["ville"]}"><datalist id="villes">{"".join(f'<option value="{e(n)}">' for n in villes)}</datalist></div>
<div class="f"><label>{F(ct.get("label_delai", "Délai"))}</label><div class="chips">{delais_html}</div></div>
<div class="f full"><label for="msg">{F(ct.get("label_msg", "Votre message"))}</label><textarea id="msg" placeholder="{F(ct["exemple"])}"></textarea></div></div>
<p class="err" id="err" role="alert"></p>
<button class="btn btn-call" type="submit"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>Envoyer ma demande par SMS</button>
<small class="legal">Pour aller plus vite, appelez le {tela}.</small></form></div></section>''',
    }
    corps, prec = [], "quick"
    for nomsec in V["ordre"]:
        bloc = S[nomsec]
        if nomsec in CLAIRES and prec in CLAIRES:
            bloc = bloc.replace('class="pad"', 'class="pad" style="padding-top:0"', 1).replace('class="zone pad"', 'class="zone pad" style="padding-top:0"', 1)
        corps.append(bloc)
        prec = nomsec

    nav = "".join(f'<a href="#{a}">{F(b)}</a>' for a, b in sec["nav"])
    pol = sec["police"]
    polices = f'family={pol["google"]}&{MONO}'
    css_var = CSS.replace('--f-display:"Archivo",system-ui,sans-serif', f'--f-display:"{pol["nom"]}",{pol.get("secours", "system-ui,sans-serif")}')
    extra_css = pol.get("css", "") + "@media (min-width:1001px){.why{grid-template-columns:repeat(var(--n,4),minmax(0,1fr))}}"
    if V["inverse"]:
        extra_css += "@media (min-width:1001px){.hero .wrap>div:first-child{order:2}.hero .wrap{grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr)}}"

    jsonld = json.dumps({"@context": "https://schema.org", "@type": sec.get("schema", "LocalBusiness"), "name": nom, "telephone": tel,
                         "address": {"@type": "PostalAddress", "addressLocality": ville, "postalCode": cp, "addressCountry": "FR"}}, ensure_ascii=False)
    fav = re.sub(r"\s+", " ", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#0a1a33"/><rect x="12" y="12" width="40" height="40" rx="10" fill="#fff"/><g transform="translate(16 16) scale(1.333)">{I[sec["icone"]]}</g></svg>')
    fav = "data:image/svg+xml," + fav.replace("#", "%23").replace('"', "'").replace("<", "%3C").replace(">", "%3E")

    page = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow,noarchive">
<title>{F(sec["title"])}</title>
<meta name="description" content="{F(sec["description"])}">
<meta name="theme-color" content="#0a1a33">
<link rel="icon" href="{fav}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{polices}&display=swap">
<script type="application/ld+json">{jsonld}</script>
<style>
{css_var}
{extra_css}
</style>
</head>
<body>
<div class="topbar"><span class="dot"></span>{F(sec["topbar"])} · <a href="tel:{tel}">{tela}</a></div>
<header class="nav"><div class="wrap">
<a href="#top" class="logo" aria-label="{D["nom"]}, accueil"><span class="logo-mark"><svg viewBox="0 0 24 24">{I[sec["icone"]]}</svg></span><span class="logo-txt">{e(nom.upper())}<small>{sous}</small></span></a>
<nav class="nav-links">{nav}<a href="tel:{tel}" class="btn btn-call">{PHONE_SVG}<span class="t">{tela}</span></a></nav>
</div></header>
<main id="top">
{hero}
{rapide}
{"".join(corps)}
</main>
<footer><div class="wrap">
<div><a href="#top" class="logo" style="color:#fff"><span class="logo-mark"><svg viewBox="0 0 24 24">{I[sec["icone"]]}</svg></span><span class="logo-txt">{e(nom.upper())}<small>{sous}</small></span></a><p style="margin-top:14px;max-width:36ch">{F(sec["pied"])}</p></div>
<div><h4>Contact</h4><p><a href="tel:{tel}">{tela}</a><br>{D["ville"]} {D["cp"]}</p></div>
<div><h4>Horaires</h4><p>{F(p.get("horaires") or sec["horaires"])}</p></div>
<div class="legal">{D["nom"]} · {D["ville"]} · © <span id="yr"></span> · Aperçu privé préparé par Miloud Mazari, visible uniquement avec ce lien.</div>
</div></footer>
<div class="mbar"><a href="tel:{tel}" class="btn btn-call">{PHONE_SVG}Appeler</a><a href="#contact" class="btn btn-blue">{F(sec.get("mbar2", "Devis"))}</a></div>
<script>
const PHONE={json.dumps(tel)},NOM={json.dumps(nom)};
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
$('#yr').textContent=new Date().getFullYear();
$('#devis').addEventListener('submit',ev=>{{
  ev.preventDefault();const err=$('#err');err.textContent='';
  const nom=$('#nom').value.trim(),tel=$('#tel').value.replace(/[\\s.\\-]/g,''),ville=$('#ville').value.trim(),msg=$('#msg').value.trim();
  if(!nom){{err.textContent='Indiquez votre nom.';return}}
  if(!/^(\\+33|0)\\d{{9}}$/.test(tel)){{err.textContent='Indiquez un numéro de téléphone valide.';return}}
  const body=`Demande ${{NOM}}\\nBesoin : ${{$('input[name=need]:checked').value}} (${{$('input[name=delai]:checked').value}})\\nNom : ${{nom}}\\nTél : ${{tel}}${{ville?`\\nCommune : ${{ville}}`:''}}${{msg?`\\n${{msg}}`:''}}`;
  const sep=/iPhone|iPad|iPod|Mac/.test(navigator.userAgent)?'&':'?';
  location.href=`sms:${{PHONE}}${{sep}}body=${{encodeURIComponent(body)}}`;
}});
const io=new IntersectionObserver(es=>es.forEach(en=>{{if(!en.isIntersecting)return;en.target.classList.add('in');io.unobserve(en.target);
  $$('[data-count]',en.target).forEach(c=>{{const to=+c.dataset.count,t0=performance.now();c.textContent='0';(function tick(t){{const p=Math.min(1,(t-t0)/1300);c.textContent=Math.round(to*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(tick)}})(t0)}})}}),{{threshold:.15}});
$$('.rv').forEach(el=>io.observe(el));
</script>
</body>
</html>
'''
    pal = sec["palettes"][v % len(sec["palettes"])]
    return appliquer_palette(page, deriver(*pal))


# ---------------------------------------------------------------- modèles sectoriels dédiés
import importlib.util
MODELES = ICI / "modeles"
PHOTOS = json.loads((MODELES / "photos.json").read_text(encoding="utf-8")) if (MODELES / "photos.json").exists() else {}
sys.path.insert(0, str(MODELES))


ALIAS = {"chauffagiste": "plombier", "plombier-chauffagiste": "plombier"}


def modele(secteur):
    secteur = ALIAS.get(secteur, secteur)
    f = MODELES / f"{secteur}.py"
    if not f.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"modele_{secteur}", f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def donnees(p, sec, v):
    """Données d'un prospect pour un modèle sectoriel (voir modeles/CONTRAT.md)."""
    nom = p["nom"].strip()
    ville, cp = lire_ville(p)
    note = float(str(p["note"]).replace(",", ".")) if str(p.get("note") or "").strip() else None
    avis = int(float(p["avis"])) if str(p.get("avis") or "").strip() else 0
    commune = trouver_commune(ville, cp)
    rayon = int(p.get("rayon_km") or sec.get("rayon_km", 25))
    villes = carte(commune, nom, rayon)[1] if commune else [ville]
    ph = PHOTOS.get(p["secteur"], [])
    k = (v * 2) % len(ph) if ph else 0
    return {
        "nom": nom, "prenom": (p.get("prenom") or "").strip(), "ville": ville, "cp": cp,
        "tel": tel_intl(p["telephone"]), "tel_aff": tel_aff(p["telephone"]),
        "note": note_fr(note) if note and avis else "", "avis": avis if note else 0,
        "rayon": rayon, "villes": villes, "v": v,
        "maps": "https://www.google.com/maps/search/?api=1&query=" + re.sub(r"\s+", "+", f"{nom} {ville}"),
        "adresse": (p.get("adresse") or "").strip(), "horaires": (p.get("horaires") or "").strip(),
        "photos": ph[k:] + ph[:k],
    }


# ---------------------------------------------------------------- fichier de prospects
def lire_prospects(chemin):
    if chemin.suffix.lower() == ".csv":
        with chemin.open(encoding="utf-8-sig", newline="") as fh:
            return list(csv.DictReader(fh))
    return json.loads(chemin.read_text(encoding="utf-8"))


def ecrire_prospects(chemin, lignes):
    if chemin.suffix.lower() == ".csv":
        champs = []
        for l in lignes:
            champs += [k for k in l if k not in champs]
        with chemin.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=champs)
            w.writeheader()
            w.writerows(lignes)
    else:
        chemin.write_text(json.dumps(lignes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    sortie = Path(sys.argv[2]) if len(sys.argv) > 2 else ICI.parent / "dist"
    prospects = lire_prospects(src)

    # variantes : réparties en tourniquet par secteur, triées par ville,
    # pour que deux voisins du même métier n'aient pas la même page
    compte = {}
    for p in sorted(prospects, key=lambda p: (p.get("secteur", ""), lire_ville(p)[0], p.get("nom", ""))):
        if str(p.get("variante") or "").strip() == "":
            sec = p.get("secteur", "")
            pris = [int(q["variante"]) for q in prospects if q.get("secteur") == sec and str(q.get("variante") or "").strip()]
            n = compte.get(sec, len(pris))
            p["variante"] = str(n % 3 + 1)
            compte[sec] = n + 1

    if sortie.exists():
        shutil.rmtree(sortie)
    sortie.mkdir(parents=True)
    faits, erreurs = [], []
    for p in prospects:
        if str(p.get("ne_pas_contacter", "")).lower() in ("1", "oui", "true", "yes"):
            continue
        sec = SECTEURS.get(ALIAS.get(p.get("secteur", ""), p.get("secteur", "")))
        if not sec:
            erreurs.append(f'{p.get("nom")} : secteur inconnu « {p.get("secteur")} »')
            continue
        if not p.get("chemin"):
            mots = [m for m in slug(p["nom"]).split("-") if len(m) > 2 and m not in ("les", "eau", "des", "aux", "the")]
            court = (mots[0] if mots else "m")[:10]
            p["chemin"] = f'{court}-{"".join(secrets.choice("abcdefghijkmnpqrstuvwxyz23456789") for _ in range(7))}'
        d = sortie / p["chemin"]
        d.mkdir(parents=True, exist_ok=True)
        v = int(p["variante"]) - 1
        m = modele(p["secteur"])
        page = m.page(donnees(p, sec, v)) if m else rendre(p, sec, v)
        (d / "index.html").write_text(page, encoding="utf-8")
        faits.append(p)

    vide = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page introuvable</title></head><body style="font-family:system-ui;padding:40px;color:#333">Page introuvable.</body></html>'
    # pages faites à la main (ex. gsh-plomberie/) à garder sur le même site :
    # tout ce qui est dans un dossier « pages-fixes » à côté du fichier de prospects
    fixes = src.parent / "pages-fixes"
    if fixes.is_dir():
        for f in fixes.iterdir():
            (shutil.copytree if f.is_dir() else shutil.copy)(f, sortie / f.name)
            print("  + page fixe :", f.name)
    (sortie / "index.html").write_text(vide, encoding="utf-8")
    (sortie / "404.html").write_text(vide, encoding="utf-8")
    (sortie / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (sortie / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow, noarchive\n  Referrer-Policy: no-referrer\n", encoding="utf-8")

    ecrire_prospects(src, prospects)
    zp = sortie.parent / (sortie.name + ".zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(sortie.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(sortie))
    print(f"{len(faits)} maquettes générées dans {sortie} (zip : {zp})")
    for x in erreurs:
        print("  ⚠", x)


if __name__ == "__main__":
    main()
