"""Carreleur — direction « Calepinage ».

Blanc et terrazzo, joints fins, accents vert d'eau et terracotta. Syne + Inter.
La page est posée sur un calepinage : chaque section est une grille de carreaux séparés par un joint
visible ; types de pose en motifs CSS (droite, damier, chevrons, tomettes hexagonales, décalée, terrazzo).
Variantes : 0 blanc / vert d'eau (hero en carreaux : titre 2×2, photo 2×2, motifs), 1 terracotta
(photo calepinée | titre, frise de motifs), 2 anthracite (titre géant sur tomettes, rangée de trois carreaux).
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Inter:wght@400;500;600&family=Syne:wght@600;700;800"

PAL = [
    dict(bg="#f7f6f2", tile="#ffffff", grout="#d8d4cb", ink="#1b2321", mute="#4c5754", acc="#2a6b60", on="#ffffff",
         a1="#a9d3c9", a2="#c4673f", a3="#efe9df", tz1="#c4673f", tz2="#7fb3a7", tz3="#3a3f3d"),
    dict(bg="#f5eee6", tile="#fffaf5", grout="#e0d0c0", ink="#2a1c16", mute="#5a4a42", acc="#9c4327", on="#ffffff",
         a1="#e7b394", a2="#8fc1b5", a3="#f1e4d6", tz1="#9c4327", tz2="#8fc1b5", tz3="#2a1c16"),
    dict(bg="#1d2321", tile="#262d2a", grout="#38423e", ink="#f2f0ea", mute="#b2bab5", acc="#8fd0c1", on="#10201c",
         a1="#3c6e64", a2="#d9825b", a3="#2f3734", tz1="#d9825b", tz2="#8fd0c1", tz3="#f2f0ea"),
]

H1 = [("La pose", "au millimètre."), ("Votre carreleur", "à {ville}."), ("Sols, murs,", "joints nets.")]

SERVICES = [
    ("Carrelage de sol", "Pose sur chape ou ancien carrelage, ragréage, plinthes assorties."),
    ("Faïence murale", "Crédences, murs de cuisine et de salle d'eau, découpes autour des prises."),
    ("Salle de bain", "Douche à l'italienne, murs, sol et étanchéité sous carrelage."),
    ("Terrasse & extérieur", "Carrelage extérieur, dalles sur plots, escaliers et seuils."),
    ("Dépose & préparation", "Dépose de l'ancien revêtement, ragréage et mise à niveau du support."),
    ("Joints & reprises", "Réfection de joints, remplacement de carreaux cassés, petites réparations."),
]

POSES = [("Droite", "droite"), ("Damier", "damier"), ("Chevrons", "chev"), ("Tomettes", "hex"), ("Décalée", "brick"), ("Terrazzo", "tz")]

ETAPES = [("Vous appelez", "Pièce, surface, envie : on en parle."),
          ("On mesure", "Visite sur place à {ville} et alentour, état du support vérifié."),
          ("Calepinage & devis", "Sens de pose, coupes et prix expliqués avant de commencer."),
          ("Pose & joints", "Chantier propre, joints faits, surface nettoyée.")]

FAQ = [("Pouvez-vous poser sur un ancien carrelage ?", "Souvent oui, si l'ancien est sain et bien collé. On vérifie sur place avant de vous le proposer."),
       ("Dans quelles communes travaillez-vous ?", "À {ville} et dans un rayon d'environ {rayon} km."),
       ("Fournissez-vous le carrelage ?", "On peut poser le carrelage que vous avez choisi ou vous conseiller sur le format et la quantité à prévoir."),
       ("Faites-vous des devis ?", "Oui. Appelez le {tel} ou envoyez votre demande par SMS avec la surface approximative.")]

BESOINS = ["Sol", "Faïence", "Salle de bain", "Terrasse", "Joints", "Autre"]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
LOGO = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><rect x="1" y="1" width="10" height="10" fill="var(--acc)"/><rect x="13" y="1" width="10" height="10" fill="var(--a2)"/><rect x="1" y="13" width="10" height="10" fill="var(--a2)"/><rect x="13" y="13" width="10" height="10" fill="var(--acc)"/></svg>'

CSS = r"""
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 Inter,system-ui,sans-serif;padding-bottom:80px;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}a{color:inherit}h1,h2,h3,p{margin:0}
.S{font-family:Syne,Inter,sans-serif}
.w{width:min(1200px,100% - 32px);margin-inline:auto}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.k{font-size:12.5px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}
/* calepinage : grille + joint */
.bd{display:grid;gap:3px;background:var(--grout);border:3px solid var(--grout)}
.t{background:var(--tile);padding:24px;position:relative;min-width:0}
/* motifs de pose */
.droite{background:linear-gradient(var(--grout) 2px,transparent 2px) 0 0/36px 36px,linear-gradient(90deg,var(--grout) 2px,transparent 2px) 0 0/36px 36px,var(--a3)}
.damier{background:repeating-conic-gradient(var(--a1) 0 25%,var(--tile) 0 50%) 0 0/48px 48px}
.chev{background:linear-gradient(135deg,var(--a2) 25%,transparent 25%) -18px 0/36px 36px,linear-gradient(225deg,var(--a2) 25%,transparent 25%) -18px 0/36px 36px,linear-gradient(315deg,var(--a2) 25%,transparent 25%) 0 0/36px 36px,linear-gradient(45deg,var(--a2) 25%,var(--a3) 25%) 0 0/36px 36px}
.hex{background-color:var(--a2);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='28' height='48.5' viewBox='0 0 28 48.5'%3E%3Cpath d='M14 0l14 8.1v16.2L14 32.4 0 24.3V8.1zM0 40.4l14 8.1M28 40.4l-14 8.1M14 32.4v16.1' fill='none' stroke='%23fff' stroke-opacity='.55' stroke-width='2'/%3E%3C/svg%3E");background-size:28px 48.5px}
.brick{background:linear-gradient(var(--grout) 2px,transparent 2px) 0 0/64px 22px,linear-gradient(90deg,var(--grout) 2px,transparent 2px) 0 0/64px 44px,linear-gradient(90deg,var(--grout) 2px,transparent 2px) 32px 22px/64px 44px,var(--a1)}
.tz{background:radial-gradient(circle at 20% 30%,var(--tz1) 0 3px,transparent 3.5px) 0 0/46px 46px,radial-gradient(circle at 70% 60%,var(--tz2) 0 4px,transparent 4.5px) 0 0/58px 58px,radial-gradient(circle at 40% 80%,var(--tz3) 0 2px,transparent 2.5px) 0 0/31px 31px,radial-gradient(ellipse 5px 3px at 85% 15%,var(--tz1) 0 100%,transparent) 0 0/73px 73px,radial-gradient(circle at 10% 70%,var(--tz2) 0 2px,transparent 2.5px) 0 0/23px 23px,var(--a3)}
/* entête */
.top .w{display:flex;align-items:center;gap:14px;min-height:72px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:Syne,sans-serif;font-weight:700;font-size:18px;min-width:0}
.logo svg{flex:none}.logo span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav{display:none;gap:24px;margin-left:auto;font-size:15px}.nav a{text-decoration:none;color:var(--mute)}.nav a:hover{color:var(--ink)}
.tc{margin-left:auto;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;text-decoration:none;font-weight:600;background:var(--tile);border:3px solid var(--grout);white-space:nowrap}
.tc em{display:none;font-style:normal}
/* boutons */
.b{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 22px;font-weight:600;text-decoration:none;font-size:16px;border:2px solid var(--ink);color:var(--ink);transition:background .2s,color .2s}
.b.a{background:var(--acc);border-color:var(--acc);color:var(--on)}.b.a:hover{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.b.o:hover{background:var(--ink);color:var(--bg)}
.ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
/* hero */
h1{font-family:Syne,sans-serif;font-weight:800;font-size:clamp(2.1rem,9.2vw,5.4rem);line-height:.95;letter-spacing:-.035em}
h1 span{display:block}h1 .a{color:var(--acc)}
.sub{color:var(--mute);max-width:32em;margin-top:18px}
.hgrid{grid-template-columns:repeat(2,minmax(0,1fr));margin:8px 0 0}
.hgrid .tt{grid-column:1/-1;padding:30px 22px}
.hgrid .ph{grid-column:1/-1;padding:0;min-height:260px;overflow:hidden}
.ph img{width:100%;height:100%;object-fit:cover;background:var(--grout)}
.hgrid .sq{aspect-ratio:1;padding:0}
.hgrid .cta{grid-column:1/-1;display:flex;flex-direction:column;justify-content:space-between;gap:16px;background:var(--acc);color:var(--on);text-decoration:none}
.hgrid .cta b{font-family:Syne,sans-serif;font-size:clamp(1.5rem,6.6vw,2.1rem);font-weight:700;white-space:nowrap}
.hgrid .info{grid-column:1/-1}.info{display:flex;flex-direction:column;justify-content:flex-end;gap:6px}
.big{font-family:Syne,sans-serif;font-weight:800;font-size:46px;line-height:1;letter-spacing:-.03em}
.big small{font-size:.42em;color:var(--mute)}
.v1 .hs{display:grid;gap:3px}
.v1 .hs .ph{padding:0;position:relative;min-height:300px}
.v1 .hs .ph::after{content:"";position:absolute;inset:0;background:linear-gradient(var(--grout) 3px,transparent 3px) 0 0/100% 25%,linear-gradient(90deg,var(--grout) 3px,transparent 3px) 0 0/25% 100%;opacity:.9;pointer-events:none}
.v1 .hs .tt{padding:34px 24px}
.frise{grid-template-columns:repeat(3,minmax(0,1fr));margin-top:0;border-top:0}
.frise .t{aspect-ratio:2/1;padding:0;display:flex;align-items:flex-end}
.frise .t span,.poses .t span{background:var(--tile);color:var(--ink);font-size:12px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;padding:4px 8px;margin:8px}
.v2 .band{position:relative;padding:40px 0 34px;margin-bottom:0}
.v2 .band h1{font-size:clamp(2.8rem,12.5vw,6.6rem);color:var(--ink)}
.v2 .band .k{background:var(--bg);width:fit-content;padding:2px 8px;margin-left:-8px}.v2 .band h1 span{width:fit-content;background:var(--bg);padding:0 .12em .04em;margin-left:-.12em}
.v2 .band .hex{position:absolute;inset:0;opacity:.35;z-index:-1}
.v2 .band{isolation:isolate}
.v2 .row3{grid-template-columns:1fr}
.v2 .row3 .ph{padding:0;min-height:260px}
/* sections */
.sec{padding:76px 0}
.sh{display:grid;gap:12px;margin-bottom:34px;max-width:760px}
h2{font-family:Syne,sans-serif;font-weight:700;font-size:clamp(1.9rem,6.6vw,3.4rem);line-height:1.02;letter-spacing:-.03em}
.lead{color:var(--mute);max-width:36em}
/* services : carreaux */
.svc{grid-template-columns:1fr}
.svc .t{text-decoration:none;display:grid;grid-template-columns:auto 1fr;gap:4px 16px;padding:26px 22px;transition:background .25s}
.svc .t i{grid-row:1/3;width:38px;height:38px;display:block;border:2px solid var(--grout)}
.svc h3{font-family:Syne,sans-serif;font-size:21px;font-weight:700;line-height:1.2}
.svc p{color:var(--mute);font-size:16px}
.svc .t:hover{background:var(--a3)}
/* poses */
.poses{grid-template-columns:repeat(2,minmax(0,1fr))}
.poses .t{aspect-ratio:1;padding:0;display:flex;align-items:flex-end;transition:transform .3s}
.poses .t:hover{transform:scale(.97)}
.note-pose{font-size:14px;color:var(--mute);margin-top:12px}
/* étapes */
.st{grid-template-columns:1fr}
.st .t{display:grid;grid-template-columns:64px 1fr;gap:2px 16px;padding:22px}
.st .n{grid-row:1/3;font-family:Syne,sans-serif;font-weight:800;font-size:44px;line-height:1;color:var(--acc)}
.st h3{font-size:19px;font-weight:600}.st p{color:var(--mute);font-size:16px}
.score{display:flex;flex-wrap:wrap;gap:10px 26px;align-items:center}
.score a{font-weight:600;color:var(--acc)}
/* zone */
.zg{grid-template-columns:1fr}
.zg .tz{min-height:120px}
.villes{list-style:none;margin:0;padding:0;columns:2;column-gap:20px;font-size:16px}
.villes li{padding:5px 0;border-bottom:1px solid var(--grout);break-inside:avoid;overflow-wrap:anywhere}
.villes li:first-child{font-weight:700;color:var(--acc)}
/* faq */
.faq{grid-template-columns:1fr}
.faq details.t{padding:0}
.faq summary{cursor:pointer;list-style:none;padding:20px 52px 20px 22px;font-weight:600;font-size:18px;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"";position:absolute;right:20px;top:24px;width:16px;height:16px;background:var(--a1);transition:transform .3s}
.faq details[open] summary::after{transform:rotate(45deg);background:var(--a2)}
.faq details p{padding:0 22px 22px;color:var(--mute)}
/* contact */
.cg{grid-template-columns:1fr}
.cg .t{padding:30px 22px}
.tel{display:block;font-family:Syne,sans-serif;font-weight:700;font-size:clamp(1.5rem,6.6vw,2.3rem);letter-spacing:-.02em;text-decoration:none;margin:18px 0;white-space:nowrap;color:var(--acc)}
dl{margin:22px 0 0}dl div{display:grid;grid-template-columns:96px 1fr;gap:10px;padding:10px 0;border-top:1px solid var(--grout)}
dt{color:var(--mute);font-size:14px;font-weight:600}dd{margin:0;overflow-wrap:anywhere}
form{display:grid;gap:16px}
label,legend{display:block;font-weight:600;font-size:15px;margin-bottom:6px}
input,textarea{width:100%;font:inherit;color:inherit;background:var(--bg);border:2px solid var(--grout);padding:12px 14px;min-height:50px}
textarea{min-height:104px;resize:vertical}
input:focus,textarea:focus{outline:none;border-color:var(--acc)}
fieldset{border:0;margin:0;padding:0}
.chips{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3px;background:var(--grout);border:3px solid var(--grout)}
.chips label{margin:0;font-weight:500}
.chips input{position:absolute;opacity:0;width:1px;height:1px}
.chips span{display:flex;align-items:center;justify-content:center;text-align:center;min-height:46px;padding:4px;background:var(--tile);cursor:pointer;font-size:14.5px;line-height:1.2}
.chips input:checked+span{background:var(--acc);color:var(--on)}
.chips input:focus-visible+span{outline:3px solid var(--ink);outline-offset:-3px}
.err{color:var(--a2);font-weight:600;min-height:1em}
.v0 .err,.v1 .err{color:#9c3b1f}
.small{font-size:14px;color:var(--mute)}
footer{padding:20px 0 30px;color:var(--mute);font-size:15px}
footer .bd{grid-template-columns:1fr}footer b{color:var(--ink);font-family:Syne,sans-serif}
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:1fr 1fr;gap:3px;background:var(--grout);border-top:3px solid var(--grout);padding-bottom:env(safe-area-inset-bottom)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:62px;text-decoration:none;font-weight:600;background:var(--tile)}
.mbar a:first-child{background:var(--acc);color:var(--on)}
.rv{opacity:0;transform:scale(.985);transition:opacity .6s,transform .6s}.rv.in{opacity:1;transform:none}
@media (min-width:760px){
 .tc em{display:inline}
 .hgrid{grid-template-columns:repeat(4,minmax(0,1fr))}
 .hgrid .tt{grid-column:span 2;grid-row:span 2;display:flex;flex-direction:column;justify-content:flex-end;padding:40px}
 .hgrid .ph{grid-column:span 2;grid-row:span 2;min-height:0}
 .hgrid .cta,.hgrid .info{grid-column:span 1;padding:24px;aspect-ratio:1}.hgrid .cta b{font-size:clamp(1.1rem,2vw,1.6rem)}
 .svc{grid-template-columns:1fr 1fr}
 .poses{grid-template-columns:repeat(3,minmax(0,1fr))}
 .st{grid-template-columns:1fr 1fr}
 .zg{grid-template-columns:1fr 1fr}.zg .tz{min-height:0}
 .villes{columns:3}
 .faq{grid-template-columns:1fr 1fr;align-items:start}
 .cg{grid-template-columns:1fr 1.1fr}.cg .t{padding:40px}
 .v1 .hs{grid-template-columns:1.1fr 1fr}
 .v1 .hs .tt h1{font-size:clamp(2.4rem,4.2vw,4.1rem)}.v1 .hs .tt{display:flex;flex-direction:column;justify-content:center;padding:48px 44px}
 .frise{grid-template-columns:repeat(6,minmax(0,1fr))}.frise .t{aspect-ratio:1}
 .v2 .row3{grid-template-columns:1.2fr 1fr 1fr}
 footer .bd{grid-template-columns:1fr 2fr auto}
}
@media (min-width:1000px){
 .nav{display:flex}.tc{margin-left:20px}
 .poses{grid-template-columns:repeat(6,minmax(0,1fr))}
 .svc{grid-template-columns:repeat(3,1fr)}
 .st{grid-template-columns:repeat(4,1fr)}.st .t{grid-template-columns:1fr;padding:28px}.st .n{grid-row:auto;margin-bottom:14px}
 .hgrid .tt h1{font-size:clamp(2.6rem,4.3vw,4.2rem)}
 body{padding-bottom:0}.mbar{display:none}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""


def page(d):
    v = d.get("v", 0) % 3
    P = PAL[v]
    nom, ville, cp = d["nom"], d["ville"], (d.get("cp") or "").strip()
    tel, tela = d["tel"], d["tel_aff"]
    rayon = d.get("rayon", 25)
    lieu = f"{ville} {cp}".strip()

    def F(t):
        return e(t.replace("{ville}", ville).replace("{rayon}", str(rayon)).replace("{nom}", nom).replace("{tel}", tela)).replace(" ?", " ?").replace(" :", " :")

    ph = d.get("photos") or [["", "Sol carrelé"]]
    p0, p1 = ph[0], ph[1 % len(ph)]
    root = ":root{" + ";".join(f"--{k}:{val}" for k, val in P.items()) + "}"
    note, avis = d.get("note"), d.get("avis", 0)
    horaires = e(d["horaires"]) if d.get("horaires") else "Horaires à confirmer — appelez-nous"
    gq = e(d.get("maps", "#"))

    h = H1[v]
    titre = f'<h1><span>{F(h[0])}</span><span class="a">{F(h[1])}</span></h1>'
    kick = f'<p class="k" style="margin-bottom:18px">Carreleur · {e(lieu)}</p>'
    sub = (f'<p class="sub">Carrelage de sol, faïence, salle de bain et terrasse, posés avec des coupes nettes et des joints réguliers, '
           f'à {e(ville)} et dans un rayon de {rayon} km.</p>')
    ctas = (f'<div class="ctas"><a class="b a" href="tel:{tel}">{TEL}Appeler</a><a class="b o" href="#contact">Demander un devis</a></div>')
    img = lambda p, w, hh: f'<img src="{photo(p[0], w)}" alt="{e(p[1])}" width="{w}" height="{hh}"'
    if note:
        info = (f'<div class="t info"><p class="big">{e(note)}<small>/5</small></p><p class="k">{avis} avis Google</p></div>')
    else:
        info = (f'<div class="t info"><p class="k">Zone</p><p class="big" style="font-size:34px">{rayon} km</p><p class="small">autour de {e(ville)}</p></div>')

    if v == 0:
        hero = (f'<section class="hero"><div class="w"><div class="bd hgrid rv">'
                f'<div class="t tt">{kick}{titre}{sub}{ctas}</div>'
                f'<div class="t ph">{img(p0, 1000, 1000)} fetchpriority="high"></div>'
                f'<div class="t sq damier" aria-hidden="true"></div><div class="t sq tz" aria-hidden="true"></div>'
                f'<a class="t cta" href="tel:{tel}"><span class="k" style="color:inherit">Appel direct</span><b>{e(tela)}</b></a>'
                f'{info}</div></div></section>')
    elif v == 1:
        fr = (f'<div class="t damier"></div><div class="t" style="align-items:center;padding:16px"><p class="k" style="color:var(--ink)">Sols<br>&amp; murs</p></div>'
              f'<div class="t chev"></div><div class="t hex"></div><div class="t" style="align-items:center;padding:16px"><p class="k" style="color:var(--ink)">Salle de bain<br>&amp; terrasse</p></div><div class="t tz"></div>')
        hero = (f'<section class="hero"><div class="w"><div class="bd rv" style="gap:0;border:0"><div class="hs bd">'
                f'<div class="t ph">{img(p0, 1200, 1000)} fetchpriority="high" style="position:absolute;inset:0"></div>'
                f'<div class="t tt">{kick}{titre}{sub}{ctas}</div></div>'
                f'<div class="bd frise" aria-hidden="true">{fr}</div></div></div></section>')
    else:
        hero = (f'<section class="hero"><div class="band"><div class="hex" aria-hidden="true"></div><div class="w">{kick}{titre}</div></div>'
                f'<div class="w"><div class="bd row3 rv"><div class="t ph">{img(p0, 1000, 700)} fetchpriority="high"></div>'
                f'<div class="t" style="padding:30px 26px">{sub}{ctas}</div>{info}</div></div></section>')

    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in [("services", "Travaux"), ("poses", "Poses"), ("zone", "Zone"), ("contact", "Devis")])
    top = (f'<header class="top"><div class="w"><a class="logo" href="#">{LOGO}<span>{e(nom)}</span></a>'
           f'<nav class="nav" aria-label="Sections">{nav}</nav>'
           f'<a class="tc" href="tel:{tel}" aria-label="Appeler le {e(tela)}">{TEL}<em>{e(tela)}</em></a></div></header>')

    motifs = ["damier", "chev", "hex", "brick", "tz", "droite"]
    sv = "".join(f'<a class="t" href="#contact"><i class="{motifs[i]}" aria-hidden="true"></i><h3>{e(a)}</h3><p>{e(b)}</p></a>'
                 for i, (a, b) in enumerate(SERVICES))
    services = (f'<section class="sec" id="services"><div class="w"><div class="sh"><p class="k rv">Travaux</p>'
                f'<h2 class="rv">Du support au dernier joint.</h2>'
                f'<p class="lead rv">Un beau carrelage commence par un support plan. On prépare, on calepine, on pose et on jointoie, '
                f'chez les particuliers comme chez les professionnels.</p></div><div class="bd svc rv">{sv}</div></div></section>')

    ps = "".join(f'<div class="t {c}"><span>{n}</span></div>' for n, c in POSES)
    poses = (f'<section class="sec" id="poses" style="padding-top:0"><div class="w"><div class="sh"><p class="k rv">Types de pose</p>'
             f'<h2 class="rv">Droite, décalée, en chevrons…</h2>'
             f'<p class="lead rv">Le sens de pose change tout le rendu d\'une pièce. On en parle ensemble avant de commencer.</p></div>'
             f'<div class="bd poses rv" role="img" aria-label="Motifs de pose : droite, damier, chevrons, tomettes, décalée, terrazzo">{ps}</div>'
             f'<p class="note-pose">Motifs dessinés pour illustrer les types de pose.</p></div></section>')

    stp = "".join(f'<div class="t"><span class="n">{i + 1}</span><h3>{e(a)}</h3><p>{F(b)}</p></div>' for i, (a, b) in enumerate(ETAPES))
    score = ""
    if note:
        score = (f'<div class="bd rv" style="margin-top:24px"><div class="t score"><p class="big">{e(note)}<small>/5</small></p>'
                 f'<p>Note moyenne sur <b>{avis} avis</b> publics Google. <a href="{gq}" target="_blank" rel="noopener">Voir les avis ↗</a></p></div></div>')
    etapes = (f'<section class="sec" style="padding-top:0"><div class="w"><div class="sh"><p class="k rv">Déroulé</p>'
              f'<h2 class="rv">Quatre étapes, posées dans l\'ordre.</h2></div><div class="bd st rv">{stp}</div>{score}</div></section>')

    vs = d.get("villes") or [ville]
    vl = "".join(f"<li>{e(n)}</li>" for n in vs)
    zone = (f'<section class="sec" id="zone" style="padding-top:0"><div class="w"><div class="bd zg rv">'
            f'<div class="t" style="padding:34px 26px"><p class="k">Zone d\'intervention</p><h2 style="margin:12px 0 14px">{e(ville)} et {rayon} km autour.</h2>'
            f'<p class="lead" style="margin-bottom:22px">Basé à {e(ville)}, {e(nom)} intervient dans les communes voisines.</p>'
            f'<ul class="villes">{vl}</ul></div><div class="t tz" aria-hidden="true"></div></div></div></section>')

    fq = "".join(f'<details class="t"><summary>{F(a)}</summary><p>{F(b)}</p></details>' for a, b in FAQ)
    faq = (f'<section class="sec" style="padding-top:0"><div class="w"><div class="sh"><p class="k rv">Questions</p>'
           f'<h2 class="rv">Avant de choisir votre carrelage.</h2></div><div class="bd faq rv">{fq}</div></div></section>')

    chips = "".join(f'<label><input type="radio" name="objet" value="{e(b)}"{" checked" if i == 0 else ""}><span>{e(b)}</span></label>'
                    for i, b in enumerate(BESOINS))
    adr = e(d["adresse"]) if d.get("adresse") else e(lieu)
    contact = (f'<section class="sec" id="contact" style="padding-top:0"><div class="w"><div class="bd cg rv"><div class="t">'
               f'<p class="k">Devis</p><h2 style="margin-top:12px">Une pièce à carreler ?</h2>'
               f'<a class="tel" href="tel:{tel}">{e(tela)}</a>'
               f'<p class="lead">Appelez ou envoyez votre demande par SMS en 30 secondes, avec la pièce et la surface approximative.</p>'
               f'<dl><div><dt>Horaires</dt><dd>{horaires}</dd></div><div><dt>Secteur</dt><dd>{adr} · {rayon} km</dd></div>'
               f'<div><dt>Accès</dt><dd><a href="{gq}" target="_blank" rel="noopener">Voir sur Google Maps ↗</a></dd></div></dl></div>'
               f'<div class="t"><form id="demande" novalidate><p class="k">Demande de devis</p>'
               f'<div><label for="f-nom">Votre nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>'
               f'<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div>'
               f'<fieldset><legend>Travaux</legend><div class="chips">{chips}</div></fieldset>'
               f'<div><label for="f-msg">Pièce, surface, format</label><textarea id="f-msg" name="msg" placeholder="Ex. : salle de bain d\'environ 6 m², sol et murs…"></textarea></div>'
               f'<p class="err" data-err role="alert"></p>'
               f'<button class="b a" type="submit" style="cursor:pointer;font:inherit;font-weight:600">Envoyer par SMS</button>'
               f'<p class="small">Le bouton ouvre votre application SMS avec la demande pré-remplie.</p></form></div></div></div></section>')

    foot = (f'<footer><div class="w"><div class="bd"><div class="t"><b>{e(nom)}</b><br>Carreleur à {e(lieu)}</div>'
            f'<div class="t">{e(MENTION)}</div><div class="t">© <span id="yr"></span></div></div></div></footer>')
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a href="tel:{tel}">{TEL}Appeler</a><a href="#contact">Devis carrelage</a></nav>')
    head = tete(f"{nom} — Carreleur à {ville}",
                f"{nom}, carreleur à {ville} : carrelage de sol, faïence, salle de bain, terrasse, joints et rénovation.",
                POLICES, root + CSS)
    return (f'{head}<body class="v{v}">{top}<main>{hero}{services}{poses}{etapes}{zone}{faq}{contact}</main>{foot}{mbar}'
            f'{script_sms(tel, nom)}{REVEAL_JS}</body></html>')
