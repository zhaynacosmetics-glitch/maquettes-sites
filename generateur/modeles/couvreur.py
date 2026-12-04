"""Couvreur — direction « Ligne de faîtage ».

Ardoise bleu-gris, zinc, tuile rouge en accent. Unbounded (titres larges) + Public Sans.
Sections découpées en pente comme des pans de toit, services en rangées de tuiles qui se chevauchent,
bloc « Urgence fuite ».
Variantes : 0 ardoise (texte | photo haute en pignon), 1 zinc clair (titre pleine largeur + photo
en pan incliné), 2 nuit d'orage (photo plein cadre, faîtage tracé, bandeau urgence).
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Public+Sans:wght@400;500;600;700&family=Unbounded:wght@500;700;800"

PAL = [
    # ardoise / tuile
    dict(bg="#1d2830", bg2="#25323b", ink="#eef1f2", mute="#aab7bf", line="rgba(238,241,242,.16)",
         acc="#b8462a", acc2="#ee8a66", on="#ffffff", zinc="#e8ecee", zink="#1d2830", zmute="#4a5861", zacc="#a83c22", tile1="#2e3c46", tile2="#36464f"),
    # zinc clair / ardoise / tuile
    dict(bg="#e7ebed", bg2="#d9dfe2", ink="#18232b", mute="#46545d", line="rgba(24,35,43,.16)",
         acc="#a83c22", acc2="#a83c22", on="#ffffff", zinc="#1d2830", zink="#eef1f2", zmute="#aab7bf", zacc="#ee8a66", tile1="#f4f6f7", tile2="#ffffff"),
    # nuit d'orage / tuile vive
    dict(bg="#131a20", bg2="#1b242b", ink="#f1f3f4", mute="#a3afb7", line="rgba(241,243,244,.15)",
         acc="#c4532c", acc2="#f09a74", on="#ffffff", zinc="#dfe5e8", zink="#131a20", zmute="#46535c", zacc="#a8401f", tile1="#232e36", tile2="#2b3740"),
]

H1 = [("Un toit sain,", "une maison", "au sec."),
      ("Votre couvreur", "à {ville}.", ""),
      ("Tuiles, ardoises,", "zinc : on veille", "sur votre toit.")]

SERVICES = [
    ("Réparation de toiture", "Tuiles cassées ou glissées, faîtage, recherche et réparation de fuites."),
    ("Rénovation de couverture", "Dépose et repose de la couverture, liteaux, écran sous toiture."),
    ("Zinguerie", "Gouttières, chéneaux, descentes, solins et abergements."),
    ("Démoussage & nettoyage", "Nettoyage de la toiture, démoussage et traitement."),
    ("Fenêtres de toit", "Pose et remplacement de fenêtres de toit, raccords étanches."),
    ("Charpente & isolation", "Reprise de pièces de charpente, isolation sous toiture."),
]

FUITE = [("Protégez l'intérieur", "Bassine, bâche sur les meubles, serpillières au pied de la tache."),
         ("Coupez si l'eau approche", "Si l'eau coule près d'un plafonnier ou d'une prise, coupez le circuit."),
         ("Restez en bas", "Ne montez pas sur un toit mouillé : appelez-nous et décrivez ce que vous voyez.")]

ETAPES = [("Vous appelez", "Fuite, tuiles, gouttière ou projet : vous nous expliquez."),
          ("On monte voir", "État de la couverture constaté sur place, à {ville} et alentour."),
          ("Devis clair", "Les travaux et le prix expliqués avant de commencer."),
          ("Toit refait, chantier propre", "Débris évacués, gouttières vérifiées.")]

FAQ = [("Intervenez-vous pour une fuite ?", "Oui. Appelez le {tel} : on vous dit tout de suite quand on peut passer."),
       ("Dans quelles communes travaillez-vous ?", "À {ville} et dans un rayon d'environ {rayon} km."),
       ("Faut-il démousser son toit ?", "La mousse retient l'humidité et peut abîmer les tuiles. Un nettoyage régulier aide la couverture à durer."),
       ("Faites-vous des devis ?", "Oui, pour une réparation comme pour une rénovation complète. Appelez ou envoyez votre demande par SMS.")]

BESOINS = ["Fuite", "Tuiles", "Gouttières", "Démoussage", "Rénovation", "Autre"]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
ROOF = '<svg viewBox="0 0 32 24" width="30" height="22" aria-hidden="true"><path d="M2 13 16 3l14 10" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/><path d="M7 12v10h18V12" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
DROP = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 2s7 8 7 13a7 7 0 0 1-14 0c0-5 7-13 7-13z" fill="currentColor"/></svg>'

CSS = r"""
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 "Public Sans",system-ui,sans-serif;padding-bottom:78px;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}a{color:inherit}h1,h2,h3,p{margin:0}
.U{font-family:Unbounded,"Public Sans",sans-serif}
.w{width:min(1200px,100% - 32px);margin-inline:auto}
:focus-visible{outline:3px solid var(--acc2);outline-offset:3px}
.k{font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);display:flex;align-items:center;gap:10px}
.k::before{content:"";width:22px;height:10px;flex:none;background:linear-gradient(135deg,transparent 48%,var(--acc2) 48% 62%,transparent 62%),linear-gradient(45deg,transparent 48%,var(--acc2) 48% 62%,transparent 62%);background-size:50% 100%;background-repeat:no-repeat;background-position:0 0,100% 0}
/* entête */
.top{position:relative;z-index:5}
.top .w{display:flex;align-items:center;gap:16px;min-height:70px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:700;min-width:0}
.logo svg{color:var(--acc2);flex:none}
.logo span{font-family:Unbounded,sans-serif;font-size:15px;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav{display:none;gap:22px;margin-left:auto;font-size:15px}
.nav a{text-decoration:none;color:var(--mute)}.nav a:hover{color:var(--ink)}
.tc{margin-left:auto;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;text-decoration:none;font-weight:700;border:1px solid var(--line);white-space:nowrap}
.tc em{display:none;font-style:normal}
/* boutons */
.b{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 22px;font-weight:700;text-decoration:none;font-size:16px;border:2px solid transparent;transition:transform .2s,background .2s}
.b.t{background:var(--acc);color:var(--on)}
.b.t:hover{transform:translateY(-2px);background:color-mix(in srgb,var(--acc) 85%,#000)}
.b.o{border-color:var(--ink);color:var(--ink)}.b.o:hover{background:var(--ink);color:var(--bg)}
.ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
/* hero */
.hero{position:relative}
h1{font-family:Unbounded,sans-serif;font-weight:800;font-size:clamp(2.3rem,10.4vw,5.4rem);line-height:.98;letter-spacing:-.035em;margin:18px 0 22px}
h1 span{display:block}h1 .a{color:var(--acc2)}
.sub{max-width:33em;color:var(--mute);font-size:18px}
.facts{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:26px;padding-top:18px;border-top:1px solid var(--line);font-size:15px;color:var(--mute)}
.facts b{color:var(--ink);font-weight:700}
.hg{display:grid;gap:30px;padding:24px 0 0}
.gable{margin:0;position:relative}
.gable img{width:100%;aspect-ratio:1/1;object-fit:cover;clip-path:polygon(50% 0,100% 22%,100% 100%,0 100%,0 22%);background:var(--bg2)}
.gable svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}.gable svg path{fill:none;stroke:var(--acc);stroke-width:5;stroke-linecap:square;vector-effect:non-scaling-stroke}
.v0 .hero,.v1 .hero{padding-bottom:80px}.v1 .facts{margin-top:44px}
.v1 .hero .slope{margin-top:34px;position:relative}
.v1 .slope img{width:100%;aspect-ratio:16/10;object-fit:cover;clip-path:polygon(0 26%,100% 0,100% 100%,0 100%);background:var(--bg2)}
.v1 .slope .stk{position:absolute;right:0;bottom:-26px;background:var(--acc);color:#fff;padding:16px 20px;max-width:300px;font-weight:600;text-decoration:none;display:flex;gap:12px;align-items:center}
.v1 .slope .stk b{font-family:Unbounded,sans-serif;font-size:14px;display:block}
.v1 .h1row{display:grid;gap:18px}
.v2 .hero{min-height:min(92vh,780px);display:flex;align-items:flex-end;isolation:isolate;padding:120px 0 90px;margin-top:-70px}
.v2 .bgph{position:absolute;inset:0;z-index:-2;background:var(--bg2)}
.v2 .bgph img{width:100%;height:100%;object-fit:cover}
.v2 .hero::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(19,26,32,.55),rgba(19,26,32,.72) 45%,rgba(19,26,32,.96))}
.v2 .ridge{position:absolute;left:0;width:100%;top:74px;height:40px;z-index:-1;opacity:.9}
.v2 .ridge{display:none}.v2 .ridge path{fill:none;stroke:var(--acc2);stroke-width:2;stroke-dasharray:6 8}
.urg{display:flex;align-items:center;gap:14px;background:var(--acc);color:#fff;padding:14px 18px;text-decoration:none;font-weight:600;margin-top:26px;max-width:520px}
.urg b{font-family:Unbounded,sans-serif;font-size:15px;display:block}
.urg svg{flex:none}
/* pans */
.pan{position:relative;padding:110px 0 90px;margin-top:-50px;clip-path:polygon(0 50px,100% 0,100% 100%,0 100%)}
.pan.r{clip-path:polygon(0 0,100% 50px,100% 100%,0 100%)}
.z{background:var(--zinc);color:var(--zink);--acc2:var(--zacc);--ink:var(--zink);--mute:var(--zmute);--line:color-mix(in srgb,var(--zink) 16%,transparent)}
.d2{background:var(--bg2)}
h2{font-family:Unbounded,sans-serif;font-weight:700;font-size:clamp(1.75rem,6.2vw,3.2rem);line-height:1.04;letter-spacing:-.03em;max-width:17em;margin:14px 0 18px}
.lead{color:var(--mute);max-width:36em}
/* rangées de tuiles */
.tuiles{list-style:none;margin:44px 0 0;padding:0;display:grid;counter-reset:t}
.tuiles li{position:relative;margin-top:-16px;counter-increment:t}
.tuiles li:first-child{margin-top:0}
.tuile{display:grid;grid-template-columns:auto 1fr;gap:4px 18px;padding:26px 44px 34px 22px;text-decoration:none;position:relative;background:var(--tile1);border-radius:0 0 26px 26px/0 0 14px 14px;box-shadow:0 -10px 22px -14px rgba(0,0,0,.45);transition:transform .25s}
.tuiles li:nth-child(even) .tuile{background:var(--tile2)}
.tuile::before{content:counter(t,decimal-leading-zero);grid-row:1/3;font-family:Unbounded,sans-serif;font-weight:800;font-size:28px;color:var(--acc2);line-height:1}
.tuile h3{font-family:Unbounded,sans-serif;font-weight:700;font-size:18px;letter-spacing:-.01em;line-height:1.25}
.tuile p{color:var(--mute);font-size:16px}
.tuile::after{content:"→";position:absolute;right:22px;top:24px;color:var(--mute);transition:transform .25s,color .25s}
.tuile:hover,.tuile:focus-visible{transform:translateY(-6px)}
.tuile:hover::after{color:var(--acc2);transform:translateX(4px)}
.z .tuile{background:color-mix(in srgb,var(--zinc),var(--zink) 6%);box-shadow:0 -12px 24px -16px rgba(0,0,0,.4)}.z .tuiles li:nth-child(even) .tuile{background:color-mix(in srgb,var(--zinc),var(--zink) 12%)}
/* fuite */
.fg{display:grid;gap:36px}
.fl{list-style:none;margin:0;padding:0;display:grid;gap:0}
.fl li{display:grid;grid-template-columns:44px 1fr;gap:4px 16px;padding:20px 0;border-top:1px solid var(--line)}
.fl li span{grid-row:1/3;width:44px;height:44px;display:grid;place-items:center;background:var(--acc);color:#fff;font-family:Unbounded,sans-serif;font-weight:700;clip-path:polygon(50% 0,100% 30%,100% 100%,0 100%,0 30%)}
.fl b{font-size:18px}.fl p{color:var(--mute)}
.fcall{border:2px solid var(--acc2);padding:26px;align-self:start}
.fcall .big{display:block;font-family:Unbounded,sans-serif;font-weight:800;font-size:clamp(1.7rem,7vw,2.6rem);text-decoration:none;margin:10px 0 18px;letter-spacing:-.02em;white-space:nowrap}
/* étapes : pente */
.steps{list-style:none;margin:40px 0 0;padding:0;display:grid;gap:14px}
.steps li{padding:22px;border-left:4px solid var(--acc);background:color-mix(in srgb,var(--ink) 5%,transparent)}
.steps span{font-family:Unbounded,sans-serif;font-size:13px;color:var(--mute)}
.steps h3{font-size:19px;margin:6px 0 4px}.steps p{color:var(--mute);font-size:16px}
/* note */
.note{display:flex;flex-wrap:wrap;align-items:center;gap:14px 26px;padding:26px 0;border-block:1px solid var(--line);margin-top:40px}
.note .n{font-family:Unbounded,sans-serif;font-weight:800;font-size:56px;line-height:1;letter-spacing:-.04em}
.note .n small{font-size:.4em;color:var(--mute)}
.note p{max-width:24em}.note a{font-weight:700;color:var(--ink)}
/* zone */
.villes{list-style:none;margin:30px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 0;font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(1rem,3.6vw,1.5rem);letter-spacing:-.02em;line-height:1.3}
.villes li{overflow-wrap:anywhere}
.villes li:not(:last-child)::after{content:"/";color:var(--acc2);margin:0 .5em;font-weight:400}
.villes li:first-child{color:var(--acc2);font-weight:700}
/* faq */
.faq details{border-top:1px solid var(--line)}.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;padding:20px 40px 20px 0;font-weight:700;font-size:18px;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"";position:absolute;right:6px;top:22px;width:14px;height:14px;border-right:3px solid var(--acc2);border-top:3px solid var(--acc2);transform:rotate(135deg);transition:transform .25s}
.faq details[open] summary::after{transform:rotate(-45deg);top:26px}
.faq p{padding:0 0 22px;color:var(--mute);max-width:44em}
/* contact */
.cg{display:grid;gap:36px}
.info{margin:26px 0 0;display:grid;gap:0}
.info div{display:grid;grid-template-columns:100px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--line)}
.info dt{color:var(--mute);font-size:14px;font-weight:600;text-transform:uppercase;letter-spacing:.08em;padding-top:2px}.info dd{margin:0;overflow-wrap:anywhere}
form{background:var(--bg);color:var(--ink);padding:26px 22px;display:grid;gap:16px;position:relative;border-top:6px solid var(--acc)}
.z form{--ink:#18232b;--mute:#46545d;background:#fff;color:#18232b}
label,legend{font-weight:600;font-size:15px;display:block;margin-bottom:6px}
input,textarea{width:100%;font:inherit;color:inherit;background:transparent;border:0;border-bottom:2px solid color-mix(in srgb,currentColor 35%,transparent);padding:10px 2px;min-height:48px}
textarea{min-height:100px;resize:vertical}
input:focus,textarea:focus{outline:none;border-bottom-color:var(--acc)}
fieldset{border:0;margin:0;padding:0}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips label{margin:0;font-weight:500}
.chips input{position:absolute;opacity:0;width:1px;height:1px}
.chips span{display:inline-flex;align-items:center;min-height:42px;padding:0 14px;border:1px solid color-mix(in srgb,currentColor 30%,transparent);cursor:pointer}
.chips input:checked+span{background:var(--acc);border-color:var(--acc);color:#fff}
.chips input:focus-visible+span{outline:3px solid var(--acc2);outline-offset:2px}
.err{color:var(--acc);font-weight:700;min-height:1em}
.small{font-size:14px;opacity:.8}
footer{padding:46px 0 30px;font-size:15px;color:var(--mute)}
footer .w{display:grid;gap:16px}footer b{color:var(--ink);font-family:Unbounded,sans-serif;font-weight:700}
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:1.25fr 1fr;padding:8px 8px calc(8px + env(safe-area-inset-bottom));gap:8px;background:var(--bg);border-top:1px solid var(--line)}
.mbar .b{min-height:52px;padding:0 10px;font-size:15px}
.mbar .b.o{border-color:var(--line)}
.rv{opacity:0;transform:translateY(22px);transition:opacity .7s,transform .7s cubic-bezier(.2,.7,.2,1)}.rv.in{opacity:1;transform:none}
@media (min-width:760px){
 .tc em{display:inline}.v2 .ridge{display:block}
 .tuiles{grid-template-columns:1fr 1fr;column-gap:0}
 .tuiles li:nth-child(2){margin-top:0}
 .tuiles li:nth-child(odd) .tuile{margin-right:-8px}
 .tuiles li:nth-child(even){transform:translateY(34px)}
 .steps{grid-template-columns:repeat(4,1fr);align-items:end}
 .steps li:nth-child(2){margin-bottom:24px}.steps li:nth-child(3){margin-bottom:48px}.steps li:nth-child(4){margin-bottom:72px}
 .fg,.cg{grid-template-columns:1.1fr .9fr;gap:60px}
 .v1 .h1row{grid-template-columns:1.5fr 1fr;align-items:end}
}
@media (min-width:1000px){
 .nav{display:flex}.tc{margin-left:20px}
 .gable img{aspect-ratio:4/5}
 .v0 .hg{grid-template-columns:1.15fr .85fr;align-items:end;gap:60px}
 .pan{padding:150px 0 120px;margin-top:-90px;clip-path:polygon(0 90px,100% 0,100% 100%,0 100%)}
 .pan.r{clip-path:polygon(0 0,100% 90px,100% 100%,0 100%)}
 .tuile{padding:30px 50px 40px 30px}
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

    ph = d.get("photos") or [["", "Couvreur sur un toit"]]
    p0, p1 = ph[0], ph[1 % len(ph)]
    root = ":root{" + ";".join(f"--{k}:{val}" for k, val in P.items()) + "}"
    note, avis = d.get("note"), d.get("avis", 0)
    horaires = e(d["horaires"]) if d.get("horaires") else "Horaires à confirmer — appelez-nous"
    gq = e(d.get("maps", "#"))

    h = H1[v]
    titre = (f'<h1 class="rv"><span>{F(h[0])}</span><span class="a">{F(h[1])}</span>'
             + (f'<span>{F(h[2])}</span>' if h[2] else "") + '</h1>')
    kick = f'<p class="k rv">Couvreur · {e(lieu)}</p>'
    sub = (f'<p class="sub rv">Réparation, rénovation de toiture, zinguerie et démoussage, à {e(ville)} '
           f'et dans un rayon de {rayon} km.</p>')
    ctas = (f'<div class="ctas rv"><a class="b t" href="tel:{tel}">{TEL}Appeler le {e(tela)}</a>'
            f'<a class="b o" href="#contact">Demander un devis</a></div>')
    fl = [f"<span><b>{rayon} km</b> autour de {e(ville)}</span>", "<span><b>Particuliers</b> &amp; professionnels</span>"]
    if note:
        fl.insert(0, f'<span><b>{e(note)}/5</b> · {avis} avis Google</span>')
    facts = f'<p class="facts rv">{"".join(fl)}</p>'
    urg = (f'<a class="urg rv" href="tel:{tel}">{DROP}<span><b>Urgence fuite ?</b>Tuile envolée, infiltration : appelez directement.</span></a>')

    if v == 0:
        hero = (f'<section class="hero"><div class="w hg"><div>{kick}{titre}{sub}{ctas}{facts}</div>'
                f'<figure class="gable rv"><img src="{photo(p0[0], 1000)}" alt="{e(p0[1])}" width="800" height="1000" fetchpriority="high"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M-5 25.5 50 -1.5 105 25.5"/></svg></figure></div></section>')
    elif v == 1:
        hero = (f'<section class="hero"><div class="w" style="padding-top:20px">{kick}<div class="h1row">{titre}<div>{sub}{ctas}</div></div>'
                f'<div class="slope rv"><img src="{photo(p0[0], 1600)}" alt="{e(p0[1])}" width="1600" height="1000" fetchpriority="high">'
                f'<a class="stk" href="tel:{tel}">{DROP}<span><b>Urgence fuite ?</b>Appelez, on vous dit quand on passe.</span></a></div>{facts}</div></section>')
    else:
        hero = (f'<section class="hero"><div class="bgph"><img src="{photo(p0[0], 1800)}" alt="{e(p0[1])}" width="1800" height="1100" fetchpriority="high"></div>'
                f'<svg class="ridge" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 58 L720 4 L1440 58"/></svg>'
                f'<div class="w">{kick}{titre}{sub}{ctas}{urg}{facts}</div></section>')

    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in [("services", "Travaux"), ("fuite", "Urgence fuite"), ("zone", "Zone"), ("contact", "Devis")])
    top = (f'<header class="top"><div class="w"><a class="logo" href="#">{ROOF}<span>{e(nom)}</span></a>'
           f'<nav class="nav" aria-label="Sections">{nav}</nav>'
           f'<a class="tc" href="tel:{tel}" aria-label="Appeler le {e(tela)}">{TEL}<em>{e(tela)}</em></a></div></header>')

    # services : rangées de tuiles
    tu = "".join(f'<li class="rv" style="z-index:{i + 1}"><a class="tuile" href="#contact"><h3>{e(a)}</h3><p>{e(b)}</p></a></li>'
                 for i, (a, b) in enumerate(SERVICES))
    cls_s = "pan z" if v != 1 else "pan z r"
    services = (f'<section class="{cls_s}" id="services"><div class="w"><p class="k rv">Travaux de couverture</p>'
                f'<h2 class="rv">Du faîtage à la gouttière, tout le toit.</h2>'
                f'<p class="lead rv">Une tuile qui bouge aujourd\'hui, c\'est une infiltration demain. On répare, on rénove et on entretient '
                f'votre couverture, chez les particuliers comme chez les professionnels.</p>'
                f'<ul class="tuiles">{tu}</ul><div style="height:40px"></div></div></section>')

    # urgence fuite
    fli = "".join(f'<li class="rv"><span>{i + 1}</span><b>{e(a)}</b><p>{e(b)}</p></li>' for i, (a, b) in enumerate(FUITE))
    fuite = (f'<section class="pan r" id="fuite" style="background:var(--bg)"><div class="w fg"><div>'
             f'<p class="k rv">Urgence fuite</p><h2 class="rv">De l\'eau au plafond ? Les bons réflexes.</h2>'
             f'<p class="lead rv" style="margin-bottom:22px">En attendant notre passage, trois gestes simples pour limiter les dégâts.</p>'
             f'<ol class="fl">{fli}</ol></div>'
             f'<div class="fcall rv"><p class="k">Appel direct</p><a class="big" href="tel:{tel}">{e(tela)}</a>'
             f'<p class="lead">Décrivez la fuite au téléphone : on vous dit quand on peut passer pour mettre le toit hors d\'eau.</p>'
             f'<div class="ctas" style="margin-top:20px"><a class="b t" href="tel:{tel}">{TEL}J\'ai une fuite, j\'appelle</a></div></div></div></section>')

    # étapes
    st = "".join(f'<li class="rv"><span>Étape {i + 1}</span><h3>{e(a)}</h3><p>{F(b)}</p></li>' for i, (a, b) in enumerate(ETAPES))
    noteb = ""
    if note:
        noteb = (f'<div class="note rv"><p class="n">{e(note)}<small>/5</small></p><p>Note moyenne sur <b>{avis} avis</b> publics Google.<br>'
                 f'<a href="{gq}" target="_blank" rel="noopener">Voir les avis sur Google ↗</a></p></div>')
    etapes = (f'<section class="pan d2"><div class="w"><p class="k rv">Comment ça se passe</p>'
              f'<h2 class="rv">Du premier appel au toit refait.</h2><ol class="steps">{st}</ol>{noteb}</div></section>')

    # zone
    vs = d.get("villes") or [ville]
    vl = "".join(f"<li>{e(n)}</li>" for n in vs)
    zone = (f'<section class="pan r z" id="zone"><div class="w"><p class="k rv">Zone d\'intervention</p>'
            f'<h2 class="rv">{e(ville)} et {rayon} km autour.</h2>'
            f'<p class="lead rv">Basé à {e(ville)}, {e(nom)} intervient sur les toits des communes voisines.</p>'
            f'<ul class="villes rv">{vl}</ul></div></section>')

    faq = "".join(f'<details><summary>{F(a)}</summary><p>{F(b)}</p></details>' for a, b in FAQ)
    faq = (f'<section class="pan" style="background:var(--bg)"><div class="w"><p class="k rv">Questions</p>'
           f'<h2 class="rv" style="margin-bottom:30px">Vos questions sur la toiture.</h2><div class="faq rv">{faq}</div></div></section>')

    chips = "".join(f'<label><input type="radio" name="objet" value="{e(b)}"{" checked" if i == 0 else ""}><span>{e(b)}</span></label>'
                    for i, b in enumerate(BESOINS))
    adr = e(d["adresse"]) if d.get("adresse") else e(lieu)
    contact = (f'<section class="pan r z" id="contact"><div class="w cg"><div>'
               f'<p class="k rv">Devis</p><h2 class="rv">Un toit à réparer ? Parlons-en.</h2>'
               f'<p class="lead rv">Pour une fuite, appelez : c\'est le plus rapide. Pour un devis, envoyez votre demande par SMS en 30 secondes.</p>'
               f'<dl class="info rv"><div><dt>Tél.</dt><dd><a href="tel:{tel}"><b>{e(tela)}</b></a></dd></div>'
               f'<div><dt>Horaires</dt><dd>{horaires}</dd></div><div><dt>Secteur</dt><dd>{adr} · {rayon} km</dd></div>'
               f'<div><dt>Accès</dt><dd><a href="{gq}" target="_blank" rel="noopener">Voir sur Google Maps ↗</a></dd></div></dl></div>'
               f'<form id="demande" class="rv" novalidate><p class="k" style="color:#46545d">Demande de devis toiture</p>'
               f'<div><label for="f-nom">Votre nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>'
               f'<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div>'
               f'<fieldset><legend>Objet</legend><div class="chips">{chips}</div></fieldset>'
               f'<div><label for="f-msg">Votre toit en quelques mots</label><textarea id="f-msg" name="msg" placeholder="Ex. : tache au plafond de la chambre depuis l\'orage…"></textarea></div>'
               f'<p class="err" data-err role="alert"></p>'
               f'<button class="b t" type="submit" style="border:0;cursor:pointer">Envoyer par SMS</button>'
               f'<p class="small">Le bouton ouvre votre application SMS avec la demande pré-remplie.</p></form></div></section>')

    foot = (f'<footer><div class="w"><div><b>{e(nom)}</b><br>Couvreur à {e(lieu)}</div>'
            f'<p>{e(MENTION)}</p><p>© <span id="yr"></span></p></div></footer>')
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a class="b t" href="tel:{tel}">{DROP}Fuite ? Appeler</a>'
            f'<a class="b o" href="#contact">Devis</a></nav>')
    head = tete(f"{nom} — Couvreur à {ville}",
                f"{nom}, couvreur à {ville} : réparation et rénovation de toiture, zinguerie, démoussage, urgence fuite.",
                POLICES, root + CSS)
    return (f'{head}<body class="v{v}">{top}<main>{hero}{services}{fuite}{etapes}{zone}{faq}{contact}</main>{foot}{mbar}'
            f'{script_sms(tel, nom)}{REVEAL_JS}</body></html>')
