"""Peintre — direction « Nuancier ».

Fond blanc lumineux, pastilles et bandes de couleurs façon nuancier ; chaque service est une carte-échantillon
avec un code teinte fictif (décor, pas une promesse). Fraunces (titres, italiques) + Instrument Sans.
Bandeau défilant de teintes. Ton chaleureux.
Variantes : 0 terres chaudes (texte | éventail de cartes-échantillons), 1 bord de mer (texte | bande verticale
de teintes + photo), 2 atelier pop (bande de teintes pleine largeur en tête, titre dessous, photo-pastille).
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=Instrument+Sans:wght@400;500;600;700"

# (nom de teinte, hex). Le premier élément de « deep » sert aux boutons (texte blanc, AA).
PAL = [
    dict(sw=[("Terracotta", "#c25a38"), ("Ocre jaune", "#d9a441"), ("Sauge", "#9aae8c"), ("Rose argile", "#e3b5a4"),
             ("Lin", "#ece3d2"), ("Bleu orage", "#3f5566"), ("Brique", "#8e3b26"), ("Mousse", "#5f6f4c")],
         deep="#8e3b26", ink="#1f1b17", mute="#5b534b", bg="#fdfbf7", tint="#f6efe4"),
    dict(sw=[("Bleu ardoise", "#4a6274"), ("Vert d'eau", "#a8cfc4"), ("Sable", "#e6d5b8"), ("Corail", "#e07a5f"),
             ("Brume", "#c9d3da"), ("Nuit marine", "#1f2f3d"), ("Galet", "#8d8f86"), ("Écume", "#eef2ee")],
         deep="#1f2f3d", ink="#17212b", mute="#4f5b66", bg="#fbfcfc", tint="#eef3f3"),
    dict(sw=[("Vert forêt", "#2f5d45"), ("Moutarde", "#e1ad21"), ("Rose poudre", "#ef9fb0"), ("Bleu outremer", "#2643a6"),
             ("Crème", "#f3ead6"), ("Rouge brique", "#b23a2c"), ("Menthe", "#9fd3b5"), ("Prune", "#5b2a4a")],
         deep="#2643a6", ink="#1a1a22", mute="#55555f", bg="#fffdf8", tint="#f6f1e6"),
]

H1 = [("Des murs", "comme neufs,", "en couleur."), ("Repeindre", "sans", "se fatiguer."), ("Votre peintre", "à {ville},", "tout en nuances.")]

SERVICES = [
    ("Peinture intérieure", "Murs, plafonds, pièces entières : préparation et deux couches."),
    ("Façades", "Nettoyage, réparation et peinture de façade."),
    ("Papier peint", "Pose et dépose de papier peint et de toile de verre."),
    ("Boiseries & volets", "Portes, fenêtres, volets et rambardes."),
    ("Plafonds & hauteurs", "Cages d'escalier et grands volumes."),
    ("Avant location ou vente", "Remise à neuf rapide d'un logement."),
]
COUCHES = [("Protection complète", "Sols et meubles bâchés, prises protégées."),
           ("Murs préparés", "Rebouchage, enduit et ponçage avant peinture."),
           ("Chantier rendu propre", "Vous retrouvez une pièce prête à vivre.")]
ETAPES = [("Vous appelez", "Parlez-nous de votre projet."),
          ("On passe voir", "Visite sur place à {ville} et alentour."),
          ("Devis clair", "Les travaux et le prix expliqués avant de commencer."),
          ("C'est beau", "On fait le tour ensemble à la fin.")]
FAQ = [("Faites-vous des devis ?", "Oui. Appelez le {tel} ou envoyez votre demande par SMS."),
       ("Dans quelles communes travaillez-vous ?", "À {ville} et dans un rayon d'environ {rayon} km."),
       ("Faut-il vider la pièce ?", "Non, on déplace et on protège les meubles."),
       ("Combien de temps pour une pièce ?", "Cela dépend de la surface et de l'état des murs : on vous donne une durée précise avec le devis.")]
BESOINS = ["Intérieur", "Façade", "Papier peint", "Boiseries", "Autre"]
DELAIS = ["Rapidement", "Dans le mois", "Pas pressé"]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'


def _lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def on(h):
    """Couleur de texte lisible (AA) sur la teinte h."""
    return "#1a1714" if _lum(h) > .2 else "#ffffff"


CSS = r"""
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 "Instrument Sans",system-ui,sans-serif;padding-bottom:76px;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}a{color:inherit}h1,h2,h3,p{margin:0}
.F{font-family:Fraunces,Georgia,serif;font-optical-sizing:auto;font-weight:400;letter-spacing:-.02em}
.w{width:min(1220px,100% - 32px);margin-inline:auto}
:focus-visible{outline:3px solid var(--deep);outline-offset:3px}
.k{font-size:13px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.code{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase}
/* entête */
.top .w{display:flex;align-items:center;gap:16px;min-height:72px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:Fraunces,serif;font-size:21px;font-weight:500;min-width:0}
.logo i{display:flex;flex:none}.logo i b{width:9px;height:26px}
.logo span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav{display:none;gap:26px;margin-left:auto}.nav a{text-decoration:none;font-weight:500;font-size:15px}
.nav a:hover{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}
.tc{margin-left:auto;display:inline-flex;align-items:center;gap:8px;min-height:44px;min-width:44px;justify-content:center;padding:0 14px;border:1.5px solid var(--ink);border-radius:999px;text-decoration:none;font-weight:600;white-space:nowrap}
.tc em{font-style:normal;display:none}
/* boutons */
.b{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 24px;border-radius:999px;font-weight:600;font-size:16px;text-decoration:none;border:1.5px solid var(--ink);transition:background .25s,color .25s,transform .25s}
.b.p{background:var(--deep);border-color:var(--deep);color:#fff}.b.p:hover{background:var(--ink);border-color:var(--ink)}
.b.o:hover{background:var(--ink);color:var(--bg)}
.ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
/* hero commun */
.hero{padding:22px 0 50px;position:relative;overflow:clip}
h1{font-size:clamp(3.1rem,13vw,7rem);line-height:.98;font-weight:350;letter-spacing:-.035em}
h1 span{display:block}h1 em{font-style:italic;font-weight:300;color:var(--deep)}
.sub{font-size:19px;color:var(--mute);max-width:30em;margin-top:22px}
.facts{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:22px;font-size:15px;font-weight:500}
.facts span{display:inline-flex;align-items:center;gap:8px}.facts i{width:10px;height:10px;border-radius:50%;display:inline-block}
.hg{display:grid;gap:40px;align-items:center}
/* chip (carte-échantillon) */
.chip{background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.06),0 12px 30px -12px rgba(0,0,0,.25);padding:8px 8px 0;border-radius:3px}
.chip .c{aspect-ratio:4/3;position:relative;overflow:hidden;border-radius:2px}
.chip .c img{width:100%;height:100%;object-fit:cover}
.chip .l{display:flex;justify-content:space-between;gap:10px;padding:10px 4px 12px;font-size:13px}
.chip .l b{font-family:Fraunces,serif;font-weight:500;font-style:italic;font-size:16px}
.chip .l span{color:var(--mute)}
/* v0 éventail */
.fan{position:relative;height:330px;max-width:520px;width:100%;justify-self:center}
.fan .chip{position:absolute;left:37%;bottom:24px;width:44%;margin-left:-22%;transform-origin:50% 150%;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.fan .chip:nth-child(1){transform:rotate(-20deg)}.fan .chip:nth-child(2){transform:rotate(-9deg)}.fan .chip:nth-child(3){transform:rotate(2deg)}
.fan .chip:nth-child(4){transform:rotate(11deg);width:48%;margin-left:-24%}
.fan .chip .c{aspect-ratio:3/4}
.fan:hover .chip:nth-child(1){transform:rotate(-24deg)}.fan:hover .chip:nth-child(2){transform:rotate(-11deg)}.fan:hover .chip:nth-child(4){transform:rotate(16deg)}
/* v1 bande verticale */
.strip{display:grid;grid-template-columns:repeat(6,1fr);height:120px;position:relative}
.strip div{display:flex;align-items:flex-end;padding:8px 6px}
.strip span{writing-mode:vertical-rl;transform:rotate(180deg);font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
.v1x{display:grid;gap:14px}
.v1x .chip{width:78%;justify-self:end;margin-top:-56px;position:relative;z-index:2}
/* v2 palette pleine largeur */
.pal{display:grid;grid-template-columns:repeat(3,1fr);margin-bottom:28px}
.pal div{height:90px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between}
.pal b{font-family:Fraunces,serif;font-style:italic;font-weight:500;font-size:17px;line-height:1.1}
.v2x .chip{max-width:420px;justify-self:center;width:100%;transform:rotate(2.5deg)}
.v2x .chip .c{aspect-ratio:1}
/* bandeau défilant */
.mq{border-block:1.5px solid var(--ink);overflow:hidden;padding:16px 0;background:var(--bg)}
.mq .t{display:flex;width:max-content;animation:mq 38s linear infinite}
.mq span{display:inline-flex;align-items:center;gap:12px;padding-right:44px;font-family:Fraunces,serif;font-style:italic;font-size:26px;white-space:nowrap}
.mq i{width:30px;height:30px;border-radius:50%;display:inline-block;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
@keyframes mq{to{transform:translateX(-50%)}}
.mq:hover .t{animation-play-state:paused}
/* sections */
.sec{padding:80px 0}
h2{font-size:clamp(2.3rem,8.4vw,4.6rem);line-height:1.02;font-weight:350;letter-spacing:-.03em;max-width:14em}
h2 em{font-style:italic;font-weight:300;color:var(--deep)}
.lead{color:var(--mute);font-size:18px;max-width:34em;margin-top:18px}
.sh{display:grid;gap:10px;margin-bottom:40px}
/* échantillons */
.cards{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.card{display:grid;grid-template-columns:104px 1fr;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.06),0 10px 24px -16px rgba(0,0,0,.3);border-radius:3px;overflow:hidden;text-decoration:none;transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s}
.card .s{padding:12px 10px;display:flex;flex-direction:column;justify-content:space-between;min-height:132px;transition:flex-grow .3s}
.card .s b{font-family:Fraunces,serif;font-style:italic;font-weight:500;font-size:15px;line-height:1.15}
.card .t{padding:16px 16px 18px}
.card h3{font-family:Fraunces,serif;font-weight:450;font-size:23px;line-height:1.15;letter-spacing:-.015em;margin-bottom:6px}
.card p{color:var(--mute);font-size:15.5px}
.card:hover,.card:focus-visible{transform:translateY(-6px) rotate(-.6deg);box-shadow:0 2px 4px rgba(0,0,0,.06),0 24px 40px -18px rgba(0,0,0,.35)}
.note-d{font-size:13px;color:var(--mute);margin-top:18px}
/* couches */
.tintsec{background:var(--tint)}
.cg{display:grid;gap:40px;align-items:center}
.layers{display:grid;gap:0;border-radius:3px;overflow:hidden;box-shadow:0 12px 30px -16px rgba(0,0,0,.3)}
.layer{padding:22px 22px 24px;position:relative}
.layer .code{opacity:.85}
.layer h3{font-family:Fraunces,serif;font-weight:450;font-size:24px;margin:6px 0 4px}
.l1{background:repeating-linear-gradient(135deg,#d9d4cc 0 2px,#e6e1d9 2px 9px);color:#1a1714}
.l2{background:#f7f4ee;color:#1a1714}
/* dégradé étapes */
.grad{height:14px;border-radius:999px;margin:10px 0 34px}
.steps{list-style:none;margin:0;padding:0;display:grid;gap:26px}
.steps li{display:grid;grid-template-columns:64px 1fr;gap:4px 14px}
.steps .n{font-family:Fraunces,serif;font-style:italic;font-weight:300;font-size:54px;line-height:.9;color:var(--deep);grid-row:1/3}
.steps h3{font-family:Fraunces,serif;font-weight:450;font-size:23px}
.steps p{color:var(--mute)}
/* avis */
.score{display:grid;gap:24px;align-items:center}
.score .chip{width:min(300px,100%);transform:rotate(-2deg)}
.score .chip .c{display:flex;flex-direction:column;justify-content:flex-end;padding:18px;aspect-ratio:5/4}
.score .chip .c b{font-family:Fraunces,serif;font-weight:350;font-size:96px;line-height:.9;letter-spacing:-.04em}
/* zone */
.towns{list-style:none;margin:30px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.towns li{display:inline-flex;align-items:center;gap:10px;padding:8px 16px 8px 8px;border:1.5px solid rgba(0,0,0,.12);border-radius:999px;font-weight:500}
.towns i{width:24px;height:24px;border-radius:50%;flex:none}
.towns li:first-child{border-color:var(--ink);font-weight:700}
/* faq */
.faq{max-width:860px}
.faq details{border-top:1.5px solid rgba(0,0,0,.14)}.faq details:last-child{border-bottom:1.5px solid rgba(0,0,0,.14)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:22px 0;font-family:Fraunces,serif;font-style:italic;font-size:clamp(1.3rem,4.6vw,1.75rem);line-height:1.2}
.faq summary::-webkit-details-marker{display:none}
.faq summary i{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-family:"Instrument Sans",sans-serif;font-size:20px;transition:transform .25s}
.faq details[open] summary i{transform:rotate(45deg)}
.faq details p{padding:0 0 24px;color:var(--mute);max-width:40em}
/* contact */
.ct{background:var(--deep);color:#fff}
.ct h2,.ct h2 em{color:#fff}.ct .lead{color:rgba(255,255,255,.9)}.ct .k{color:rgba(255,255,255,.85)}
.ct .wg{display:grid;gap:36px}
.phone{display:inline-block;font-family:Fraunces,serif;font-style:italic;font-size:clamp(2.4rem,10vw,4rem);text-decoration:none;margin:24px 0 10px;white-space:nowrap;border-bottom:2px solid currentColor;line-height:1.15}
.ct dl{margin:22px 0 0;display:grid;gap:4px}.ct dt{font-size:13px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.85);margin-top:10px}.ct dd{margin:0}
form{background:var(--bg);color:var(--ink);padding:24px 20px;display:grid;gap:16px;border-radius:3px}
form .F{font-size:28px;font-style:italic}
label,legend{display:block;font-weight:600;font-size:14px;margin-bottom:6px}
input,select,textarea{width:100%;font:inherit;font-size:16px;color:var(--ink);background:#fff;border:1.5px solid rgba(0,0,0,.18);border-radius:3px;padding:12px 14px;min-height:50px}
input:focus,select:focus,textarea:focus{outline:3px solid var(--deep);outline-offset:1px;border-color:var(--ink)}
textarea{min-height:110px;resize:vertical}
fieldset{border:0;margin:0;padding:0}
.opts{display:flex;flex-wrap:wrap;gap:8px}
.opts label{margin:0;position:relative;font-weight:500}
.opts input{position:absolute;opacity:0;width:1px;height:1px;min-height:0}
.opts span{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px 0 8px;border:1.5px solid rgba(0,0,0,.18);border-radius:999px;cursor:pointer;font-size:15px}
.opts span i{width:22px;height:22px;border-radius:50%}
.opts input:checked+span{border-color:var(--ink);background:var(--ink);color:var(--bg)}
.opts input:focus-visible+span{outline:3px solid var(--deep);outline-offset:2px}
.two{display:grid;gap:16px}
.err{color:#a3261b;font-weight:600;min-height:1.2em}
form .b{width:100%;cursor:pointer;font:inherit;font-weight:600}
.small{font-size:13px;color:var(--mute)}
footer{padding:0 0 34px;font-size:14px;color:var(--mute)}
.fstrip{display:grid;grid-template-columns:repeat(8,1fr);height:10px;margin-bottom:34px}
footer .w{display:grid;gap:12px}footer .F{font-size:24px;color:var(--ink)}
.mbar{position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom));z-index:20;display:grid;grid-template-columns:1.4fr 1fr;gap:6px;padding:6px;background:#fff;border-radius:999px;box-shadow:0 10px 30px -8px rgba(0,0,0,.35)}
.mbar a{min-height:50px;font-size:15px;padding:0 10px}
.rv{opacity:0;transform:translateY(18px);transition:opacity .7s ease,transform .7s ease}.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .cards{grid-template-columns:repeat(2,1fr);gap:22px}
 .card{grid-template-columns:1fr;grid-template-rows:auto 1fr}
 .card .s{aspect-ratio:16/10;min-height:0;padding:14px 16px}.card .s b{font-size:20px}
 .card .t{padding:18px 18px 22px}
 .two{grid-template-columns:1fr 1fr}
 .pal{grid-template-columns:repeat(6,1fr)}.pal div{height:150px}
 .strip{height:150px}
 .score{grid-template-columns:auto 1fr;gap:56px}
 .tc em{display:inline}
 .steps{grid-template-columns:repeat(4,1fr);gap:24px}.steps li{grid-template-columns:1fr}.steps .n{grid-row:auto;margin-bottom:8px}
}
@media (min-width:1000px){
 body{padding-bottom:0}.mbar{display:none}
 .nav{display:flex}.tc{margin-left:10px}
 .hero{padding:40px 0 80px}
 .hg{grid-template-columns:1.05fr .95fr;gap:60px}
 .fan{height:600px;max-width:540px}.fan .chip{left:34%;width:50%;margin-left:-25%}.fan .chip:nth-child(4){width:56%;margin-left:-28%;transform:rotate(13deg)}
 .v1h .hg{grid-template-columns:1.1fr .9fr}
 .v1x{grid-template-columns:1fr;position:relative}
 .strip{height:600px;grid-template-columns:repeat(6,1fr)}
 .strip span{font-size:12px}
 .v1x .chip{position:absolute;left:-90px;bottom:-30px;width:62%;margin:0}
 .pal div{height:190px;padding:16px}.pal b{font-size:20px}
 .v2h .hg{grid-template-columns:1.25fr .75fr}
 .cards{grid-template-columns:repeat(3,1fr);gap:26px}
 .cards li:nth-child(3n+2){margin-top:40px;margin-bottom:-40px}
 .sec{padding:120px 0}
 .sh{grid-template-columns:1fr 1fr;align-items:end;gap:40px;margin-bottom:60px}
 .cg{grid-template-columns:1fr 1fr;gap:80px}
 .ct .wg{grid-template-columns:1fr 1fr;gap:72px;align-items:start}
 form{padding:34px 32px}
 footer .w{grid-template-columns:1fr 2fr auto;align-items:end}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}
 .mq .t{animation:none;flex-wrap:wrap;width:auto}}
"""


def page(d):
    v = d.get("v", 0) % 3
    P = PAL[v]
    sw = P["sw"]
    nom, ville, cp = d["nom"], d["ville"], d.get("cp", "")
    tel, tela = d["tel"], d["tel_aff"]
    rayon = d.get("rayon", 30)

    def F(t):
        return e(t.replace("{ville}", ville).replace("{rayon}", str(rayon)).replace("{nom}", nom).replace("{tel}", tela)).replace(" ?", " ?").replace(" :", " :")

    ph = list(d.get("photos") or [])
    while len(ph) < 3:
        ph.append(["", "Peintre au travail"])
    root = ":root{" + ";".join(f"--{k}:{P[k]}" for k in ("deep", "ink", "mute", "bg", "tint")) + "}"
    note, avis = d.get("note"), d.get("avis", 0)
    horaires = e(d["horaires"]) if d.get("horaires") else "Horaires à confirmer — appelez-nous"
    gq = "https://www.google.com/search?q=" + e((nom + " " + ville).replace(" ", "+"))

    def bg(c):
        return f'style="background:{c};color:{on(c)}"'

    def chip(p, name, num, w=900, pri=False):
        return (f'<figure class="chip" style="margin:0"><div class="c"><img src="{photo(p[0], w)}" alt="{e(p[1])}" width="{w}" height="{round(w * .75)}"'
                f'{" fetchpriority=" + chr(34) + "high" + chr(34) if pri else " loading=" + chr(34) + "lazy" + chr(34)}></div>'
                f'<figcaption class="l"><b>{e(name)}</b><span>{num}</span></figcaption></figure>')

    # ---------- entête
    logo_i = "".join(f'<b style="background:{c}"></b>' for _, c in sw[:3])
    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in [("services", "Services"), ("finitions", "Finitions"), ("zone", "Zone"), ("contact", "Devis")])
    top = (f'<header class="top"><div class="w"><a class="logo" href="#"><i aria-hidden="true">{logo_i}</i><span>{e(nom)}</span></a>'
           f'<nav class="nav" aria-label="Sections">{nav}</nav><a class="tc" href="tel:{tel}" aria-label="Appeler le {e(tela)}">{TEL}<em>{e(tela)}</em></a></div></header>')

    # ---------- hero
    h = H1[v]
    h1 = f'<h1 class="F rv"><span>{F(h[0])}</span><span><em>{F(h[1])}</em></span><span>{F(h[2])}</span></h1>'
    facts = [(sw[0][1], f"Basé à {e(ville)}"), (sw[1][1], "Particuliers &amp; pros"), (sw[2][1], f"{rayon} km autour")]
    if note:
        facts.append((sw[3][1], f"{e(note)}/5 · {avis} avis Google"))
    txt = (f'{h1}<p class="sub rv">Peinture intérieure, plafonds, façades, papier peint et boiseries à {e(ville)} '
           f'et dans les environs. Préparation soignée, chantier rendu propre.</p>'
           f'<div class="ctas rv"><a class="b p" href="tel:{tel}">{TEL}Appeler le {e(tela)}</a><a class="b o" href="#contact">Demander un devis</a></div>'
           f'<p class="facts rv">' + "".join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in facts) + "</p>")
    if v == 0:
        cards = "".join(f'<figure class="chip" style="margin:0"><div class="c" {bg(c)}></div><figcaption class="l"><b>{e(n)}</b><span>N°{i + 1:02d}</span></figcaption></figure>'
                        for i, (n, c) in enumerate(sw[:3]))
        vis = f'<div class="fan rv" aria-hidden="false">{cards}{chip(ph[0], "Atelier " + ville, "N°04", 900, True)}</div>'
        hero = f'<section class="hero v0h"><div class="w hg"><div>{txt}</div>{vis}</div></section>'
    elif v == 1:
        strip = "".join(f'<div {bg(c)}><span>{e(n)}</span></div>' for n, c in sw[:6])
        vis = f'<div class="v1x rv"><div class="strip" aria-hidden="true">{strip}</div>{chip(ph[0], sw[0][0], "N°01", 900, True)}</div>'
        hero = f'<section class="hero v1h"><div class="w hg"><div>{txt}</div>{vis}</div></section>'
    else:
        pal = "".join(f'<div {bg(c)}><span class="code">N°{i + 1:02d}</span><b>{e(n)}</b></div>' for i, (n, c) in enumerate(sw[:6]))
        hero = (f'<section class="hero v2h"><div class="pal rv" aria-hidden="true">{pal}</div>'
                f'<div class="w hg v2x"><div>{txt}</div>{chip(ph[0], sw[4][0], "N°05", 900, True)}</div></section>')

    mq_items = "".join(f'<span><i style="background:{c}"></i>{e(n)}</span>' for n, c in sw)
    marquee = f'<div class="mq" aria-hidden="true"><div class="t">{mq_items}{mq_items}</div></div>'

    # ---------- services = échantillons
    cards = "".join(f'<li class="rv" style="transition-delay:{(i % 3) * 70}ms"><a class="card" href="#contact"><div class="s" {bg(sw[i % len(sw)][1])}>'
                    f'<span class="code">N°{i + 1:02d}</span><b>{e(sw[i % len(sw)][0])}</b></div>'
                    f'<div class="t"><h3>{e(a)}</h3><p>{F(b)}</p></div></a></li>' for i, (a, b) in enumerate(SERVICES))
    services = (f'<section class="sec" id="services"><div class="w"><div class="sh"><div><p class="k rv">Le nuancier des services</p>'
                f'<h2 class="F rv" style="margin-top:12px">Toute la peinture, de la <em>préparation</em> à la finition.</h2></div>'
                f'<p class="lead rv">Appartement, maison, bureau ou commerce : on prépare, on protège, on peint et on rend propre.</p></div>'
                f'<ul class="cards">{cards}</ul><p class="note-d rv">Teintes et numéros d\'illustration : la couleur se choisit ensemble.</p></div></section>')

    # ---------- finitions = couches
    deep_sw = sw[0][1]
    lay = (f'<div class="layer l1 rv"><span class="code">Couche 1 · support</span><h3>{e(COUCHES[0][0])}</h3><p>{e(COUCHES[0][1])}</p></div>'
           f'<div class="layer l2 rv"><span class="code">Couche 2 · enduit</span><h3>{e(COUCHES[1][0])}</h3><p>{e(COUCHES[1][1])}</p></div>'
           f'<div class="layer rv" {bg(deep_sw)}><span class="code">Couche 3 · finition</span><h3>{e(COUCHES[2][0])}</h3><p>{e(COUCHES[2][1])}</p></div>')
    finitions = (f'<section class="sec tintsec" id="finitions"><div class="w cg"><div><p class="k rv">Finitions</p>'
                 f'<h2 class="F rv" style="margin-top:12px">Le secret d\'une belle peinture : <em>la préparation.</em></h2>'
                 f'<p class="lead rv">Trous rebouchés, fissures traitées, murs poncés : c\'est ce qui fait la différence entre une peinture '
                 f'qui dure et une peinture qui craquelle.</p><div class="ctas rv"><a class="b p" href="tel:{tel}">{TEL}J\'ai un projet, j\'appelle</a></div></div>'
                 f'<div class="layers">{lay}</div></div></section>').replace(" :", " :")

    # ---------- étapes = dégradé
    grad = f"linear-gradient(90deg,{sw[4][1]},{sw[1][1]},{sw[0][1]},{sw[5][1]})"
    steps = "".join(f'<li class="rv" style="transition-delay:{i * 80}ms"><span class="n">{i + 1}</span><h3>{e(a)}</h3><p>{F(b)}</p></li>'
                    for i, (a, b) in enumerate(ETAPES))
    etapes = (f'<section class="sec"><div class="w"><p class="k rv">Comment ça se passe</p>'
              f'<h2 class="F rv" style="margin:12px 0 30px">Un appel, et on s\'occupe <em>de tout.</em></h2>'
              f'<div class="grad rv" style="background:{grad}" aria-hidden="true"></div><ol class="steps">{steps}</ol></div></section>')

    avis_s = ""
    if note:
        avis_s = (f'<section class="sec tintsec" id="avis"><div class="w score"><div class="chip rv"><div class="c" {bg(sw[1][1])}>'
                  f'<span class="code">Note Google</span><b>{e(note)}</b></div><div class="l"><b>sur 5</b><span>{avis} avis</span></div></div>'
                  f'<div><p class="k rv">Avis clients</p><h2 class="F rv" style="margin:12px 0 0">{e(note)}/5, <em>sur {avis} avis Google.</em></h2>'
                  f'<div class="ctas rv"><a class="b o" href="{gq}" target="_blank" rel="noopener">Lire les avis sur Google ↗</a></div></div></div></section>')

    vs = d.get("villes") or [ville]
    towns = "".join(f'<li><i style="background:{sw[i % len(sw)][1]}" aria-hidden="true"></i>{e(n)}</li>' for i, n in enumerate(vs))
    zone = (f'<section class="sec" id="zone"><div class="w"><p class="k rv">Zone d\'intervention</p>'
            f'<h2 class="F rv" style="margin-top:12px">{e(ville)} et <em>{rayon} km</em> autour.</h2>'
            f'<p class="lead rv">Basé à {e(ville)}, {e(nom)} intervient dans les communes voisines.</p><ul class="towns rv">{towns}</ul></div></section>')

    faq = "".join(f'<details class="rv"><summary>{F(a)}<i aria-hidden="true" {bg(sw[i % len(sw)][1])}>+</i></summary><p>{F(b)}</p></details>'
                  for i, (a, b) in enumerate(FAQ))
    faq = (f'<section class="sec" style="padding-top:0"><div class="w"><p class="k rv">Questions fréquentes</p>'
           f'<h2 class="F rv" style="margin:12px 0 30px">Vous vous <em>demandez…</em></h2><div class="faq">{faq}</div></div></section>')

    opts = "".join(f'<label><input type="radio" name="objet" value="{e(b)}"{" checked" if i == 0 else ""}><span><i style="background:{sw[i % len(sw)][1]}"></i>{e(b)}</span></label>'
                   for i, b in enumerate(BESOINS))
    dl = "".join(f"<option>{e(b)}</option>" for b in DELAIS)
    adr = e(d["adresse"]) if d.get("adresse") else f"{e(ville)} {e(cp)}"
    contact = (f'<section class="sec ct" id="contact"><div class="w wg"><div><p class="k rv">Devis</p>'
               f'<h2 class="F rv" style="margin-top:12px">Un projet ? <em>Parlons couleurs.</em></h2>'
               f'<p class="lead rv">Appelez directement ou envoyez votre demande par SMS en 30 secondes : on vous rappelle.</p>'
               f'<a class="phone rv" href="tel:{tel}">{e(tela)}</a>'
               f'<dl class="rv"><dt>Horaires</dt><dd>{horaires}</dd><dt>Adresse</dt><dd>{adr} · '
               f'<a href="{e(d.get("maps", "#"))}" target="_blank" rel="noopener">Itinéraire ↗</a></dd></dl></div>'
               f'<form id="demande" class="rv" novalidate><p class="F">Demande de devis</p>'
               f'<div class="two"><div><label for="f-nom">Votre nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>'
               f'<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>'
               f'<fieldset><legend>Type de travaux</legend><div class="opts">{opts}</div></fieldset>'
               f'<div><label for="f-del">Délai</label><select id="f-del" name="date">{dl}</select></div>'
               f'<div><label for="f-msg">Décrivez votre projet</label><textarea id="f-msg" name="msg" placeholder="Ex. : salon de 25 m² et couloir à repeindre en blanc…"></textarea></div>'
               f'<p class="err" data-err role="alert"></p><button class="b p" type="submit">Envoyer par SMS →</button>'
               f'<p class="small">Le bouton ouvre votre application SMS avec la demande pré-remplie.</p></form></div></section>').replace("Un projet ?", "Un projet ?")

    fstrip = "".join(f'<i style="background:{c}"></i>' for _, c in sw)
    foot = (f'<footer><div class="fstrip" aria-hidden="true">{fstrip}</div><div class="w"><div><p class="F">{e(nom)}</p><p>Peintre à {e(ville)}</p></div>'
            f'<p>{e(MENTION)}</p><p>© <span id="yr"></span></p></div></footer>')
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a class="b p" href="tel:{tel}">{TEL}Appeler</a>'
            f'<a class="b o" href="#contact">Devis</a></nav>')

    head = tete(f"{nom} — Peintre à {ville}",
                f"{nom}, peintre à {ville} : peinture intérieure, façades, papier peint, boiseries.",
                POLICES, root + CSS)
    return (f'{head}<body>{top}<main>{hero}{marquee}{services}{finitions}{etapes}{avis_s}{zone}{faq}{contact}</main>{foot}{mbar}'
            f'{script_sms(tel, nom)}{REVEAL_JS}</body></html>')
