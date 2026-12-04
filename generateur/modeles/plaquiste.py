"""Plaquiste — direction « Plan d'architecte ».

Blanc plâtre, gris graphite, bleu de traçage. Manrope + Space Mono.
Traits de cote, hachures, coupe de cloison en SVG (plaques, ossature, isolant), cartouche de plan,
layout minimal et aéré. Services = lots numérotés.
Variantes : 0 plâtre (texte | coupe, photo en bandeau cotée + cartouche), 1 bleu de traçage (calque
bleu : titre | photo cotée, coupe en traits blancs), 2 graphite (titre souligné de cotes pleine largeur,
photo hachurée | cartouche).
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Manrope:wght@400;500;600;700;800&family=Space+Mono:wght@400;700"

PAL = [
    dict(bg="#f4f3ef", bg2="#ebe9e3", ink="#25282d", mute="#545961", line="#c9c7c0", acc="#1f4fb8", on="#ffffff", fill="#ffffff", hat="rgba(37,40,45,.28)"),
    dict(bg="#153777", bg2="#123068", ink="#f3f6fc", mute="#c3cfe8", line="rgba(243,246,252,.32)", acc="#ffffff", on="#153777", fill="#1b4189", hat="rgba(243,246,252,.35)"),
    dict(bg="#222529", bg2="#2a2e33", ink="#f1f0ec", mute="#b1b5bb", line="rgba(241,240,236,.22)", acc="#8db0ff", on="#14161a", fill="#2f343a", hat="rgba(241,240,236,.25)"),
]

H1 = [("Cloisons,", "plafonds,", "isolation."), ("Votre plaquiste", "à {ville}.", ""), ("Des murs droits,", "des plafonds nets.", "")]

LOTS = [
    ("Cloisons", "Création et redistribution de pièces, cloisons sur ossature métallique."),
    ("Faux plafonds", "Plafonds suspendus, rampants, caissons et soffites, intégration de spots."),
    ("Isolation", "Isolation des murs, des combles et des rampants, thermique et phonique."),
    ("Doublage", "Doublage des murs sur ossature ou collé, pour redresser et isoler."),
    ("Bandes & enduits", "Bandes, enduits et ponçage, surfaces prêtes à peindre."),
    ("Aménagement", "Aménagement de combles, habillages, niches et petites reprises."),
]

COUPE = [("Plaque de plâtre", "La face visible, vissée sur l'ossature."), ("Ossature métallique", "Rails et montants qui portent la cloison."),
         ("Isolant", "Placé entre les montants, contre le froid et le bruit."), ("Bandes & enduit", "Les joints sont traités pour une surface sans défaut.")]

ETAPES = [("Vous appelez", "Pièce, surface, idée d'aménagement : on en parle."),
          ("Relevé sur place", "On mesure et on regarde l'existant, à {ville} et alentour."),
          ("Devis clair", "Les travaux et le prix expliqués avant de commencer."),
          ("Pose & finitions", "Ossature, plaques, bandes : chantier rendu propre.")]

FAQ = [("Faites-vous les bandes et la finition ?", "Oui, jusqu'à une surface prête à peindre."),
       ("Dans quelles communes travaillez-vous ?", "À {ville} et dans un rayon d'environ {rayon} km."),
       ("Peut-on isoler en même temps que la cloison ?", "Oui, l'isolant se pose entre les montants avant de fermer avec les plaques."),
       ("Faites-vous des devis ?", "Oui. Appelez le {tel} ou envoyez votre demande par SMS avec la pièce et la surface approximative.")]

BESOINS = ["Cloison", "Plafond", "Isolation", "Doublage", "Bandes", "Autre"]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
LOGO = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 3h18v18H3zM3 9h18M9 9v12"/></svg>'


def coupe(k="a", cls="coupe"):
    """Coupe horizontale d'une cloison : deux plaques, ossature en C, isolant, repères."""
    z = "".join(f'{"L" if i else "M"}{70 + i * 20} {116 if i % 2 else 84}' for i in range(19))
    return (f'<svg class="{cls}" viewBox="0 0 520 260" role="img" aria-label="Coupe de principe d\'une cloison : plaques, ossature, isolant">'
            f'<defs><pattern id="hh{k}" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v8" class="hl"/></pattern></defs>'
            f'<rect x="40" y="56" width="440" height="16" class="pl"/><rect x="40" y="56" width="440" height="16" fill="url(#hh{k})"/>'
            f'<rect x="40" y="128" width="440" height="16" class="pl"/><rect x="40" y="128" width="440" height="16" fill="url(#hh{k})"/>'
            f'<path d="M150 72v56M150 72h16M150 128h16M370 72v56M370 72h-16M370 128h-16" class="os"/>'
            f'<path d="{z}" class="is"/>'
            f'<path d="M40 40h440M40 34v12M480 34v12" class="ct"/><text x="260" y="30" class="tx" text-anchor="middle">ÉPAISSEUR TOTALE</text>'
            f'<path d="M96 64 L60 200H20" class="ld"/><text x="20" y="218" class="tx">A</text>'
            f'<path d="M150 100 L170 200h40" class="ld"/><text x="214" y="218" class="tx">B</text>'
            f'<path d="M260 100 L300 200h40" class="ld"/><text x="344" y="218" class="tx">C</text>'
            f'<path d="M440 136 L460 200h40" class="ld"/><text x="490" y="218" class="tx">D</text>'
            f'<circle cx="96" cy="64" r="3" class="dt"/><circle cx="150" cy="100" r="3" class="dt"/><circle cx="260" cy="100" r="3" class="dt"/><circle cx="440" cy="136" r="3" class="dt"/></svg>')


def elevation():
    """Élévation d'une cloison en cours : ossature, isolant visible à droite, plaques posées à gauche, joints."""
    mont = "".join(f'<path d="M{x} 30v200" class="os2"/>' for x in range(60, 481, 60))
    z = "".join(f'{"L" if i else "M"}{(304 if i % 2 else 356)} {40 + i * 12}' for i in range(16))
    z2 = "".join(f'{"L" if i else "M"}{(364 if i % 2 else 416)} {40 + i * 12}' for i in range(16))
    return (f'<svg class="coupe" viewBox="0 0 520 290" role="img" aria-label="Élévation de principe d\'une cloison : plaques, ossature, isolant, joints">'
            f'<defs><pattern id="hhe" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0v8" class="hl"/></pattern></defs>'
            f'<path d="M40 30h440M40 230h440" class="os"/>{mont}'
            f'<rect x="40" y="30" width="240" height="200" class="pl"/><rect x="40" y="30" width="240" height="200" fill="url(#hhe)"/>'
            f'<path d="M160 30v200M280 30v200" class="jt"/>'
            f'<path d="{z}" class="is"/><path d="{z2}" class="is"/>'
            f'<path d="M40 250h440M40 244v12M480 244v12" class="ct"/><text x="260" y="276" class="tx" text-anchor="middle">LONGUEUR DE CLOISON</text>'
            f'<path d="M100 120 L100 14h-30" class="ld"/><text x="54" y="18" class="tx">A</text>'
            f'<path d="M420 120 L440 14h20" class="ld"/><text x="466" y="18" class="tx">B</text>'
            f'<path d="M330 150 L330 14h10" class="ld"/><text x="346" y="18" class="tx">C</text>'
            f'<path d="M160 180 L200 14h10" class="ld"/><text x="216" y="18" class="tx">D</text>'
            f'<circle cx="100" cy="120" r="3" class="dt"/><circle cx="420" cy="120" r="3" class="dt"/><circle cx="330" cy="150" r="3" class="dt"/><circle cx="160" cy="180" r="3" class="dt"/></svg>')


CSS = r"""
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.65 Manrope,system-ui,sans-serif;padding-bottom:80px;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}a{color:inherit}h1,h2,h3,p{margin:0}
.m{font-family:"Space Mono",ui-monospace,monospace;font-size:12px;letter-spacing:.04em;text-transform:uppercase}
.w{width:min(1160px,100% - 32px);margin-inline:auto}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px}
.hach{background:repeating-linear-gradient(45deg,var(--hat) 0 1px,transparent 1px 7px)}
/* cote */
.cote{display:flex;align-items:center;gap:12px;color:var(--acc)}
.cote::before,.cote::after{content:"";flex:1;height:1px;background:currentColor}
.cote{position:relative;padding:0 1px}
.cote span{white-space:nowrap}
.cote>i{position:absolute;top:50%;width:1px;height:14px;margin-top:-7px;background:currentColor}.cote>i:first-of-type{left:0}.cote>i:last-of-type{right:0}
.vcote{position:absolute;top:0;bottom:0;left:-22px;width:1px;background:var(--acc)}
.vcote::before,.vcote::after{content:"";position:absolute;left:-6px;width:13px;height:1px;background:var(--acc)}.vcote::before{top:0}.vcote::after{bottom:0}
/* entête */
.top .w{display:flex;align-items:center;gap:14px;min-height:70px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:800;font-size:17px;min-width:0;letter-spacing:-.01em}
.logo svg{color:var(--acc);flex:none}.logo span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav{display:none;gap:26px;margin-left:auto}.nav a{text-decoration:none;color:var(--mute)}.nav a:hover{color:var(--ink)}
.tc{margin-left:auto;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;text-decoration:none;font-weight:700;border:1px solid var(--ink);white-space:nowrap}
.tc em{display:none;font-style:normal}
/* boutons */
.b{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 24px;font-weight:700;text-decoration:none;font-size:16px;border:1px solid var(--ink);transition:background .2s,color .2s,border-color .2s}
.b.a{background:var(--acc);color:var(--on);border-color:var(--acc)}.b.a:hover{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.b.o:hover{background:var(--ink);color:var(--bg)}
.ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:30px}
/* hero */
h1{font-weight:800;font-size:clamp(2.6rem,11vw,5.6rem);line-height:.98;letter-spacing:-.045em}
h1 span{display:block}h1 .a{color:var(--acc)}
.sub{color:var(--mute);max-width:31em;margin-top:22px;font-size:18px}
.hg{display:grid;gap:40px;padding:40px 0 30px}
.coupe{width:100%;height:auto;overflow:visible}
.coupe .pl{fill:var(--fill);stroke:var(--ink);stroke-width:1.5}
.coupe .hl{stroke:var(--hat);stroke-width:1.2}
.coupe .os{fill:none;stroke:var(--ink);stroke-width:3}
.coupe .is{fill:none;stroke:var(--acc);stroke-width:2;stroke-linejoin:round}
.coupe .ct,.coupe .ld{fill:none;stroke:var(--acc);stroke-width:1}
.coupe .tx{fill:var(--mute);font:700 12px "Space Mono",monospace}
.coupe .dt{fill:var(--acc)}.coupe .os2{stroke:var(--ink);stroke-width:2;opacity:.75}.coupe .jt{stroke:var(--acc);stroke-width:2;stroke-dasharray:6 5}
.coupe .is{stroke-dasharray:900;stroke-dashoffset:900;animation:tr 2.4s .3s ease forwards}
@keyframes tr{to{stroke-dashoffset:0}}
.strip{position:relative;margin:30px 0 0 22px}
.strip img{width:100%;aspect-ratio:16/10;object-fit:cover;background:var(--bg2)}
.strip .cote{margin-bottom:12px}
.cart{border:1.5px solid var(--ink);background:var(--bg);display:grid;grid-template-columns:1fr 1fr;font-size:14px}
.cart div{padding:10px 12px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);min-width:0}
.cart div:nth-child(2n){border-right:0}
.cart div.f{grid-column:1/-1;border-right:0}
.cart dt{color:var(--mute)}.cart dd{margin:2px 0 0;font-weight:700;overflow-wrap:anywhere}
.cart .ttl dd{font-size:18px;letter-spacing:-.01em}
.cart div:last-child,.cart div:nth-last-child(2):not(.f){border-bottom:0}
dl{margin:0}
.v0 .strip .cart{margin-top:-1px}
.v1 .fig{position:relative;margin:0 0 0 22px}
.v1 .fig img{width:100%;aspect-ratio:4/5;object-fit:cover;background:var(--bg2);border:1px solid var(--line)}
.v1 .fig .cote{margin-bottom:12px}
.v2 .lines h1 span{padding-bottom:.12em;margin-bottom:.12em;position:relative}
.v2 .lines h1 span::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--acc);opacity:.7}
.v2 .lines h1 span::before{content:"";position:absolute;right:0;bottom:-6px;width:1px;height:13px;background:var(--acc)}
.v2 .duo{display:grid;gap:28px;margin-top:40px}
.v2 .shot{position:relative}
.v2 .shot::before{content:"";position:absolute;inset:14px -14px -14px 14px;background:repeating-linear-gradient(45deg,var(--hat) 0 1px,transparent 1px 7px);z-index:-1}
.v2 .shot img{width:100%;aspect-ratio:3/2;object-fit:cover;background:var(--bg2)}
.v2 .hero{isolation:isolate}
/* sections */
.sec{padding:88px 0}
.sh{display:grid;gap:14px;margin-bottom:44px}
.sh .m{color:var(--acc)}
h2{font-weight:800;font-size:clamp(2rem,6.4vw,3.4rem);line-height:1.02;letter-spacing:-.04em;max-width:16em}
.lead{color:var(--mute);max-width:36em}
/* lots */
.lots{list-style:none;margin:0;padding:0;border-top:1.5px solid var(--ink)}
.lots li{border-bottom:1px solid var(--line)}
.lot{display:grid;grid-template-columns:62px 1fr;gap:4px 18px;padding:24px 0;text-decoration:none;position:relative;transition:padding .3s}
.lot .m{grid-row:1/3;color:var(--acc);padding-top:4px}
.lot h3{font-size:22px;font-weight:700;letter-spacing:-.02em}
.lot p{color:var(--mute)}
.lot::after{content:"";position:absolute;right:0;top:24px;width:46px;height:30px;border:1px solid var(--line);background:repeating-linear-gradient(45deg,var(--hat) 0 1px,transparent 1px 6px);display:none}
.lot:hover{padding-left:10px}
/* coupe expliquée */
.cg2{display:grid;gap:30px}
.leg{list-style:none;margin:0;padding:0;display:grid;gap:0}
.leg li{display:grid;grid-template-columns:36px 1fr;gap:2px 14px;padding:14px 0;border-top:1px solid var(--line)}
.leg li span{grid-row:1/3;width:28px;height:28px;border:1px solid var(--acc);color:var(--acc);display:grid;place-items:center;font:700 13px "Space Mono",monospace}
.leg b{font-size:18px}.leg p{color:var(--mute);font-size:16px}
.paper{background:var(--bg2)}
/* étapes */
.tl{list-style:none;margin:0;padding:0;display:grid;gap:0;position:relative}
.tl li{display:grid;grid-template-columns:auto 1fr;gap:2px 18px;padding:0 0 30px;position:relative}
.tl li::before{content:"";position:absolute;left:5px;top:16px;bottom:0;width:1px;background:var(--acc)}
.tl li:last-child::before{display:none}
.tl .d{grid-row:1/3;width:11px;height:11px;margin-top:8px;border:1.5px solid var(--acc);background:var(--bg);position:relative;z-index:1}
.tl .m{color:var(--acc)}
.tl h3{font-size:20px;font-weight:700}.tl p{color:var(--mute)}
.score{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px 22px;margin-top:40px;padding-top:24px;border-top:1.5px solid var(--ink)}
.score .n{font-size:52px;font-weight:800;letter-spacing:-.04em;line-height:1}
.score .n small{font-size:.4em;color:var(--mute)}
.score a{color:var(--acc);font-weight:700}
/* zone */
.zbox{border:1px solid var(--line);padding:26px 22px;position:relative}
.villes{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px 0}
.villes li{padding:0 14px 0 0;margin-right:14px;border-right:1px solid var(--line);overflow-wrap:anywhere}
.villes li:last-child{border-right:0}
.villes li:first-child{color:var(--acc);font-weight:800}
/* faq */
.faq details{border-top:1px solid var(--line)}.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;padding:22px 40px 22px 0;font-weight:700;font-size:19px;position:relative;letter-spacing:-.01em}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after,.faq summary::before{content:"";position:absolute;right:6px;top:50%;width:16px;height:1.5px;background:var(--acc)}
.faq summary::before{transform:rotate(90deg);transition:transform .25s}
.faq details[open] summary::before{transform:rotate(0)}
.faq p{padding:0 0 24px;color:var(--mute);max-width:44em}
/* contact */
.cg{display:grid;gap:40px}
.tel{display:block;font-weight:800;font-size:clamp(2rem,9vw,3.4rem);letter-spacing:-.04em;text-decoration:none;margin:22px 0 12px;white-space:nowrap}
form{display:grid;gap:18px;border:1.5px solid var(--ink);padding:28px 22px;background:var(--bg)}
label,legend{display:block;font-family:"Space Mono",monospace;font-size:12px;text-transform:uppercase;letter-spacing:.04em;margin-bottom:6px;color:var(--mute)}
input,textarea{width:100%;font:inherit;color:inherit;background:transparent;border:1px solid var(--line);padding:12px 14px;min-height:50px}
textarea{min-height:104px;resize:vertical}
input:focus,textarea:focus{outline:2px solid var(--acc);outline-offset:-1px}
fieldset{border:0;margin:0;padding:0}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips label{margin:0}
.chips input{position:absolute;opacity:0;width:1px;height:1px}
.chips span{display:inline-flex;align-items:center;min-height:42px;padding:0 14px;border:1px solid var(--line);cursor:pointer;font-family:Manrope,sans-serif;font-size:15px;text-transform:none;letter-spacing:0;color:var(--ink)}
.chips input:checked+span{background:var(--acc);border-color:var(--acc);color:var(--on)}
.chips input:focus-visible+span{outline:2px solid var(--acc);outline-offset:2px}
.err{color:var(--acc);font-weight:700;min-height:1em}
.small{font-size:14px;color:var(--mute)}
footer{border-top:1.5px solid var(--ink);padding:36px 0 30px;color:var(--mute);font-size:15px}
footer .w{display:grid;gap:12px}footer b{color:var(--ink)}
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:1fr 1fr;background:var(--bg);border-top:1.5px solid var(--ink);padding-bottom:env(safe-area-inset-bottom)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:62px;text-decoration:none;font-weight:700}
.mbar a:first-child{background:var(--acc);color:var(--on)}
.rv{opacity:0;transform:translateY(14px);transition:opacity .7s,transform .7s}.rv.in{opacity:1;transform:none}
@media (min-width:760px){
 .tc em{display:inline}
 .lot{grid-template-columns:90px 1fr 220px;align-items:start}.lot p{grid-column:3;grid-row:1/3}.lot .m{grid-row:auto}
 .lots{display:block}
 .cg2,.cg{grid-template-columns:1fr 1fr;gap:64px;align-items:start}
 .tl{grid-template-columns:repeat(4,1fr);gap:24px}
 .tl li{grid-template-columns:1fr;padding:0}.tl li::before{left:16px;right:-24px;top:5px;bottom:auto;width:auto;height:1px}
 .tl .d{grid-row:auto;margin:0 0 16px}
 .v2 .duo{grid-template-columns:1.3fr 1fr;align-items:end;gap:56px}
 .lot{grid-template-columns:90px 1fr 1fr}
}
@media (min-width:1000px){
 .nav{display:flex}.tc{margin-left:24px}
 .v0 .hg{grid-template-columns:1.1fr .9fr;align-items:center;gap:70px}
 .v1 .hg{grid-template-columns:1.15fr .85fr;align-items:end;gap:80px}
 .strip{display:grid;grid-template-columns:1fr 340px;align-items:end;gap:0}.strip .cote{grid-column:1/-1}
 .v0 .strip .cart{margin:0 0 0 -1px}
 .lot::after{display:block}.lot{padding-right:70px}
 body{padding-bottom:0}.mbar{display:none}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}.coupe .is{stroke-dashoffset:0}}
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

    ph = d.get("photos") or [["", "Cloisons en construction"]]
    p0 = ph[0]
    root = ":root{" + ";".join(f"--{k}:{val}" for k, val in P.items()) + "}"
    note, avis = d.get("note"), d.get("avis", 0)
    horaires = e(d["horaires"]) if d.get("horaires") else "Horaires à confirmer — appelez-nous"
    gq = e(d.get("maps", "#"))

    h = H1[v]
    titre = (f'<h1 class="rv"><span>{F(h[0])}</span><span class="a">{F(h[1])}</span>'
             + (f'<span>{F(h[2])}</span>' if h[2] else "") + '</h1>')
    kick = f'<p class="cote m rv" style="margin-bottom:26px"><i></i><span>Plaquiste · {e(lieu)}</span><i></i></p>'
    sub = (f'<p class="sub rv">Cloisons, faux plafonds, doublage, isolation, bandes et enduits, à {e(ville)} '
           f'et dans un rayon de {rayon} km.</p>')
    ctas = f'<div class="ctas rv"><a class="b a" href="tel:{tel}">{TEL}Appeler le {e(tela)}</a><a class="b o" href="#contact">Demander un devis</a></div>'
    cl = [("Projet", e(nom), "f ttl"), ("Lieu", e(ville), ""), ("Rayon", f"{rayon} km", ""), ("Lots", "Cloisons · plafonds · isolation", "f")]
    if note:
        cl.append(("Avis Google", f"{e(note)}/5 · {avis} avis", "f"))
    cart = '<dl class="cart rv">' + "".join(f'<div class="{c}"><dt class="m">{a}</dt><dd>{b}</dd></div>' for a, b, c in cl) + "</dl>"

    if v == 0:
        hero = (f'<section class="hero"><div class="w"><div class="hg"><div>{kick}{titre}{sub}{ctas}</div><div class="rv">{coupe()}</div></div>'
                f'<div class="strip"><p class="cote m"><i></i><span>Illustration</span><i></i></p>'
                f'<div style="position:relative"><span class="vcote" aria-hidden="true"></span><img src="{photo(p0[0], 1400)}" alt="{e(p0[1])}" width="1400" height="875" fetchpriority="high"></div>{cart}</div></div></section>')
    elif v == 1:
        hero = (f'<section class="hero"><div class="w hg"><div>{kick}{titre}{sub}{ctas}<div class="rv" style="margin-top:40px">{coupe("h")}</div></div>'
                f'<figure class="fig rv"><p class="cote m"><i></i><span>{e(ville)}</span><i></i></p><div style="position:relative"><span class="vcote" aria-hidden="true"></span>'
                f'<img src="{photo(p0[0], 900)}" alt="{e(p0[1])}" width="800" height="1000" fetchpriority="high"></div>{cart}</figure></div></section>')
    else:
        hero = (f'<section class="hero"><div class="w" style="padding:40px 0 20px"><p class="m rv" style="color:var(--acc);margin-bottom:26px">Plaquiste · {e(lieu)}</p>'
                f'<div class="lines">{titre}</div><div class="duo"><div class="shot rv"><img src="{photo(p0[0], 1200)}" alt="{e(p0[1])}" width="1200" height="800" fetchpriority="high"></div>'
                f'<div>{sub}{ctas}<div style="margin-top:28px">{cart}</div></div></div></div></section>')

    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in [("lots", "Lots"), ("coupe", "La cloison"), ("zone", "Zone"), ("contact", "Devis")])
    top = (f'<header class="top"><div class="w"><a class="logo" href="#">{LOGO}<span>{e(nom)}</span></a>'
           f'<nav class="nav" aria-label="Sections">{nav}</nav>'
           f'<a class="tc" href="tel:{tel}" aria-label="Appeler le {e(tela)}">{TEL}<em>{e(tela)}</em></a></div></header>')

    lt = "".join(f'<li class="rv"><a class="lot" href="#contact"><span class="m">Lot {i + 1:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></a></li>'
                 for i, (a, b) in enumerate(LOTS))
    lots = (f'<section class="sec" id="lots"><div class="w"><div class="sh"><p class="m rv">Travaux · par lots</p>'
            f'<h2 class="rv">Tout l\'intérieur, de l\'ossature à la finition.</h2>'
            f'<p class="lead rv">Redistribuer une pièce, isoler, refaire un plafond : un seul artisan, chez les particuliers comme chez les professionnels.</p></div>'
            f'<ul class="lots">{lt}</ul></div></section>')

    lg = "".join(f'<li class="rv"><span>{"ABCD"[i]}</span><b>{e(a)}</b><p>{e(b)}</p></li>' for i, (a, b) in enumerate(COUPE))
    cp_sec = (f'<section class="sec paper" id="coupe"><div class="w cg2"><div><div class="sh" style="margin-bottom:26px"><p class="m rv">Coupe de principe</p>'
              f'<h2 class="rv">Une cloison, couche par couche.</h2></div><div class="rv">{elevation()}</div></div>'
              f'<ul class="leg">{lg}</ul></div></section>')

    tl = "".join(f'<li class="rv"><span class="d" aria-hidden="true"></span><span class="m">Phase {i + 1}</span><h3>{e(a)}</h3><p>{F(b)}</p></li>'
                 for i, (a, b) in enumerate(ETAPES))
    score = ""
    if note:
        score = (f'<div class="score rv"><p class="n">{e(note)}<small>/5</small></p><p>Note moyenne sur <b>{avis} avis</b> publics Google. '
                 f'<a href="{gq}" target="_blank" rel="noopener">Voir les avis ↗</a></p></div>')
    etapes = (f'<section class="sec"><div class="w"><div class="sh"><p class="m rv">Planning</p>'
              f'<h2 class="rv">Du relevé à la dernière bande.</h2></div><ol class="tl">{tl}</ol>{score}</div></section>')

    vs = d.get("villes") or [ville]
    vl = "".join(f"<li>{e(n)}</li>" for n in vs)
    zone = (f'<section class="sec" id="zone" style="padding-top:0"><div class="w"><div class="sh"><p class="m rv">Zone d\'intervention</p>'
            f'<h2 class="rv">{e(ville)} et {rayon} km autour.</h2><p class="lead rv">Basé à {e(ville)}, {e(nom)} intervient dans les communes voisines.</p></div>'
            f'<div class="zbox rv"><span class="vcote" aria-hidden="true" style="left:-12px"></span><ul class="villes">{vl}</ul></div></div></section>')

    fq = "".join(f'<details><summary>{F(a)}</summary><p>{F(b)}</p></details>' for a, b in FAQ)
    faq = (f'<section class="sec paper"><div class="w cg2"><div class="sh"><p class="m rv">Questions</p>'
           f'<h2 class="rv">Bon à savoir.</h2></div><div class="faq rv">{fq}</div></div></section>')

    chips = "".join(f'<label><input type="radio" name="objet" value="{e(b)}"{" checked" if i == 0 else ""}><span>{e(b)}</span></label>'
                    for i, b in enumerate(BESOINS))
    adr = e(d["adresse"]) if d.get("adresse") else e(lieu)
    contact = (f'<section class="sec" id="contact"><div class="w cg"><div><div class="sh" style="margin-bottom:0"><p class="m rv">Devis</p>'
               f'<h2 class="rv">Un projet d\'aménagement ?</h2></div>'
               f'<a class="tel rv" href="tel:{tel}">{e(tela)}</a>'
               f'<p class="lead rv">Appelez ou envoyez votre demande par SMS en 30 secondes : on vous rappelle pour en parler.</p>'
               f'<dl class="cart rv" style="margin-top:28px"><div class="f"><dt class="m">Horaires</dt><dd>{horaires}</dd></div>'
               f'<div><dt class="m">Secteur</dt><dd>{adr}</dd></div><div><dt class="m">Rayon</dt><dd>{rayon} km</dd></div>'
               f'<div class="f"><dt class="m">Accès</dt><dd><a href="{gq}" target="_blank" rel="noopener">Voir sur Google Maps ↗</a></dd></div></dl></div>'
               f'<form id="demande" class="rv" novalidate><p class="cote m"><i></i><span>Demande de devis</span><i></i></p>'
               f'<div><label for="f-nom">Votre nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>'
               f'<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div>'
               f'<fieldset><legend>Lot</legend><div class="chips">{chips}</div></fieldset>'
               f'<div><label for="f-msg">Pièce, surface, projet</label><textarea id="f-msg" name="msg" placeholder="Ex. : séparer une chambre de 14 m² en deux…"></textarea></div>'
               f'<p class="err" data-err role="alert"></p>'
               f'<button class="b a" type="submit" style="cursor:pointer;font:inherit;font-weight:700">Envoyer par SMS</button>'
               f'<p class="small">Le bouton ouvre votre application SMS avec la demande pré-remplie.</p></form></div></section>')

    foot = (f'<footer><div class="w"><div><b>{e(nom)}</b> · Plaquiste à {e(lieu)}</div>'
            f'<p>{e(MENTION)}</p><p class="m">© <span id="yr"></span></p></div></footer>')
    mbar = f'<nav class="mbar" aria-label="Actions rapides"><a href="tel:{tel}">{TEL}Appeler</a><a href="#contact">Devis</a></nav>'
    head = tete(f"{nom} — Plaquiste à {ville}",
                f"{nom}, plaquiste à {ville} : cloisons, faux plafonds, doublage, isolation, bandes et enduits.",
                POLICES, root + CSS)
    return (f'{head}<body class="v{v}">{top}<main>{hero}{lots}{cp_sec}{etapes}{zone}{faq}{contact}</main>{foot}{mbar}'
            f'{script_sms(tel, nom)}{REVEAL_JS}</body></html>')
