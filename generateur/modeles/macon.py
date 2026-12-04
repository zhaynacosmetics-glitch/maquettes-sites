"""Maçon — direction « Matière brute ».

Béton gris chaud, terre cuite / ocre, noir. Anton (capitales massives) + Inter Tight.
Photo plein cadre, bloc de texte qui déborde, filets épais, grille asymétrique, numéros énormes, grain CSS.
Variantes : 0 béton (photo plein cadre + bloc qui déborde), 1 nuit de chantier / ocre (titre géant
pleine largeur, photo glissée dessous), 2 sable / terre cuite (dalle terre cuite en surplomb d'une photo verticale).
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Anton&family=Inter+Tight:wght@400;500;600;700"

PAL = [
    dict(bg="#d8d3cb", bg2="#cbc5bb", ink="#141210", mute="#3d3833", acc="#8f3714", accbg="#a8441d", onacc="#f4ece0",
         dk="#141210", dkink="#ece6dc", dkmute="#b8b0a4", dkacc="#e0a15a", line="#141210"),
    dict(bg="#171513", bg2="#211e1b", ink="#ece6dc", mute="#b8b0a4", acc="#d99a3e", accbg="#d99a3e", onacc="#171513",
         dk="#d8d3cb", dkink="#141210", dkmute="#3d3833", dkacc="#8f3714", line="#ece6dc"),
    dict(bg="#efe7dc", bg2="#e4d9ca", ink="#1a1512", mute="#5a514a", acc="#9a3c17", accbg="#9c3f1b", onacc="#f4ece0",
         dk="#1a1512", dkink="#efe7dc", dkmute="#b8ae9f", dkacc="#e0a15a", line="#1a1512"),
]

H1 = [("Bâtir", "solide", "à {ville}."), ("Bâtir,", "rénover,", "agrandir."), ("Votre maçon", "à {ville}.", "Du solide.")]

SERVICES = [
    ("Extension & agrandissement", "Pièce en plus, garage, surélévation : on construit dans les règles."),
    ("Murs & murets", "Murs de clôture, murets, cloisons en parpaing ou en pierre."),
    ("Dalles & chapes", "Dalle béton, chape, fondations et terrassement."),
    ("Terrasses", "Terrasse béton, carrelée ou en pierre, avec escaliers et bordures."),
    ("Rénovation & fissures", "Reprise de fissures, enduits, ouvertures dans les murs porteurs."),
    ("Escaliers & allées", "Escaliers extérieurs, allées, bordures et pavage."),
]
POINTS = [("Visite sur place", "On mesure et on regarde l'état réel avant de chiffrer."),
          ("Travaux propres", "Chantier protégé, gravats évacués."),
          ("Finitions soignées", "Enduits et joints faits pour durer.")]
ETAPES = [("Vous appelez", "Parlez-nous de votre projet."),
          ("On passe voir", "Visite sur place à {ville} et alentour."),
          ("Devis clair", "Les travaux et le prix expliqués avant de commencer."),
          ("C'est construit", "Chantier propre, finitions vérifiées ensemble.")]
FAQ = [("Faites-vous des devis ?", "Oui. Appelez le {tel} ou envoyez votre demande par SMS."),
       ("Dans quelles communes travaillez-vous ?", "À {ville} et dans un rayon d'environ {rayon} km."),
       ("Faites-vous les petits travaux ?", "Oui, du muret à l'extension : parlez-nous de votre projet."),
       ("Gérez-vous l'évacuation des gravats ?", "Oui, le chantier est rendu propre.")]
BESOINS = ["Extension", "Mur / muret", "Dalle / chape", "Terrasse", "Rénovation / fissures", "Escalier / allée", "Autre"]
DELAIS = ["Rapidement", "Dans le mois", "Pas pressé"]

TEL = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
GRAIN = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E"
         "%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .55 0'/%3E"
         "%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")

CSS = r"""
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 "Inter Tight",system-ui,sans-serif;padding-bottom:78px;position:relative}
body::before{content:"";position:fixed;inset:0;background-image:var(--grain);opacity:.16;pointer-events:none;z-index:30;mix-blend-mode:multiply}
img{display:block;max-width:100%;height:auto}a{color:inherit}h1,h2,h3,p{margin:0}
.A{font-family:Anton,Impact,"Arial Narrow",sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.01em;line-height:.9}
.w{width:min(1280px,100% - 32px);margin-inline:auto}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.k{font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
/* entête */
.top{position:absolute;top:0;left:0;right:0;z-index:10;color:#f4ece0}
.top .w{display:flex;align-items:center;gap:16px;min-height:70px;border-bottom:3px solid currentColor}
.logo{font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-size:22px;letter-spacing:.02em;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.nav{display:none;margin-left:auto;gap:26px}.nav a{text-decoration:none;font-weight:600;font-size:15px}.nav a:hover{text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:2px}
.tc{margin-left:auto;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;padding:0 12px;background:var(--accbg);color:var(--onacc);text-decoration:none;font-weight:700;white-space:nowrap}
.tc em{font-style:normal;display:none}
.solid .top{position:relative;color:var(--ink)}
/* boutons */
.b{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:0 24px;font-weight:700;font-size:16px;text-decoration:none;border:3px solid var(--ink);color:var(--ink);transition:background .2s,color .2s}
.b.f{background:var(--ink);color:var(--bg)}.b.f:hover{background:var(--accbg);border-color:var(--accbg);color:var(--onacc)}
.b.o:hover{background:var(--ink);color:var(--bg)}
/* hero 0 : photo plein cadre + bloc qui déborde */
.h0{position:relative}
.h0 .ph{position:relative;height:52vh;min-height:360px;overflow:hidden;background:#3d3833}
.h0 .ph img{width:100%;height:100%;object-fit:cover}
.h0 .ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,18,16,.72),rgba(20,18,16,.05) 40%,rgba(20,18,16,.35))}
.blk{position:relative;background:var(--bg);border-top:12px solid var(--ink);padding:24px 20px 30px;margin:-90px 12px 0;z-index:2}
.blk h1{font-size:clamp(3.4rem,17vw,7.6rem);line-height:1}.blk h1 span:last-child{font-size:.56em;margin-top:.12em}
h1{overflow-wrap:anywhere;hyphens:manual}
.blk h1 span{display:block}.blk h1 .t{color:var(--acc)}
.blk .sub{margin:20px 0 24px;max-width:30em;color:var(--mute);font-size:18px}
.ctas{display:flex;flex-wrap:wrap;gap:10px}
/* hero 1 : titre géant pleine largeur */
.h1x{background:var(--bg);padding:34px 0 0;position:relative;overflow:hidden}
.h1x h1{font-size:clamp(4rem,20vw,11.5rem);line-height:.98;position:relative;z-index:2}
.h1x h1 span{display:block}.h1x h1 .t{color:var(--acc)}
.h1x h1 .o{color:transparent;-webkit-text-stroke:2px var(--ink)}
.h1x .row{display:grid;gap:0;margin-top:-.2em;position:relative}
.h1x .ph{position:relative;z-index:1;background:#3d3833}
.h1x .ph img{width:100%;aspect-ratio:4/3;object-fit:cover}
.h1x .txt{background:var(--accbg);color:var(--onacc);padding:24px 20px 28px;position:relative;z-index:3;margin:-40px 12px 0}
.h1x .txt .sub{margin-bottom:20px;font-size:18px}
.h1x .txt .b{border-color:var(--onacc);color:var(--onacc)}.h1x .txt .b.f{background:var(--onacc);color:var(--accbg)}
.h1x .txt .b.f:hover{background:var(--ink);color:var(--bg);border-color:var(--ink)}.h1x .txt .b.o:hover{background:var(--onacc);color:var(--accbg)}
/* hero 2 : dalle terre cuite en surplomb */
.h2x{position:relative;padding-top:0}
.h2x .ph{background:#3d3833;position:relative}
.h2x .ph img{width:100%;aspect-ratio:1;max-height:48vh;object-fit:cover}
.h2x .slab{background:var(--accbg);color:var(--onacc);padding:26px 20px 30px;margin:-70px 12px 0;position:relative;z-index:2;border-bottom:12px solid var(--ink)}
.h2x h1{font-size:clamp(3.2rem,15vw,7rem);line-height:1}.h2x h1 span:last-child{font-size:.6em;margin-top:.12em}
.h2x h1 span{display:block}.h2x h1 .t{color:var(--ink)}
.h2x .sub{margin:18px 0 22px;font-size:18px}
.h2x .b{border-color:var(--onacc);color:var(--onacc)}.h2x .b.f{background:var(--onacc);color:var(--accbg)}
.h2x .b.f:hover{background:var(--ink);color:var(--bg);border-color:var(--ink)}.h2x .b.o:hover{background:var(--onacc);color:var(--accbg)}
.h2x .num{display:none}
.facts{display:flex;flex-wrap:wrap;gap:6px 20px;margin-top:22px;font-weight:600;font-size:15px}
.facts span::before{content:"■ ";color:var(--acc)}
.h1x .facts span::before,.h2x .facts span::before{color:inherit}
/* bandeau */
.band{background:var(--dk);color:var(--dkink);padding:18px 0;margin-top:56px;overflow:hidden}
.band p{font-size:clamp(1.2rem,4.4vw,2rem);white-space:nowrap;display:flex;gap:22px}
.band i{font-style:normal;color:var(--dkacc)}
/* sections */
.sec{padding:76px 0}
.big{font-size:clamp(6rem,30vw,15rem);line-height:.78;color:transparent;-webkit-text-stroke:2px var(--ink);display:block;margin-bottom:10px}
h2{font-size:clamp(2.6rem,11vw,5.6rem);line-height:.96}
.lead{color:var(--mute);max-width:34em;margin-top:18px;font-size:18px}
.sg{display:grid;gap:34px}
.list{list-style:none;margin:0;padding:0;border-bottom:3px solid var(--line)}
.list li{border-top:3px solid var(--line)}
.list a{display:grid;grid-template-columns:52px 1fr;gap:4px 14px;padding:22px 6px;text-decoration:none;transition:background .25s,color .25s,padding .25s}
.list .n{font-family:Anton,sans-serif;font-size:30px;line-height:1;color:var(--acc);grid-row:1/3}
.list h3{font-size:clamp(1.7rem,6.4vw,2.6rem);line-height:.95}
.list p{color:var(--mute);grid-column:2}
.list .ar{display:none}
.list a:hover,.list a:focus-visible{background:var(--ink);color:var(--bg);padding-inline:18px}
.list a:hover p,.list a:focus-visible p{color:var(--bg)}.list a:hover .n,.list a:focus-visible .n{color:var(--bg)}
/* galerie */
.gal{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
.gal figure{margin:0;background:#3d3833;position:relative;overflow:hidden}
.gal img{width:100%;height:100%;object-fit:cover;aspect-ratio:1}
.gal figure:first-child{grid-column:1/-1}.gal figure:first-child img{aspect-ratio:16/9}
.gal figcaption{position:absolute;left:0;bottom:0;background:var(--bg);color:var(--ink);font-size:12px;font-weight:600;padding:5px 9px;letter-spacing:.06em;text-transform:uppercase}
/* rénovation sombre */
.dark{background:var(--dk);color:var(--dkink);--ink:var(--dkink);--mute:var(--dkmute);--acc:var(--dkacc);--line:var(--dkink)}
.rg{display:grid;gap:40px}
.wall{display:grid;gap:8px;margin-top:30px}
.brick{background:var(--accbg);color:var(--onacc);padding:18px 20px;position:relative}
.brick b{display:block;font-family:Anton,sans-serif;text-transform:uppercase;font-weight:400;font-size:26px;line-height:1;letter-spacing:.01em;margin-bottom:6px}
.brick:nth-child(2){margin-left:24px}.brick:nth-child(3){margin-right:24px}
.rph{background:#3d3833;position:relative}.rph img{width:100%;aspect-ratio:4/5;object-fit:cover}
.rph span{position:absolute;right:0;bottom:0;background:var(--dk);color:var(--dkink);font-size:12px;padding:6px 10px;font-weight:600;letter-spacing:.06em;text-transform:uppercase}
.dark .b{border-color:var(--dkink);color:var(--dkink)}.dark .b.f{background:var(--dkink);color:var(--dk)}
.dark .b.f:hover{background:var(--accbg);border-color:var(--accbg);color:var(--onacc)}
/* étapes = assises */
.courses{list-style:none;margin:40px 0 0;padding:0;display:grid;gap:10px}
.courses li{border-left:12px solid var(--ink);padding:6px 0 6px 18px}
.courses .A{font-size:64px;color:var(--acc);display:block;margin-bottom:6px}
.courses h3{font-size:21px;font-weight:700;letter-spacing:-.01em}
.courses p{color:var(--mute)}
/* avis */
.note{display:grid;gap:14px;align-items:end;border-top:12px solid var(--ink);padding-top:22px}
.note .A{font-size:clamp(8rem,40vw,16rem);line-height:.8;color:var(--acc)}
.note .A small{font-size:.32em;color:var(--ink)}
.note p{font-size:20px;font-weight:600;max-width:20em}
/* zone */
.towns{font-size:clamp(1.9rem,7.6vw,4.4rem);line-height:1.05;margin-top:30px}
.towns span{white-space:nowrap}.towns i{font-style:normal;color:var(--acc);padding:0 .18em}
.towns .me{background:var(--accbg);color:var(--onacc);padding:0 .12em}
/* faq */
.fq{display:grid;gap:0;margin-top:34px;border-top:3px solid var(--line)}
.fq div{padding:22px 0;border-bottom:1px solid var(--line)}
.fq h3{font-size:20px;font-weight:700;margin-bottom:6px;letter-spacing:-.01em}
.fq p{color:var(--mute)}
/* contact */
.ct{background:var(--accbg);color:var(--onacc)}
.ct .w{display:grid;gap:36px}
.ct h2{color:var(--onacc)}
.ct .lead{color:var(--onacc)}
.phone{display:inline-block;font-size:clamp(2.6rem,12vw,5.4rem);text-decoration:none;margin:22px 0 8px;border-bottom:6px solid var(--onacc);white-space:nowrap}
.ct dl{margin:24px 0 0;display:grid;gap:10px}.ct dt{font-weight:700;font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.9}.ct dd{margin:0 0 6px}
form{background:var(--bg);color:var(--ink);padding:24px 20px;display:grid;gap:16px;border-top:12px solid var(--ink)}
form .A{font-size:34px}
label{display:block;font-weight:700;font-size:14px;margin-bottom:6px;letter-spacing:.04em;text-transform:uppercase}
input,select,textarea{width:100%;font:inherit;font-size:16px;color:var(--ink);background:var(--bg2);border:0;border-bottom:3px solid var(--ink);border-radius:0;padding:12px;min-height:52px;appearance:none}
select{background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(-45deg,transparent 50%,currentColor 50%);background-position:calc(100% - 20px) 50%,calc(100% - 14px) 50%;background-size:6px 6px;background-repeat:no-repeat;padding-right:36px}
input:focus,select:focus,textarea:focus{outline:3px solid var(--acc);outline-offset:0}
textarea{min-height:110px;resize:vertical}
.two{display:grid;gap:16px}
.err{color:var(--acc);font-weight:700;min-height:1.2em}
form .b{width:100%;cursor:pointer;font:inherit;font-weight:700;font-size:17px}
.small{font-size:13px;color:var(--mute)}
footer{background:var(--dk);color:var(--dkmute);padding:44px 0 34px;font-size:14px}
footer .w{display:grid;gap:14px}footer .A{color:var(--dkink);font-size:30px}
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:40;display:grid;grid-template-columns:1.5fr 1fr;background:var(--ink);padding-bottom:env(safe-area-inset-bottom)}
.mbar a{min-height:62px;display:flex;align-items:center;justify-content:center;gap:10px;text-decoration:none;font-family:Anton,sans-serif;text-transform:uppercase;font-size:20px;letter-spacing:.03em}
.mbar .c{background:var(--accbg);color:var(--onacc)}.mbar .d{color:var(--bg)}
.rv{opacity:0;transform:translateY(20px);transition:opacity .7s ease,transform .7s ease}.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .two{grid-template-columns:1fr 1fr}
 .gal{grid-template-columns:2fr 1fr 1fr}.gal figure:first-child{grid-column:auto;grid-row:span 2}.gal figure:first-child img{aspect-ratio:auto}
 .courses{grid-template-columns:repeat(4,1fr);align-items:end;gap:12px}
 .courses li{border-left:0;border-top:12px solid var(--ink);padding:18px 0 0}
 .courses li:nth-child(2){margin-bottom:50px}.courses li:nth-child(3){margin-bottom:100px}.courses li:nth-child(4){margin-bottom:150px}
 .fq{grid-template-columns:1fr 1fr;column-gap:48px}
 .note{grid-template-columns:auto 1fr;gap:40px}
 .tc em{display:inline}
}
@media (min-width:1000px){
 body{padding-bottom:0}.mbar{display:none}
 .nav{display:flex}.tc{margin-left:10px}
 .h0 .ph{height:min(80vh,720px);min-height:520px}
 .blk{width:min(820px,60%);margin:-330px 0 0 max(16px,calc((100% - 1280px)/2));padding:36px 40px 40px}
 .h1x{padding-top:44px}
 .h1x .row{grid-template-columns:8fr 4fr;align-items:end}
 .h1x .txt{margin:0 0 0 -90px;padding:34px 32px 36px}
 .h2x{display:grid;grid-template-columns:5fr 7fr;align-items:start;min-height:100vh}
 .h2x .ph{grid-column:2;grid-row:1;height:92vh;min-height:640px}.h2x .ph img{height:100%;max-height:none;aspect-ratio:auto}
 .h2x .slab{grid-column:1;grid-row:1;margin:150px -120px 0 max(16px,calc((100vw - 1280px)/2));padding:40px 40px 44px}
 .h2x .num{display:block;position:absolute;right:28px;bottom:-.14em;font-size:20rem;color:transparent;-webkit-text-stroke:2px var(--onacc);opacity:.35;line-height:1;pointer-events:none}
 .sec{padding:120px 0}
 .sg{grid-template-columns:4fr 8fr;gap:64px;align-items:start}
 .sg>div:first-child{position:sticky;top:30px}
 .list a{grid-template-columns:90px 1fr 1fr 40px;align-items:center;padding:28px 8px}
 .list .n{grid-row:auto;font-size:44px}.list p{grid-column:auto}
 .list .ar{display:block;font-size:28px;font-weight:700;text-align:right}
 .rg{grid-template-columns:7fr 5fr;gap:80px;align-items:center}
 .ct .w{grid-template-columns:1fr 1fr;gap:70px;align-items:start}
 form{padding:34px 32px}
 footer .w{grid-template-columns:1fr 2fr auto;align-items:end}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""


def page(d):
    v = d.get("v", 0) % 3
    P = PAL[v]
    nom, ville, cp = d["nom"], d["ville"], d.get("cp", "")
    tel, tela = d["tel"], d["tel_aff"]
    rayon = d.get("rayon", 30)

    def F(t):
        return e(t.replace("{ville}", ville).replace("{rayon}", str(rayon)).replace("{nom}", nom).replace("{tel}", tela)).replace(" ?", " ?").replace(" :", " :")

    ph = list(d.get("photos") or [])
    while len(ph) < 5:
        ph.append(["", "Chantier de maçonnerie"])
    root = ":root{" + ";".join(f"--{k}:{val}" for k, val in P.items()) + ";--grain:" + GRAIN + "}"
    note, avis = d.get("note"), d.get("avis", 0)
    horaires = e(d["horaires"]) if d.get("horaires") else "Horaires à confirmer — appelez-nous"
    gq = "https://www.google.com/search?q=" + e((nom + " " + ville).replace(" ", "+"))

    def img(p, w, cls="", pri=False):
        return f'<img src="{photo(p[0], w)}" alt="{e(p[1])}" width="{w}" height="{round(w * .75)}"{" fetchpriority=" + chr(34) + "high" + chr(34) if pri else " loading=" + chr(34) + "lazy" + chr(34)}{cls}>'

    h = H1[v]
    h1 = f'<h1 class="A"><span>{F(h[0])}</span><span class="t">{F(h[1])}</span><span{" class=" + chr(34) + "o" + chr(34) if v == 1 else ""}>{F(h[2])}</span></h1>'
    sub = f'<p class="sub">Construction, extension, rénovation, murs, dalles et terrasses à {e(ville)} et dans un rayon de {rayon} km.</p>'
    ctas = (f'<div class="ctas"><a class="b f" href="tel:{tel}">{TEL}Appeler le {e(tela)}</a>'
            f'<a class="b o" href="#contact">Demander un devis</a></div>')
    facts = [f"Basé à {e(ville)}", "Particuliers &amp; professionnels"]
    if note:
        facts.append(f"{e(note)}/5 · {avis} avis Google")
    facts = '<p class="facts">' + "".join(f"<span>{x}</span>" for x in facts) + "</p>"

    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in [("ouvrages", "Ouvrages"), ("renovation", "Rénovation"), ("zone", "Zone"), ("contact", "Devis")])
    top = (f'<header class="top"><div class="w"><a class="logo" href="#">{e(nom)}</a><nav class="nav" aria-label="Sections">{nav}</nav>'
           f'<a class="tc" href="tel:{tel}" aria-label="Appeler le {e(tela)}">{TEL}<em>{e(tela)}</em></a></div></header>')

    if v == 0:
        hero = (f'{top}<section class="h0"><div class="ph">{img(ph[0], 1800, pri=True)}</div>'
                f'<div class="blk rv">{h1}{sub}{ctas}{facts}</div></section>')
        body_cls = ""
    elif v == 1:
        hero = (f'{top}<section class="h1x"><div class="w">{h1}<div class="row"><div class="ph">{img(ph[0], 1400, pri=True)}</div>'
                f'<div class="txt rv">{sub}{ctas}{facts}</div></div></div></section>')
        body_cls = "solid"
    else:
        hero = (f'{top}<section class="h2x"><div class="ph">{img(ph[0], 1400, pri=True)}</div>'
                f'<div class="slab rv">{h1}{sub}{ctas}{facts}</div></section>')
        body_cls = "solid"

    mots = ["Construction", "Extension", "Rénovation", "Murs", "Dalles", "Terrasses", "Escaliers", "Enduits"]
    band = '<div class="band" aria-hidden="true"><p class="A">' + "".join(f"<span>{m}</span><i>/</i>" for m in mots * 2) + "</p></div>"

    rows = "".join(f'<li class="rv"><a href="#contact"><span class="n">{i + 1:02d}</span><h3 class="A">{e(a)}</h3><p>{F(b)}</p>'
                   f'<span class="ar" aria-hidden="true">→</span></a></li>' for i, (a, b) in enumerate(SERVICES))
    gal = "".join(f'<figure class="rv">{img(p, 900 if i == 0 else 600)}<figcaption>Illustration</figcaption></figure>'
                  for i, p in enumerate(ph[1:4]))
    ouvrages = (f'<section class="sec" id="ouvrages"><div class="w sg"><div><span class="big A" aria-hidden="true">01</span>'
                f'<p class="k rv">Les ouvrages</p><h2 class="A rv" style="margin-top:10px">Du gros œuvre aux finitions.</h2>'
                f'<p class="lead rv">Construction neuve, agrandissement ou petite réparation : un seul maçon pour votre chantier, de A à Z.</p></div>'
                f'<div><ul class="list">{rows}</ul></div></div>'
                f'<div class="w gal" style="margin-top:56px">{gal}</div></section>')

    bricks = "".join(f'<div class="brick rv"><b>{e(a)}</b>{e(b)}</div>' for a, b in POINTS)
    reno = (f'<section class="sec dark" id="renovation"><div class="w rg"><div><span class="big A" aria-hidden="true">02</span>'
            f'<p class="k rv">Rénovation</p><h2 class="A rv" style="margin-top:10px">Une maison qui vieillit ? On la remet d\'aplomb.</h2>'
            f'<p class="lead rv">Fissures, mur qui penche, enduit qui tombe : mieux vaut agir tôt. On regarde, on vous explique, puis on répare durablement.</p>'
            f'<div class="wall">{bricks}</div><div class="ctas rv" style="margin-top:30px"><a class="b f" href="tel:{tel}">{TEL}J\'ai un projet, j\'appelle</a></div></div>'
            f'<div class="rph rv">{img(ph[4], 900)}<span>Illustration</span></div></div></section>').replace(" ?", " ?")

    courses = "".join(f'<li class="rv"><span class="A">{i + 1:02d}</span><h3>{e(a)}</h3><p>{F(b)}</p></li>' for i, (a, b) in enumerate(ETAPES))
    etapes = (f'<section class="sec"><div class="w"><span class="big A" aria-hidden="true">03</span><p class="k rv">Le chantier</p>'
              f'<h2 class="A rv" style="margin-top:10px;max-width:12em">Un appel, et on s\'occupe de tout.</h2>'
              f'<ol class="courses">{courses}</ol></div></section>')

    avis_s = ""
    if note:
        avis_s = (f'<section class="sec" id="avis" style="padding-top:0"><div class="w"><div class="note rv"><p class="A">{e(note)}<small>/5</small></p>'
                  f'<div><p>Note moyenne sur {avis} avis Google.</p><a class="b o" style="margin-top:18px" href="{gq}" target="_blank" rel="noopener">Lire les avis ↗</a></div></div></div></section>')

    vs = d.get("villes") or [ville]
    towns = " ".join(f'<span><b{" class=" + chr(34) + "me" + chr(34) if i == 0 else ""} style="font-weight:400">{e(n)}</b>{"" if i == len(vs) - 1 else "<i aria-hidden=" + chr(34) + "true" + chr(34) + ">/</i>"}</span>' for i, n in enumerate(vs))
    zone = (f'<section class="sec" id="zone" style="padding-top:{0 if note else 76}px"><div class="w"><span class="big A" aria-hidden="true">04</span>'
            f'<p class="k rv">Zone d\'intervention</p><h2 class="A rv" style="margin-top:10px">{e(ville)} + {rayon} km.</h2>'
            f'<p class="lead rv">Basé à {e(ville)}, {e(nom)} intervient dans les communes voisines.</p>'
            f'<p class="towns A rv">{towns}</p></div></section>')

    fq = "".join(f'<div class="rv"><h3>{F(a)}</h3><p>{F(b)}</p></div>' for a, b in FAQ)
    faq = (f'<section class="sec" style="padding-top:0"><div class="w"><span class="big A" aria-hidden="true">05</span>'
           f'<h2 class="A rv">Vos questions.</h2><div class="fq">{fq}</div></div></section>')

    opts = "".join(f"<option>{e(b)}</option>" for b in BESOINS)
    dl = "".join(f"<option>{e(b)}</option>" for b in DELAIS)
    adr = e(d["adresse"]) if d.get("adresse") else f"{e(ville)} {e(cp)}"
    contact = (f'<section class="sec ct" id="contact"><div class="w"><div><p class="k rv">06 — Devis</p>'
               f'<h2 class="A rv" style="margin-top:10px">Parlons de votre chantier.</h2>'
               f'<p class="lead rv">Appelez directement ou envoyez votre demande par SMS en 30 secondes : on vous rappelle.</p>'
               f'<a class="phone A rv" href="tel:{tel}">{e(tela)}</a>'
               f'<dl class="rv"><dt>Horaires</dt><dd>{horaires}</dd><dt>Adresse</dt><dd>{adr} · '
               f'<a href="{e(d.get("maps", "#"))}" target="_blank" rel="noopener">Itinéraire ↗</a></dd></dl></div>'
               f'<form id="demande" class="rv" novalidate><p class="A">Demande de devis</p>'
               f'<div class="two"><div><label for="f-nom">Nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>'
               f'<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>'
               f'<div class="two"><div><label for="f-obj">Projet</label><select id="f-obj" name="objet">{opts}</select></div>'
               f'<div><label for="f-del">Délai</label><select id="f-del" name="date">{dl}</select></div></div>'
               f'<div><label for="f-msg">Votre projet en quelques mots</label><textarea id="f-msg" name="msg" placeholder="Ex. : un muret de 15 m le long du jardin…"></textarea></div>'
               f'<p class="err" data-err role="alert"></p><button class="b f" type="submit">Envoyer par SMS →</button>'
               f'<p class="small">Le bouton ouvre votre application SMS avec la demande pré-remplie.</p></form></div></section>')

    foot = (f'<footer><div class="w"><div><p class="A">{e(nom)}</p><p>Maçon à {e(ville)}</p></div><p>{e(MENTION)}</p>'
            f'<p>© <span id="yr"></span></p></div></footer>')
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a class="c" href="tel:{tel}">{TEL}Appeler</a>'
            f'<a class="d" href="#contact">Devis</a></nav>')

    head = tete(f"{nom} — Maçon à {ville}",
                f"{nom}, maçon à {ville} : construction, extension, rénovation, murs, dalles, terrasses.",
                POLICES, root + CSS)
    return (f'{head}<body class="{body_cls}">{hero}<main>{band}{ouvrages}{reno}{etapes}{avis_s}{zone}{faq}{contact}</main>{foot}{mbar}'
            f'{script_sms(tel, nom)}{REVEAL_JS}</body></html>')
