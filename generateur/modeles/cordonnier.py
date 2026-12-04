"""Cordonnier — « Atelier cuir ».

Cuir fauve, crème, bleu nuit, coutures pointillées (bordures dashed) en motif. Abril Fatface + Karla.
Horaires très visibles (plaque émaillée / étiquette / bandeau), services en pièces de cuir cousues,
ticket de dépôt perforé en guise de formulaire. Commerce de proximité, chaleureux.
v0 : store rayé + enseigne et plaque des horaires · v1 : crème, photo cousue et étiquette
suspendue · v2 : hero en cuir fauve surpiqué, bandeau d'horaires bleu nuit.
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Abril+Fatface&family=Karla:wght@400;500;700"

PALETTES = [
    # fond crème, carte, encre, secondaire, fauve (bouton/aplat), bleu nuit, clair sur foncé
    dict(bg="#f5ecdc", card="#fcf6ea", ink="#1b2233", mute="#594f46", fau="#94501f", navy="#1b2540", lt="#f0c98f"),
    dict(bg="#efe5d3", card="#faf3e6", ink="#22202a", mute="#5a4e44", fau="#87471b", navy="#22304b", lt="#ebbd7f"),
    dict(bg="#f3e7d3", card="#fbf4e8", ink="#2a1e16", mute="#5d4b3d", fau="#7a3f18", navy="#1d2944", lt="#f2cf99"),
]

TITRES = [
    ("Vos chaussures", "ont encore", "du chemin."),
    ("Réparer", "plutôt que", "jeter."),
    ("Le cordonnier", "de {ville},", "tout près."),
]

SERVICES = [
    ("Talons", "Patins et talons remplacés, du bottier au talon de ville.",
     '<path d="M14 10h30c2 10-2 20-12 26l-4 18h-10l2-22c-4-6-6-14-6-22z"/><path d="M18 54h10"/>'),
    ("Semelles", "Ressemelage, semelles usées ou décollées, recollage.",
     '<path d="M30 6c10 0 14 10 12 22-2 10-4 14-4 22 0 6-4 8-8 8s-8-2-8-8c0-8-2-12-4-22C16 16 20 6 30 6z"/><path d="M22 36h16" stroke-dasharray="2 3"/>'),
    ("Clés", "Reproduction de clés : passez avec votre clé.",
     '<circle cx="18" cy="20" r="11"/><circle cx="18" cy="20" r="4"/><path d="M27 26l24 24M42 41l-5 5M48 47l-5 5"/>'),
    ("Cuir", "Sacs, ceintures, fermetures, coutures : on regarde ce qui est possible.",
     '<path d="M10 24h40l-4 30H14z"/><path d="M22 24v-6a8 8 0 0 1 16 0v6"/><path d="M14 32h32" stroke-dasharray="2 3"/>'),
    ("Entretien", "Cirage, nourrissage du cuir, conseils pour faire durer.",
     '<rect x="8" y="30" width="44" height="12" rx="3"/><path d="M12 42v8M18 42v8M24 42v8M30 42v8M36 42v8M42 42v8M48 42v8"/><path d="M20 30v-8h20v8"/>'),
]

ETAPES = [("Vous déposez", "Passez à la boutique avec la paire, le sac ou la clé."),
          ("On regarde", "On vous dit ce qui est possible et dans quel délai."),
          ("Vous récupérez", "Vous repassez au moment convenu, c'est prêt.")]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
HOR = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
PIN = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>'

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 Karla,system-ui,sans-serif;overflow-x:hidden}
img{display:block;max-width:100%}
a{color:inherit}
h1,h2,h3{font-family:"Abril Fatface",Georgia,serif;font-weight:400;line-height:1.02;margin:0;letter-spacing:.005em}
h1 em,h2 em{font-style:italic;color:var(--fau)}
:focus-visible{outline:2px solid var(--fau);outline-offset:3px}
.w{max-width:1240px;margin:0 auto;padding:0 20px}
.ey{font:700 12px/1.3 Karla,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--fau);margin:0}
.ph{overflow:hidden;background:var(--lt);position:relative}
.ph img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.ph:hover img{transform:scale(1.04)}
.cuir{background-color:var(--fau);background-image:radial-gradient(rgba(0,0,0,.09) 1px,transparent 1.4px),radial-gradient(rgba(255,255,255,.05) 1px,transparent 1.4px);background-size:7px 7px,11px 11px;background-position:0 0,3px 5px;color:var(--card)}
.pique{position:relative}
.pique::after{content:"";position:absolute;inset:8px;border:2px dashed color-mix(in srgb,var(--lt) 75%,transparent);border-radius:inherit;pointer-events:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 24px;background:var(--fau);color:#fff;text-decoration:none;font:700 15px/1 Karla,sans-serif;letter-spacing:.02em;border:2px solid var(--fau);border-radius:10px;box-shadow:inset 0 0 0 3px var(--fau),inset 0 0 0 4.5px color-mix(in srgb,#fff 55%,transparent);transition:transform .2s,box-shadow .2s;white-space:nowrap}
.btn:hover{transform:translateY(-2px)}
.btn.l{background:transparent;color:inherit;border-color:currentColor;box-shadow:none}
.acts{display:flex;flex-wrap:wrap;gap:10px}
.h1t{font-size:clamp(46px,10vw,100px);line-height:1}
.h1t span{display:block}
.h1t{overflow-wrap:break-word;hyphens:manual}
.lead{font-size:18px;max-width:40ch;margin:20px 0 26px}
.nt{display:inline-flex;align-items:center;gap:8px;font-size:14px;margin:20px 0 0}
.nt b{font:400 22px/1 "Abril Fatface",serif}
/* en-tête */
.hd{position:sticky;top:0;z-index:20;background:var(--navy);color:var(--card)}
.hd .w{display:flex;align-items:center;justify-content:space-between;gap:14px;height:62px}
.logo{font:400 21px/1 "Abril Fatface",serif;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.nav{display:none;gap:26px;font-size:15px}
.nav a{text-decoration:none;border-bottom:2px dashed transparent;padding:3px 0}
.nav a:hover{border-color:var(--lt)}
.hd .btn{min-height:40px;padding:0 16px;font-size:14px;flex:none;background:var(--lt);color:var(--navy);border-color:var(--lt);box-shadow:none}
/* plaque horaires */
.plaque{background:var(--navy);color:var(--card);border-radius:16px;padding:26px 24px;position:relative;box-shadow:0 14px 30px rgba(20,25,45,.25)}
.plaque::before{content:"";position:absolute;inset:7px;border:1.5px solid color-mix(in srgb,var(--lt) 70%,transparent);border-radius:11px;pointer-events:none}
.plaque .ey{color:var(--lt);display:flex;gap:8px;align-items:center}
.plaque p.h{font:400 clamp(22px,2.6vw,28px)/1.25 "Abril Fatface",serif;margin:10px 0 14px}
.plaque a{color:var(--lt);font-weight:700}
.plaque .vis{position:absolute;width:9px;height:9px;border-radius:50%;background:var(--lt);opacity:.8}
/* v0 : store */
.store{height:46px;background:repeating-linear-gradient(90deg,var(--fau) 0 38px,var(--card) 38px 76px);position:relative}
.store::after{content:"";position:absolute;left:0;right:0;bottom:-14px;height:14px;background:radial-gradient(circle at 19px 0,var(--fau) 18px,transparent 19px) 0 0/76px 14px,radial-gradient(circle at 57px 0,var(--card) 18px,transparent 19px) 0 0/76px 14px}
.h0{padding:56px 0 70px}
.h0 .gr{display:grid;gap:34px}
.h0 .ens{display:inline-block;font:700 12px/1 Karla,sans-serif;letter-spacing:.24em;text-transform:uppercase;border:2px solid var(--ink);padding:9px 14px;margin-bottom:22px}
.h0 .side{display:grid;gap:14px}
.h0 .side .ph{aspect-ratio:4/3;border-radius:16px}
/* v1 : étiquette */
.h1x{padding:46px 0 70px}
.h1x .gr{display:grid;gap:40px}
.h1x .cadre{border-radius:24px;padding:12px;background:var(--fau)}
.h1x .cadre .ph{aspect-ratio:4/4.4;border-radius:14px}
.h1x .cadre.pique::after{inset:5px;border-radius:20px}
.h1x .fig{position:relative;padding-top:60px}
.tag{text-decoration:none;position:absolute;right:14px;top:0;width:min(250px,70%);background:var(--card);color:var(--ink);padding:30px 18px 18px;border-radius:6px 6px 14px 14px;clip-path:polygon(18% 0,82% 0,100% 14%,100% 100%,0 100%,0 14%);transform:rotate(3deg);transform-origin:50% 0;box-shadow:0 10px 24px rgba(30,20,10,.2);z-index:2;transition:transform .5s}
.tag:hover{transform:rotate(-1deg)}
.tag::before{content:"";position:absolute;left:50%;top:11px;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 2px var(--fau)}
.tag .ey{display:flex;gap:6px;align-items:center}
.tag p.h{font:400 20px/1.25 "Abril Fatface",serif;margin:8px 0 0}
/* v2 : cuir */
.h2x{padding:22px 0 0}
.h2x .peau{border-radius:22px;padding:44px 24px 34px;overflow:hidden}
.h2x .peau.pique::after{inset:10px;border-radius:16px}
.h2x .gr{display:grid;gap:30px;align-items:center;position:relative;z-index:1}
.h2x .ey,.h2x .h1t em{color:var(--lt)}
.h2x .lead{color:color-mix(in srgb,var(--card) 90%,var(--fau))}
.h2x .btn{background:var(--card);color:var(--fau);border-color:var(--card);box-shadow:none}
.h2x .btn.l{background:transparent;color:var(--card)}
.h2x .h1t{font-size:clamp(44px,7.4vw,86px)}
.h2x .ph{aspect-ratio:1;border-radius:50%;border:3px dashed var(--lt);outline:10px solid color-mix(in srgb,var(--card) 12%,transparent)}
.bh{background:var(--navy);color:var(--card);margin-top:-1px}
.bh .w{display:grid;gap:10px;padding-top:22px;padding-bottom:22px}
.bh .ey{color:var(--lt);display:flex;gap:8px;align-items:center}
.bh p.h{margin:0;font:400 clamp(22px,3vw,30px)/1.2 "Abril Fatface",serif}
.bh a{color:var(--lt);font-weight:700}
/* sections */
.sec{padding:84px 0}
.sh{max-width:740px;margin-bottom:40px}
.sh h2,.h2{font-size:clamp(38px,6vw,64px);margin-top:12px}
.sh p{color:var(--mute);margin:14px 0 0;max-width:50ch}
.coutu{height:0;border-top:2px dashed color-mix(in srgb,var(--fau) 60%,transparent);margin:0}
/* pièces de cuir */
.pcs{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.pc{border-radius:14px;padding:26px 18px 22px;transition:rotate .35s,translate .35s,opacity .8s,transform .8s}
.pc:nth-child(odd){rotate:-1.2deg}
.pc:nth-child(even){rotate:1deg}
.pc:hover{rotate:0deg;translate:0 -6px}
.pc:nth-child(3n+2){background-color:var(--navy);background-image:none}
.pc:last-child{grid-column:1/-1}
.pc svg{width:52px;height:52px;color:var(--lt)}
.pc h3{font-size:26px;margin:12px 0 6px;color:var(--card)}
.pc p{margin:0;font-size:15px;color:color-mix(in srgb,var(--card) 88%,var(--fau))}
/* étapes */
.et{display:grid;gap:18px;padding:0;margin:0}
.et li{list-style:none;display:grid;grid-template-columns:62px 1fr;gap:16px;align-items:start}
.et li b{width:62px;height:62px;border-radius:50%;border:2px dashed var(--fau);display:grid;place-items:center;font:400 26px/1 "Abril Fatface",serif;color:var(--fau)}
.et h3{font-size:24px;margin:6px 0 4px}
.et p{margin:0;color:var(--mute)}
.ga{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ga .ph{aspect-ratio:1;border-radius:14px}
.ga .ph:first-child{grid-column:1/-1;aspect-ratio:16/10}
.duo{display:grid;gap:40px}
/* note */
.av{display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;border:2px dashed color-mix(in srgb,var(--fau) 60%,transparent);border-radius:18px;padding:26px 24px}
.av .big{font:400 clamp(60px,9vw,96px)/.9 "Abril Fatface",serif;margin:0;color:var(--fau)}
.av .big small{font-size:.32em;color:var(--mute)}
.av p{margin:0;max-width:34ch}
/* boutique + ticket */
.bt{display:grid;gap:34px}
.bt dl{margin:22px 0 0}
.bt dt{font:700 12px/1 Karla,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--fau);padding-top:16px}
.bt dd{margin:6px 0 0;padding-bottom:16px;border-bottom:2px dashed color-mix(in srgb,var(--ink) 18%,transparent);font-size:18px}
.bt dd .t{font:400 30px/1.1 "Abril Fatface",serif;text-decoration:none}
.bt dd small{display:block;font-size:14px;margin-top:4px}
.vl{color:var(--mute);margin:18px 0 0}
.tk{background:var(--card);position:relative;padding:28px 22px 26px 34px;box-shadow:0 16px 34px rgba(40,25,10,.14);border-radius:4px}
.tk::before{content:"";position:absolute;left:0;top:0;bottom:0;width:14px;background:radial-gradient(circle at 0 50%,var(--bg) 5px,transparent 5.5px) 0 0/14px 18px}
.tk .top{display:flex;justify-content:space-between;align-items:baseline;gap:10px;border-bottom:2px solid var(--ink);padding-bottom:10px;margin-bottom:18px}
.tk h3{font-size:30px}
.tk .no{font:700 12px/1 Karla,sans-serif;letter-spacing:.16em;color:var(--mute);white-space:nowrap}
.tk .no span{display:inline-block;width:60px;border-bottom:1.5px dashed var(--mute);margin-left:4px}
.f{display:grid;gap:4px;margin-bottom:14px}
.f label{font:700 12px/1.2 Karla,sans-serif;letter-spacing:.14em;text-transform:uppercase}
.f input,.f textarea,.f select{width:100%;font:inherit;font-size:16px;color:var(--ink);background:transparent;border:0;border-bottom:2px dashed color-mix(in srgb,var(--ink) 45%,transparent);padding:10px 2px;border-radius:0}
.f select{background:var(--bg);padding:10px;border:2px dashed color-mix(in srgb,var(--ink) 35%,transparent);border-radius:8px}
.f textarea{min-height:90px;resize:vertical;background:repeating-linear-gradient(180deg,transparent 0 31px,color-mix(in srgb,var(--ink) 18%,transparent) 31px 32px);line-height:32px;border-bottom:0;padding-top:0}
.f input:focus,.f textarea:focus,.f select:focus{outline:2px solid var(--fau);outline-offset:2px}
.two{display:grid;gap:0 16px}
[data-err]{color:#9b2c1c;font-weight:700;min-height:1.2em;margin:0 0 10px}
.tk .btn{width:100%}
.talon{margin:18px -22px -26px -34px;padding:14px 22px 14px 34px;border-top:2px dashed color-mix(in srgb,var(--ink) 35%,transparent);font-size:14px;color:var(--mute);display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
/* pied */
.ft{background:var(--navy);color:var(--card);padding:56px 0 120px;font-size:14px}
.ft .nm{font:400 clamp(32px,6vw,58px)/1 "Abril Fatface",serif;margin:0 0 14px}
.ft p{margin:0 0 8px;color:color-mix(in srgb,var(--card) 80%,var(--navy))}
.ft a{color:var(--lt)}
/* barre mobile */
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:6px;padding:8px 8px calc(8px + env(safe-area-inset-bottom));background:var(--navy);box-shadow:0 -6px 24px rgba(20,25,45,.3)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:6px;min-height:50px;text-decoration:none;font-weight:700;font-size:14px;color:var(--card);border:1.5px dashed color-mix(in srgb,var(--lt) 60%,transparent);border-radius:10px}
.mbar a:first-child{background:var(--fau);border:2px solid var(--fau);color:#fff}
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s,transform .8s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .two{grid-template-columns:1fr 1fr}
 .pcs{grid-template-columns:repeat(3,1fr)}
 .pc:last-child{grid-column:auto}
 .pcs .pc:nth-child(4){grid-column:1/2}
 .bh .w{grid-template-columns:auto 1fr auto;align-items:center;gap:30px}
}
@media (min-width:1000px){
 .w{padding:0 40px}
 .nav{display:flex}
 .h0{padding:80px 0 96px}
 .h0 .gr{grid-template-columns:1.3fr 1fr;gap:60px;align-items:center}
 .h1x{padding:70px 0 96px}
 .h1x .gr{grid-template-columns:1.15fr 1fr;gap:70px;align-items:center}
 .h2x .peau{padding:80px 70px}
 .h2x .gr{grid-template-columns:1.3fr 1fr;gap:60px}
 .pcs{grid-template-columns:repeat(5,1fr)}
 .pcs .pc:nth-child(4){grid-column:auto}
 .duo{grid-template-columns:1fr 1.1fr;gap:70px;align-items:center}
 .bt{grid-template-columns:1fr 1.05fr;gap:70px}
 .tk{padding:40px 40px 34px 52px}
 .talon{margin:22px -40px -34px -52px;padding:16px 40px 16px 52px}
 .mbar{display:none}
 .ft{padding-bottom:60px}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""


def _horaires(d):
    h = (d.get("horaires") or "").strip()
    return e(h) if h else "Horaires à confirmer — appelez-nous"


def page(d):
    v = d.get("v", 0) % 3
    p = PALETTES[v]
    nom, ville, tel, tela = e(d["nom"]), e(d["ville"]), e(d["tel"]), e(d["tel_aff"])
    ph = d.get("photos") or [["", "Atelier de cordonnerie"]]
    hor = _horaires(d)
    lieu = " ".join(x for x in [e(d.get("adresse") or ""), e(d.get("cp") or ""), ville] if x)
    maps = e(d["maps"])

    def img(i, w, cls="", lazy=True):
        x = ph[i % len(ph)]
        lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return f'<div class="ph {cls}"><img src="{e(photo(x[0], w))}" alt="{e(x[1])}"{lz} decoding="async"></div>'

    t = [x.replace("{ville}", d["ville"]) for x in TITRES[v]]
    h1 = f'<h1 class="h1t"><span>{e(t[0])}</span><span><em>{e(t[1])}</em></span><span>{e(t[2])}</span></h1>'
    lead = f'<p class="lead">Cordonnerie à {ville} : talons, semelles, reproduction de clés, travaux sur cuir et entretien. Passez à la boutique ou appelez-nous.</p>'
    acts = f'<div class="acts"><a class="btn" href="tel:{tel}">{TEL}Appeler {tela}</a><a class="btn l" href="{maps}" target="_blank" rel="noopener">{PIN}Itinéraire</a></div>'
    nt = f'<p class="nt"><b>{e(d["note"])}</b>/5 · {int(d.get("avis") or 0)} avis Google</p>' if d.get("note") else ""
    plaque = f'''<div class="plaque" id="horaires"><span class="vis" style="left:16px;top:16px"></span><span class="vis" style="right:16px;top:16px"></span>
<p class="ey">{HOR}Horaires d'ouverture</p><p class="h">{hor}</p><p style="margin:0;font-size:15px">{lieu} · <a href="{maps}" target="_blank" rel="noopener">Itinéraire</a></p></div>'''

    if v == 0:
        hero = f'''<div class="store" aria-hidden="true"></div><section class="h0"><div class="w gr"><div><p class="ens">Cordonnerie · {ville}</p>{h1}{lead}{acts}{nt}</div>
<div class="side">{img(0, 1100, "", False)}{plaque}</div></div></section>'''
    elif v == 1:
        hero = f'''<section class="h1x"><div class="w gr"><div><p class="ey">Cordonnier · {ville}</p><div style="height:18px"></div>{h1}{lead}{acts}{nt}</div>
<div class="fig"><a class="tag" href="#boutique" id="horaires"><span class="ey">{HOR}Ouvert</span><p class="h">{hor}</p></a>
<div class="cadre pique">{img(0, 1100, "", False)}</div></div></div></section>'''
    else:
        hero = f'''<section class="h2x"><div class="w"><div class="peau cuir pique"><div class="gr"><div><p class="ey">Cordonnerie · {ville}</p><div style="height:18px"></div>{h1}{lead}{acts}{nt}</div>
{img(0, 1000, "", False)}</div></div></div><div class="bh" id="horaires" style="margin-top:22px"><div class="w"><p class="ey">{HOR}Horaires</p><p class="h">{hor}</p>
<p style="margin:0"><a href="tel:{tel}">{tela}</a></p></div></div></section>'''

    pcs = "".join(f'<article class="pc cuir pique rv"><svg viewBox="0 0 60 60" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{s}</svg><h3>{a}</h3><p>{b}</p></article>'
                  for a, b, s in SERVICES)
    et = "".join(f'<li><b>{i + 1}</b><div><h3>{a}</h3><p>{b}</p></div></li>' for i, (a, b) in enumerate(ETAPES))
    av = ""
    if d.get("note"):
        q = e(f'{d["nom"]} {d["ville"]} avis')
        av = f'''<section style="padding-bottom:84px"><div class="w"><div class="av rv"><p class="big">{e(d["note"])}<small> /5</small></p><p>Note moyenne sur Google, calculée sur {int(d.get("avis") or 0)} avis publics.</p>
<a class="btn l" href="https://www.google.com/search?q={q}" target="_blank" rel="noopener">Lire les avis</a></div></div></section>'''
    voisins = ", ".join(e(x) for x in (d.get("villes") or [])[1:7])
    vl = f'<p class="vl">Pratique aussi depuis {voisins}.</p>' if voisins else ""
    objets = "".join(f'<option>{x}</option>' for x in ["Talons", "Semelles", "Clés", "Cuir (sac, ceinture…)", "Entretien", "Autre"])

    corps = f'''{hero}
<section class="sec" id="services"><div class="w"><div class="sh rv"><p class="ey">L'atelier</p><h2>Ce qu'on <em>remet en état.</em></h2>
<p>Chaussures, maroquinerie, clés : apportez-nous l'objet, on vous dit ce qui est possible.</p></div><div class="pcs">{pcs}</div></div></section>
<section class="sec" style="padding-top:0"><div class="w duo"><div class="ga rv">{img(1, 1100)}{img(2, 600)}{img(3, 600)}</div>
<div class="rv"><p class="ey">Comment ça marche</p><h2 class="h2" style="margin-bottom:30px">Sans rendez-vous, <em>comme avant.</em></h2><ol class="et">{et}</ol></div></div></section>
{av}
<hr class="coutu">
<section class="sec" id="boutique"><div class="w bt"><div class="rv"><p class="ey">La boutique</p><h2 class="h2">Passez <em>nous voir.</em></h2>
<p style="color:var(--mute);max-width:42ch">Une question sur une réparation ? Appelez, ou remplissez le ticket : votre demande part par SMS.</p>
<dl><dt>Téléphone</dt><dd><a class="t" href="tel:{tel}">{tela}</a></dd><dt>Horaires</dt><dd>{hor}</dd>
<dt>Adresse</dt><dd>{lieu}<small><a href="{maps}" target="_blank" rel="noopener">Itinéraire jusqu'à la boutique</a></small></dd></dl>{vl}</div>
<form id="demande" class="tk rv" novalidate><div class="top"><h3>Ticket de dépôt</h3><span class="no" aria-hidden="true">N°<span></span></span></div>
<div class="two"><div class="f"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div class="f"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>
<div class="f"><label for="objet">Réparation</label><select id="objet" name="objet">{objets}</select></div>
<div class="f"><label for="msg">Détails</label><textarea id="msg" name="msg" placeholder="Ex. : bottines, talons usés, pour quand ?"></textarea></div>
<p data-err role="alert"></p><button class="btn" type="submit">Envoyer par SMS</button>
<p class="talon"><span>Talon à conserver</span><span>{tela}</span></p></form></div></section>'''

    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in p.items()) + "}" + CSS
    titre = f'{d["nom"]} — Cordonnier à {d["ville"]} · Talons, semelles, clés, cuir'
    desc = f'{d["nom"]}, cordonnerie à {d["ville"]} : talons, semelles, reproduction de clés, cuir, entretien. Appelez le {d["tel_aff"]}.'
    return f'''{tete(titre, desc, POLICES, css)}
<body>
<header class="hd"><div class="w"><a class="logo" href="#top" id="top">{nom}</a>
<nav class="nav" aria-label="Sections"><a href="#services">L'atelier</a><a href="#horaires">Horaires</a><a href="#boutique">Boutique</a></nav>
<a class="btn" href="tel:{tel}">Appeler</a></div></header>
<main>{corps}</main>
<footer class="ft"><div class="w"><p class="nm">{nom}</p><p>Cordonnerie à {ville} : talons, semelles, clés, cuir, entretien. · <a href="tel:{tel}">{tela}</a></p>
<p>{e(MENTION)} © <span id="yr">2026</span></p></div></footer>
<nav class="mbar" aria-label="Actions rapides"><a href="tel:{tel}">{TEL}Appeler</a><a href="#horaires">{HOR}Horaires</a><a href="{maps}" target="_blank" rel="noopener">{PIN}Y aller</a></nav>
{script_sms(d["tel"], d["nom"])}{REVEAL_JS}
</body></html>'''
