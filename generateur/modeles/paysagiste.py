"""Paysagiste — « Carnet de jardin ».

Vert profond, mousse, lin, terre. Gloock (titres) + Figtree.
Les saisons comme fil conducteur (onglets de carnet, frise des quatre saisons), plan de jardin vu
du dessus en SVG avec légende numérotée pour les services, feuilles dessinées, grandes photos.
v0 : page de carnet lignée + photo et onglets de saisons · v1 : fond vert profond et photo
en forme de feuille · v2 : panorama plein cadre posé sur une frise de saisons, titre dessous.
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Gloock&family=Figtree:wght@400;500;600"

PALETTES = [
    # fond lin, carte, encre, secondaire, vert profond, mousse (aplat), terre (bouton), clair sur vert
    dict(bg="#f1ece1", card="#faf7f0", ink="#1e2a20", mute="#525a4e", deep="#1f3a2b", moss="#a9b884", earth="#94451f", lt="#dfe8c2"),
    dict(bg="#e8ebdf", card="#f6f7f0", ink="#17241b", mute="#4a584b", deep="#22381f", moss="#b4c08c", earth="#8a4a1c", lt="#ece1b0"),
    dict(bg="#f3eadb", card="#fbf6ec", ink="#2a2418", mute="#5d5242", deep="#34391d", moss="#b8b77e", earth="#9b4b25", lt="#f0dca9"),
]
SAISONS_C = ["#b9cf7a", "#e3c04f", "#c9773c", "#9fb3bf"]

TITRES = [
    ("Un jardin", "qui vit", "toute l'année."),
    ("Votre jardin,", "saison après", "saison."),
    ("Paysagiste", "à {ville},", "de la graine à la haie."),
]

SERVICES = [
    ("Création", "Massifs, allées, plantations : on dessine le jardin avec vous, selon le terrain et l'exposition."),
    ("Entretien", "Passages ponctuels ou réguliers : désherbage, nettoyage, massifs, évacuation des déchets verts."),
    ("Taille", "Haies, arbustes, arbres et fruitiers, à la bonne période pour chaque plante."),
    ("Gazon", "Création de pelouse, regarnissage, tonte et remise en état."),
    ("Clôtures", "Pose de clôtures, brise-vue et portillons pour délimiter et abriter le jardin."),
]

SAISONS = [
    ("Printemps", ["Création et plantations", "Semis et remise en état du gazon", "Préparation des massifs"]),
    ("Été", ["Tonte et entretien régulier", "Taille d'entretien des haies", "Conseils d'arrosage"]),
    ("Automne", ["Plantation d'arbres et d'arbustes", "Ramassage des feuilles", "Nettoyage des massifs"]),
    ("Hiver", ["Taille des arbres et fruitiers", "Pose de clôtures", "Préparation du printemps"]),
]

ETAPES = [
    ("On vient voir le jardin", "Terrain, exposition, envies, budget : on fait le tour ensemble."),
    ("Proposition & devis", "Ce qu'on propose de faire, quand et pour combien, noir sur blanc."),
    ("Travaux & suivi", "On réalise, on nettoie, et on peut revenir à chaque saison."),
]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
FEUILLE = '<svg class="leaf" viewBox="0 0 120 200" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true"><path d="M60 196V40"/><path d="M60 10C20 50 18 120 60 170 102 120 100 50 60 10z"/><path d="M60 60 38 44M60 84 32 66M60 108 30 92M60 132 36 120M60 60l22-16M60 84l28-18M60 108l30-16M60 132l24-12"/></svg>'
BRINDILLE = '<svg viewBox="0 0 40 40" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M8 34C16 24 22 16 34 6"/><path d="M18 22c-6-1-9-5-9-11 6 1 9 5 9 11zM24 16c1-6 5-9 11-9-1 6-5 9-11 9z"/></svg>'

# plan de jardin vu du dessus (décor) ; repères 1 à 5 = services
PLAN = '''<svg class="plan" viewBox="0 0 520 380" role="img" aria-label="Plan de jardin dessiné : massifs, pelouse, haie, arbres, clôture">
<defs><pattern id="tonte" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="14" height="28" fill="var(--moss)"/><rect x="14" width="14" height="28" fill="var(--moss)" opacity=".78"/></pattern></defs>
<rect x="6" y="6" width="508" height="368" fill="var(--card)" stroke="var(--ink)" stroke-width="1.2"/>
<path d="M6 6h508v368H6z" fill="none" stroke="var(--earth)" stroke-width="3" stroke-dasharray="2 9"/>
<path d="M150 90h300v230H150z" fill="url(#tonte)" stroke="var(--deep)" stroke-width="1"/>
<path d="M40 374V250q0-40 40-60l70-30" fill="none" stroke="#c8b48f" stroke-width="26" stroke-linecap="round"/>
<path d="M40 374V250q0-40 40-60l70-30" fill="none" stroke="var(--ink)" stroke-width=".8" stroke-dasharray="4 5"/>
<g fill="var(--deep)" opacity=".9">''' + "".join(f'<circle cx="{30 + i * 26}" cy="34" r="15"/>' for i in range(18)) + '''</g>
<ellipse cx="95" cy="110" rx="60" ry="36" fill="#d9a3a0" stroke="var(--ink)" stroke-width=".8"/>
<g fill="#e9c46a">''' + "".join(f'<circle cx="{58 + (i % 6) * 15}" cy="{98 + (i // 6) * 16}" r="4"/>' for i in range(12)) + '''</g>
<g stroke="var(--ink)" stroke-width=".8"><circle cx="470" cy="330" r="34" fill="var(--deep)" opacity=".85"/><circle cx="470" cy="330" r="3" fill="var(--card)"/>
<circle cx="230" cy="210" r="26" fill="var(--deep)" opacity=".75"/><circle cx="230" cy="210" r="3" fill="var(--card)"/></g>
<g font-family="Figtree,sans-serif" font-size="15" font-weight="600" text-anchor="middle">
''' + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="var(--earth)"/><text x="{x}" y="{y + 5}" fill="#fff">{n}</text>'
              for n, (x, y) in enumerate([(95, 110), (330, 150), (300, 34), (380, 260), (500, 200)], 1)) + '''</g></svg>'''

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.65 Figtree,system-ui,sans-serif;overflow-x:hidden}
img{display:block;max-width:100%}
a{color:inherit}
h1,h2,h3{font-family:Gloock,Georgia,serif;font-weight:400;line-height:1.02;margin:0;letter-spacing:-.01em}
h1 em,h2 em{font-style:normal;color:var(--earth)}
:focus-visible{outline:2px solid var(--earth);outline-offset:3px}
.w{max-width:1260px;margin:0 auto;padding:0 20px}
.ey{display:inline-flex;align-items:center;gap:8px;font:600 13px/1.3 Figtree,sans-serif;letter-spacing:.08em;color:var(--deep);margin:0}
.ph{overflow:hidden;background:var(--moss);position:relative}
.ph img{width:100%;height:100%;object-fit:cover;transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.ph:hover img{transform:scale(1.04)}
.leaf{width:60px;height:100px;color:var(--deep);opacity:.6}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 24px;background:var(--earth);color:#fff;text-decoration:none;font:600 15px/1 Figtree,sans-serif;border:1.5px solid var(--earth);border-radius:6px 22px 6px 22px;transition:border-radius .4s,background .25s,color .25s;white-space:nowrap}
.btn:hover{border-radius:22px 6px 22px 6px}
.btn.l{background:transparent;color:inherit;border-color:currentColor}
.acts{display:flex;flex-wrap:wrap;gap:10px}
.h1t{font-size:clamp(46px,10vw,104px);line-height:.98}
.h1t span{display:block}
.h1t{overflow-wrap:break-word;hyphens:manual}
.lead{font-size:18px;max-width:42ch;margin:20px 0 26px;color:var(--mute)}
.nt{display:inline-flex;align-items:center;gap:8px;font-size:14px;margin:20px 0 0}
.nt b{font:400 22px/1 Gloock,serif}
/* en-tête */
.hd{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid color-mix(in srgb,var(--ink) 12%,transparent)}
.hd .w{display:flex;align-items:center;justify-content:space-between;gap:14px;height:64px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;min-width:0;font:400 21px/1 Gloock,serif;color:var(--deep)}
.logo span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.logo svg{flex:none;color:var(--earth)}
.nav{display:none;gap:26px;font-size:15px;font-weight:500}
.nav a{text-decoration:none}
.nav a:hover{color:var(--earth)}
.hd .btn{min-height:40px;padding:0 16px;font-size:14px;flex:none}
/* onglets de saisons */
.tabs{display:flex}
.tabs a{flex:1;text-align:center;text-decoration:none;font:600 12px/1 Figtree,sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:13px 4px;color:#1c2418;transition:padding .3s}
.tabs a:hover{padding-top:18px}
/* v0 : carnet */
.h0{display:grid}
.h0 .pg{position:relative;padding:44px 20px 50px;background:repeating-linear-gradient(180deg,transparent 0 33px,color-mix(in srgb,var(--deep) 13%,transparent) 33px 34px);background-position:0 20px}
.h0 .pg::before{content:"";position:absolute;top:0;bottom:0;left:12px;width:1.5px;background:color-mix(in srgb,var(--earth) 45%,transparent)}
.h0 .leaf{position:absolute;right:18px;top:26px;transform:rotate(18deg)}
.h0 .ph{aspect-ratio:4/3.4;order:-1}
.h0 .pg{order:1}
/* v1 : feuille */
.h1x{background:var(--deep);color:var(--card);padding:44px 0 56px;overflow:hidden;position:relative}
.h1x .gr{display:grid;gap:34px;align-items:center}
.h1x .ey,.h1x .h1t em{color:var(--lt)}
.h1x .lead{color:color-mix(in srgb,var(--card) 84%,var(--deep))}
.h1x .btn{background:var(--lt);color:var(--deep);border-color:var(--lt)}
.h1x .btn.l{background:transparent;color:var(--lt)}
.h1x .fe{position:relative}
.h1x .fe .ph{aspect-ratio:1/1.05;border-radius:0 52% 0 52%}
.h1x .fe::after{content:"";position:absolute;left:8%;right:8%;top:50%;height:1.5px;background:var(--lt);transform:rotate(-45deg);opacity:.55;pointer-events:none}
.h1x .leaf{position:absolute;left:-14px;bottom:-30px;width:150px;height:250px;color:var(--lt);opacity:.14}
/* v2 : panorama */
.h2x .pano{aspect-ratio:4/3.3;max-height:76vh;width:100%}
.h2x .fr{display:grid;grid-template-columns:repeat(4,1fr);height:12px}
.h2x .gr{display:grid;gap:10px;padding-top:40px;padding-bottom:56px}
.h2x .lead{margin-top:0}
/* sections */
.sec{padding:84px 0}
.sh{max-width:720px;margin-bottom:40px}
.sh h2,.h2{font-size:clamp(38px,6vw,66px);margin-top:12px}
.sh p{color:var(--mute);margin:16px 0 0;max-width:52ch}
/* plan */
.pl{display:grid;gap:34px;align-items:center}
.plan{width:100%;height:auto;filter:drop-shadow(0 18px 30px rgba(30,40,20,.12))}
.lg{padding:0;margin:0;counter-reset:lg}
.lg li{list-style:none;display:grid;grid-template-columns:44px 1fr;gap:2px 16px;padding:18px 0;border-top:1px solid color-mix(in srgb,var(--ink) 16%,transparent)}
.lg li::before{counter-increment:lg;content:counter(lg);grid-row:span 2;width:34px;height:34px;border-radius:50%;background:var(--earth);color:#fff;display:grid;place-items:center;font-weight:600;transition:transform .3s}
.lg li:hover::before{transform:scale(1.15)}
.lg h3{font-size:28px}
.lg p{margin:0;color:var(--mute)}
/* saisons */
.sa{background:var(--deep);color:var(--card)}
.sa .ey{color:var(--lt)}
.sa .sh p{color:color-mix(in srgb,var(--card) 80%,var(--deep))}
.sa h2 em{color:var(--lt)}
.ss{display:grid;gap:14px}
.ss article{background:color-mix(in srgb,var(--card) 7%,var(--deep));padding:26px 22px 28px;position:relative;border-top:10px solid var(--c);transition:transform .4s}
.ss article:hover{transform:translateY(-6px)}
.ss h3{font-size:34px;color:var(--c)}
.ss ul{padding:0;margin:14px 0 0}
.ss li{list-style:none;padding:9px 0;border-top:1px solid color-mix(in srgb,var(--card) 16%,transparent);display:flex;gap:10px;align-items:center}
.ss li svg{color:var(--c);flex:none}
.ss .n{position:absolute;right:20px;top:20px;font:400 14px/1 Gloock,serif;color:color-mix(in srgb,var(--card) 60%,var(--deep))}
/* grand visuel */
.im{position:relative}
.im .ph{height:min(78vh,640px);min-height:420px}
.im .cap{position:absolute;left:20px;right:20px;bottom:20px;background:var(--bg);padding:22px 22px;max-width:520px}
.im .cap p{margin:10px 0 0;color:var(--mute)}
.im .cap h2{font-size:clamp(30px,4.4vw,46px)}
/* note */
.av{display:flex;flex-wrap:wrap;gap:18px 30px;align-items:center;padding:34px 0;border-bottom:1px solid color-mix(in srgb,var(--ink) 16%,transparent)}
.av .big{font:400 clamp(66px,10vw,110px)/.9 Gloock,serif;margin:0;color:var(--deep)}
.av .big small{font-size:.32em;color:var(--mute)}
.av p{margin:0;max-width:34ch}
/* étapes */
.et{display:grid;gap:30px;padding:0;margin:0}
.et li{list-style:none;position:relative;padding-top:22px;border-top:2px solid var(--deep)}
.et li b{font:400 54px/1 Gloock,serif;color:var(--moss);display:block;margin-bottom:8px;-webkit-text-stroke:1px var(--deep)}
.et h3{font-size:26px;margin-bottom:6px}
.et p{margin:0;color:var(--mute)}
/* zone */
.zn{background:var(--card);border-block:1px solid color-mix(in srgb,var(--ink) 12%,transparent)}
.zn .gr{display:grid;gap:26px}
.vl{display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:0}
.vl li{list-style:none;padding:7px 14px;border:1px solid color-mix(in srgb,var(--deep) 35%,transparent);border-radius:16px 4px;font-size:15px}
.vl li:first-child{background:var(--deep);color:var(--card);border-color:var(--deep)}
/* contact */
.ct{display:grid;gap:34px}
.ct dl{margin:22px 0 0}
.ct dt{font-weight:600;font-size:13px;letter-spacing:.08em;color:var(--deep);padding-top:16px}
.ct dd{margin:4px 0 0;padding-bottom:16px;border-bottom:1px dashed color-mix(in srgb,var(--ink) 25%,transparent);font-size:18px}
.ct dd .t{font:400 30px/1.1 Gloock,serif;text-decoration:none}
.ct dd small{display:block;font-size:14px;margin-top:4px}
.frm{background:var(--card);padding:28px 20px;border-radius:4px 40px 4px 40px;box-shadow:0 20px 40px rgba(30,40,20,.08)}
.frm h3{font-size:30px}
.frm .sub{margin:6px 0 18px;color:var(--mute);font-size:15px}
.f{display:grid;gap:6px;margin-bottom:14px}
.f label,legend{font-size:14px;font-weight:600}
.f input,.f textarea{width:100%;font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:1.5px solid color-mix(in srgb,var(--ink) 30%,transparent);padding:12px;border-radius:4px}
.f textarea{min-height:104px;resize:vertical}
.f input:focus,.f textarea:focus{outline:2px solid var(--earth);outline-offset:1px}
.two{display:grid;gap:0 14px}
fieldset{border:0;padding:0;margin:0 0 16px;min-width:0}
.ch{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.ch label{position:relative}
.ch input{position:absolute;opacity:0;inset:0}
.ch span{display:inline-block;padding:8px 14px;border:1px solid color-mix(in srgb,var(--deep) 40%,transparent);border-radius:14px 4px;font-size:14px;cursor:pointer}
.ch input:checked+span{background:var(--deep);color:var(--card);border-color:var(--deep)}
.ch input:focus-visible+span{outline:2px solid var(--earth);outline-offset:2px}
[data-err]{color:#9b2c1c;font-weight:600;min-height:1.2em;margin:0 0 10px}
.frm .btn{width:100%}
/* pied */
.ft{background:var(--deep);color:var(--card);padding:56px 0 120px;font-size:14px}
.ft .nm{font:400 clamp(32px,6vw,60px)/1 Gloock,serif;margin:0 0 14px}
.ft p{margin:0 0 8px;color:color-mix(in srgb,var(--card) 80%,var(--deep))}
.ft a{color:var(--lt)}
.ft .tabs{margin-bottom:40px}
/* barre mobile */
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1fr 1.3fr;gap:8px;padding:8px 8px calc(8px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid color-mix(in srgb,var(--ink) 14%,transparent);box-shadow:0 -6px 24px rgba(20,30,15,.14)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:50px;text-decoration:none;font-weight:600;font-size:15px;background:var(--deep);color:var(--card);border-radius:6px 20px 6px 20px}
.mbar a+a{background:var(--earth);color:#fff}
.rv{opacity:0;transform:translateY(22px);transition:opacity .9s,transform .9s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .ss{grid-template-columns:1fr 1fr}
 .two{grid-template-columns:1fr 1fr}
 .et{grid-template-columns:repeat(3,1fr)}
 .h2x .gr{grid-template-columns:1.4fr 1fr;align-items:end;gap:40px}
 .im .cap{left:40px;bottom:40px;padding:30px}
}
@media (min-width:1000px){
 .w{padding:0 40px}
 .nav{display:flex}
 .h0{grid-template-columns:1fr 1fr 56px;min-height:calc(100vh - 64px);max-height:880px}
 .h0 .pg{padding:90px 50px 60px 70px;display:flex;flex-direction:column;justify-content:center}
 .h0 .pg::before{left:44px}
 .h0 .leaf{right:40px;top:60px;width:84px;height:140px}
 .h0 .ph{aspect-ratio:auto}
 .h0 .ph{order:2}
 .h0 .tabs{flex-direction:column;order:3}
 .h0 .tabs a{writing-mode:vertical-rl;padding:0;display:grid;place-items:center}
 .h0 .tabs a:hover{padding:0 0 0 6px}
 .h1x{padding:80px 0 90px}
 .h1x .gr{grid-template-columns:1.1fr 1fr;gap:70px}
 .pl{grid-template-columns:1.25fr 1fr;gap:60px}
 .ss{grid-template-columns:repeat(4,1fr)}
 .ct{grid-template-columns:1fr 1.05fr;gap:70px}
 .frm{padding:42px}
 .zn .gr{grid-template-columns:1fr 1.4fr;align-items:center;gap:60px}
 .mbar{display:none}
 .ft{padding-bottom:60px}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""


def _horaires(d):
    h = (d.get("horaires") or "").strip()
    return e(h) if h else "Horaires à confirmer — appelez-nous"


def _tabs(cls=""):
    return f'<nav class="tabs {cls}" aria-label="Les saisons">' + "".join(
        f'<a href="#saisons" style="background:{c}">{n}</a>' for (n, _), c in zip(SAISONS, SAISONS_C)) + '</nav>'


def page(d):
    v = d.get("v", 0) % 3
    p = PALETTES[v]
    nom, ville, tel, tela = e(d["nom"]), e(d["ville"]), e(d["tel"]), e(d["tel_aff"])
    ph = d.get("photos") or [["", "Jardin entretenu"]]

    def img(i, w, cls="", lazy=True):
        x = ph[i % len(ph)]
        lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return f'<div class="ph {cls}"><img src="{e(photo(x[0], w))}" alt="{e(x[1])}"{lz} decoding="async"></div>'

    t = [x.replace("{ville}", d["ville"]) for x in TITRES[v]]
    h1 = f'<h1 class="h1t"><span>{e(t[0])}</span><span><em>{e(t[1])}</em></span><span>{e(t[2])}</span></h1>'
    lead = f'<p class="lead">Paysagiste à {ville} : création de jardin, entretien, taille, gazon et clôtures. On s\'occupe de votre extérieur au fil des saisons.</p>'
    acts = f'<div class="acts"><a class="btn" href="tel:{tel}">{TEL}Appeler {tela}</a><a class="btn l" href="#devis">Devis pour mon jardin</a></div>'
    nt = f'<p class="nt"><b>{e(d["note"])}</b>/5 · {int(d.get("avis") or 0)} avis Google</p>' if d.get("note") else ""

    if v == 0:
        hero = f'''<section class="h0">{_tabs()}<div class="pg">{FEUILLE}<p class="ey">{BRINDILLE}Carnet de jardin · {ville}</p><div style="height:20px"></div>{h1}{lead}{acts}{nt}</div>
{img(0, 1500, "", False)}</section>'''
    elif v == 1:
        hero = f'''<section class="h1x">{FEUILLE}<div class="w gr"><div><p class="ey">{BRINDILLE}Paysagiste · {ville}</p><div style="height:20px"></div>{h1}{lead}{acts}{nt}</div>
<div class="fe">{img(0, 1200, "", False)}</div></div></section>'''
    else:
        hero = f'''<section class="h2x">{img(0, 2200, "pano", False)}<div class="fr" aria-hidden="true">{"".join(f'<span style="background:{c}"></span>' for c in SAISONS_C)}</div>
<div class="w gr"><div><p class="ey">{BRINDILLE}Paysagiste à {ville}</p><div style="height:16px"></div>{h1}</div><div>{lead}{acts}{nt}</div></div></section>'''

    lg = "".join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in SERVICES)
    ss = "".join(f'<article class="rv" style="--c:{c}"><span class="n">0{i + 1}</span><h3>{n}</h3><ul>{"".join(f"<li>{BRINDILLE}{x}</li>" for x in l)}</ul></article>'
                 for i, ((n, l), c) in enumerate(zip(SAISONS, SAISONS_C)))
    et = "".join(f'<li class="rv"><b>{i + 1}</b><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(ETAPES))
    av = ""
    if d.get("note"):
        q = e(f'{d["nom"]} {d["ville"]} avis')
        av = f'''<div class="av rv"><p class="big">{e(d["note"])}<small> /5</small></p><p>Note moyenne sur Google, calculée sur {int(d.get("avis") or 0)} avis publics.</p>
<a class="btn l" href="https://www.google.com/search?q={q}" target="_blank" rel="noopener">Lire les avis</a></div>'''
    vl = "".join(f"<li>{e(x)}</li>" for x in (d.get("villes") or [d["ville"]])[:14])
    lieu = " ".join(x for x in [e(d.get("adresse") or ""), e(d.get("cp") or ""), ville] if x)
    objets = "".join(f'<label><input type="radio" name="objet" value="{x}"{" checked" if i == 0 else ""}><span>{x}</span></label>'
                     for i, x in enumerate(["Création", "Entretien", "Taille", "Gazon", "Clôture", "Autre"]))

    corps = f'''{hero}
<section class="sec" id="services"><div class="w"><div class="sh rv"><p class="ey">{BRINDILLE}Le plan du jardin</p><h2>Cinq savoir-faire, <em>un seul jardinier.</em></h2>
<p>De la création complète à la taille d'une haie : chaque repère du plan correspond à ce qu'on peut faire pour vous.</p></div>
<div class="pl"><div class="rv">{PLAN}</div><ol class="lg rv">{lg}</ol></div></div></section>
<section class="sec sa" id="saisons"><div class="w"><div class="sh rv"><p class="ey">{BRINDILLE}Au fil de l'année</p><h2>Chaque saison <em>a son travail.</em></h2>
<p>Un jardin se prépare, se plante, se taille et se repose. On passe au bon moment.</p></div><div class="ss">{ss}</div></div></section>
<section class="im" aria-label="Illustration">{img(1, 2000)}<div class="cap rv"><p class="ey">{BRINDILLE}Sur mesure</p><h2 style="margin-top:10px">Un jardin, ça se dessine, <em>puis ça s'entretient.</em></h2>
<p>Dites-nous comment vous vivez dehors : on adapte le jardin à votre temps et à votre budget.</p></div></section>
<section class="sec" id="methode"><div class="w">{av}<div class="sh rv" style="margin-top:{"60px" if av else "0"}"><p class="ey">{BRINDILLE}Comment ça se passe</p><h2>Simple, <em>du premier pas au dernier coup de râteau.</em></h2></div><ol class="et">{et}</ol></div></section>
<section class="sec zn" id="zone"><div class="w gr"><div class="rv"><p class="ey">{BRINDILLE}Zone d'intervention</p><h2 class="h2">{ville} et <em>{int(d.get("rayon") or 25)} km</em> autour.</h2></div>
<div class="rv"><ul class="vl">{vl}</ul><p style="margin:18px 0 0"><a href="{e(d["maps"])}" target="_blank" rel="noopener">Voir sur la carte</a></p></div></div></section>
<section class="sec" id="devis"><div class="w ct"><div class="rv"><p class="ey">{BRINDILLE}Contact</p><h2 class="h2">Parlez-nous <em>de votre jardin.</em></h2>
<p style="color:var(--mute);max-width:42ch">Un appel suffit. Ou laissez trois lignes : la demande part par SMS et on vous rappelle.</p>
<dl><dt>Téléphone</dt><dd><a class="t" href="tel:{tel}">{tela}</a></dd><dt>Horaires</dt><dd>{_horaires(d)}</dd>
<dt>Basé à</dt><dd>{lieu}<small><a href="{e(d["maps"])}" target="_blank" rel="noopener">Voir sur la carte</a></small></dd></dl></div>
<form id="demande" class="frm rv" novalidate><h3>Devis jardin</h3><p class="sub">Gratuit pour vous de demander, on vous rappelle.</p>
<fieldset><legend>Votre besoin</legend><div class="ch">{objets}</div></fieldset>
<div class="two"><div class="f"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div class="f"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>
<div class="f"><label for="msg">Votre jardin</label><textarea id="msg" name="msg" placeholder="Ex. : haie de 20 m à tailler, pelouse à reprendre…"></textarea></div>
<p data-err role="alert"></p><button class="btn" type="submit">Envoyer par SMS</button></form></div></section>'''

    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in p.items()) + "}" + CSS
    titre = f'{d["nom"]} — Paysagiste à {d["ville"]} · Création, entretien, taille, gazon'
    desc = f'{d["nom"]}, paysagiste à {d["ville"]} : création de jardin, entretien, taille, gazon, clôtures. Appelez le {d["tel_aff"]}.'
    return f'''{tete(titre, desc, POLICES, css)}
<body>
<header class="hd"><div class="w"><a class="logo" href="#top" id="top">{BRINDILLE}<span>{nom}</span></a>
<nav class="nav" aria-label="Sections"><a href="#services">Services</a><a href="#saisons">Saisons</a><a href="#methode">Méthode</a><a href="#zone">Zone</a></nav>
<a class="btn" href="#devis">Devis</a></div></header>
<main>{corps}</main>
<footer class="ft">{_tabs()}<div class="w"><p class="nm">{nom}</p><p>Paysagiste à {ville} : création, entretien, taille, gazon, clôtures. · <a href="tel:{tel}">{tela}</a></p>
<p>{e(MENTION)} © <span id="yr">2026</span></p></div></footer>
<nav class="mbar" aria-label="Actions rapides"><a href="tel:{tel}">{TEL}Appeler</a><a href="#devis">Devis jardin</a></nav>
{script_sms(d["tel"], d["nom"])}{REVEAL_JS}
</body></html>'''
