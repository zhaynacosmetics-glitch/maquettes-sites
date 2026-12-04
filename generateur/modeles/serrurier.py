"""Serrurier — direction « Coffre-fort ».

Noir profond, laiton mat, acier. IBM Plex Sans Condensed + IBM Plex Mono.
Cadres à rivets, cadran de coffre en SVG, gros bouton d'urgence « Porte claquée ? Appelez »,
services en étiquettes de clés numérotées (survol = l'étiquette se balance).
Variantes : 0 noir & laiton (texte | porte de coffre ronde), 1 acier clair (bandeau d'urgence noir
pleine largeur puis photo | texte), 2 vert coffre (titre géant pleine largeur, trois plaques dessous).
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans+Condensed:wght@400;500;600;700"

PAL = [
    dict(bg="#0d0d0e", bg2="#161618", ink="#f2eee4", mute="#a9a498", line="rgba(242,238,228,.14)",
         br="#c9a45c", brt="#d9b874", onb="#14110a", st="#8f979e", rv="#5a5242", th="d"),
    dict(bg="#e3e4e2", bg2="#d4d6d3", ink="#141414", mute="#45484a", line="rgba(20,20,20,.18)",
         br="#6e521a", brt="#6e521a", onb="#ffffff", st="#5d656b", rv="#a4a7a5", th="l"),
    dict(bg="#0e1714", bg2="#15211c", ink="#efeadd", mute="#a7ab9f", line="rgba(239,234,221,.14)",
         br="#d2b06a", brt="#dcbd7c", onb="#14110a", st="#93a09a", rv="#4a5a50", th="d"),
]

H1 = [("Porte claquée,", "clé perdue,", "serrure bloquée ?"),
      ("Votre serrurier", "à {ville}.", ""),
      ("Bloqué", "dehors ?", "")]

SERVICES = [
    ("Ouverture de porte", "Porte claquée ou fermée à clé : ouverture avec la méthode adaptée à votre porte."),
    ("Changement de serrure", "Clé perdue ou volée, serrure grippée : remplacement du cylindre ou de la serrure."),
    ("Serrure multipoints", "Pose et remplacement de serrures trois points et plus."),
    ("Blindage de porte", "Renforcement d'une porte existante ou pose d'une porte blindée."),
    ("Après effraction", "Remise en état et sécurisation de la porte après un cambriolage."),
    ("Portail, garage, boîte aux lettres", "Serrures et cylindres des autres accès de la maison."),
]

REFLEXES = [("Vérifiez les autres accès", "Porte de derrière, fenêtre entrouverte, voisin ou proche avec un double."),
            ("Ne forcez pas", "Forcer la serrure ou la poignée peut l'abîmer et compliquer l'ouverture."),
            ("Appelez et demandez le prix", "Décrivez la porte au téléphone : le prix vous est annoncé avant l'intervention.")]

ETAPES = [("Appel", "Vous décrivez la porte et la situation."),
          ("Déplacement", "Un serrurier vient chez vous, à {ville} et alentour."),
          ("Prix annoncé", "Vous savez ce que vous payez avant qu'on commence."),
          ("Porte sécurisée", "Ouverture ou remplacement, serrure testée devant vous.")]

FAQ = [("Ma porte a claqué, pouvez-vous venir ?", "Appelez le {tel} : on vous dit tout de suite quand on peut être là."),
       ("Dans quelles communes intervenez-vous ?", "À {ville} et dans un rayon d'environ {rayon} km."),
       ("Faut-il changer la serrure après une perte de clés ?", "Si les clés peuvent être associées à votre adresse, changer le cylindre est plus prudent."),
       ("Faites-vous des devis pour une porte blindée ?", "Oui. Appelez-nous ou envoyez votre demande par SMS avec quelques détails sur la porte.")]

BESOINS = ["Porte claquée", "Serrure", "Clé perdue", "Blindage", "Effraction", "Autre"]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
KEY = '<svg viewBox="0 0 32 16" width="34" height="17" aria-hidden="true"><circle cx="7" cy="8" r="5.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M12.5 8H30M24 8v5M28 8v4" fill="none" stroke="currentColor" stroke-width="2.4"/></svg>'


def cadran(cls=""):
    """Cadran de coffre : graduations + chiffres, en SVG léger."""
    t = "".join(f'<path d="M100 {4 if i % 5 == 0 else 8}V13" transform="rotate({i * 6} 100 100)"/>' for i in range(60))
    n = "".join(f'<text x="100" y="27" transform="rotate({i * 36} 100 100)">{i * 10}</text>' for i in range(10))
    return (f'<svg class="dial {cls}" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="97" class="o"/>'
            f'<g class="tk">{t}</g><g class="nb">{n}</g><circle cx="100" cy="100" r="54" class="i"/>'
            f'<path d="M100 2l-6 -8h12z" class="mk"/></svg>')


CSS = r"""
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 18px/1.55 "IBM Plex Sans Condensed",system-ui,sans-serif;padding-bottom:84px;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}a{color:inherit}h1,h2,h3,p{margin:0}
.m{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:13px;letter-spacing:.06em;text-transform:uppercase;font-weight:500}
.w{width:min(1180px,100% - 32px);margin-inline:auto}
:focus-visible{outline:3px solid var(--brt);outline-offset:3px}
/* rivets */
.riv{position:relative;border:1px solid var(--line);background:var(--bg2)}
.riv::before{content:"";position:absolute;inset:8px;pointer-events:none;
 background:radial-gradient(circle,var(--rv) 0 3px,transparent 3.5px) 0 0/8px 8px no-repeat,radial-gradient(circle,var(--rv) 0 3px,transparent 3.5px) 100% 0/8px 8px no-repeat,
 radial-gradient(circle,var(--rv) 0 3px,transparent 3.5px) 0 100%/8px 8px no-repeat,radial-gradient(circle,var(--rv) 0 3px,transparent 3.5px) 100% 100%/8px 8px no-repeat}
/* entête */
.top .w{display:flex;align-items:center;gap:14px;min-height:68px;border-bottom:1px solid var(--line)}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:700;font-size:19px;min-width:0;letter-spacing:.01em}
.logo svg{color:var(--brt);flex:none}.logo span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav{display:none;gap:26px;margin-left:auto}.nav a{text-decoration:none;color:var(--mute)}.nav a:hover{color:var(--ink)}
.tc{margin-left:auto;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;text-decoration:none;font-weight:600;color:var(--brt);border:1px solid var(--br);white-space:nowrap}
.tc em{display:none;font-style:normal}
/* boutons */
.b{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 22px;font-weight:600;text-decoration:none;font-size:17px;border:1px solid var(--line);transition:background .2s,color .2s,border-color .2s}
.b.g{background:var(--br);color:var(--onb);border-color:var(--br)}.b.g:hover{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.b.s:hover{border-color:var(--brt)}
/* bouton d'urgence */
.sos{display:grid;grid-template-columns:auto 1fr;align-items:center;gap:6px 18px;padding:20px 22px;background:var(--br);color:var(--onb);text-decoration:none;position:relative;box-shadow:inset 0 0 0 4px var(--br),inset 0 0 0 6px color-mix(in srgb,var(--onb) 30%,transparent);transition:transform .2s}
.sos:hover{transform:translateY(-2px)}
.sos .ic{grid-row:1/3;width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:var(--onb);color:var(--br)}
.sos b{font-size:clamp(1.3rem,5.4vw,1.75rem);line-height:1.1;font-weight:700}
.sos span{font-family:"IBM Plex Mono",monospace;font-size:clamp(1rem,4.6vw,1.3rem);font-weight:600;letter-spacing:.02em;white-space:nowrap}
.sos .ic::after{content:"";position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 0 var(--onb);animation:pu 2.4s infinite}
.sos .ic{position:relative}
@keyframes pu{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--onb) 45%,transparent)}70%,100%{box-shadow:0 0 0 14px transparent}}
/* hero */
h1{font-weight:700;font-size:clamp(2.6rem,12vw,6rem);line-height:.92;letter-spacing:-.02em;margin:16px 0 22px;text-transform:uppercase}
h1 span{display:block}h1 .a{color:var(--brt)}
.sub{color:var(--mute);max-width:32em;font-size:19px}
.ey{color:var(--brt);display:flex;flex-wrap:wrap;gap:4px 16px}
.ey i{font-style:normal;color:var(--mute)}
.hg{display:grid;gap:34px;padding:36px 0 60px}
.ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.vault{position:relative;padding:22px;aspect-ratio:1;display:grid;place-items:center;max-width:560px;width:100%;justify-self:center}
.vault .ph{width:56%;aspect-ratio:1;border-radius:50%;overflow:hidden;position:relative;z-index:1;box-shadow:0 0 0 10px var(--bg),0 0 0 12px var(--br)}
.vault .ph img{width:100%;height:100%;object-fit:cover;background:var(--bg)}
.dial{position:absolute;inset:6%;width:88%;height:88%;animation:rot 60s linear infinite}
.dial .o{fill:none;stroke:var(--line);stroke-width:2}.dial .i{fill:none}
.dial .tk path{stroke:var(--br);stroke-width:1.5}.dial .nb text{fill:var(--mute);font:500 9px "IBM Plex Mono",monospace;text-anchor:middle}
.dial .mk{fill:var(--br)}
@keyframes rot{to{transform:rotate(360deg)}}
.v1 .band{background:#0d0d0e;color:#f2eee4;--br:#c9a45c;--onb:#14110a}
.v1 .band .w{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:12px 0}
.v1 .band .sos{flex:1 1 360px;max-width:640px}
.v1 .band p{color:#c8c3b6;max-width:22em}
.frame{padding:16px}.v1 .hg>.frame{order:2}.frame img{width:100%;aspect-ratio:4/3;object-fit:cover;background:var(--bg)}
.frame figcaption{display:flex;justify-content:space-between;padding:12px 6px 2px;color:var(--mute)}
.plates{display:grid;gap:14px}
.plate{padding:26px 24px}
.plate dl{margin:0;display:grid}.plate dl div{display:grid;grid-template-columns:110px 1fr;gap:10px;padding:9px 0;border-bottom:1px dashed var(--line)}
.plate dt{color:var(--mute)}.plate dd{margin:0;font-weight:600;overflow-wrap:anywhere}
.v2 h1{font-size:clamp(3.4rem,19vw,12rem);line-height:.84;margin:22px 0 26px}

/* sections */
.sec{padding:84px 0;border-top:1px solid var(--line)}
.sh{display:grid;gap:12px;margin-bottom:40px;max-width:760px}
h2{font-weight:700;font-size:clamp(2rem,7vw,3.6rem);line-height:1;letter-spacing:-.015em;text-transform:uppercase}
.lead{color:var(--mute);max-width:36em}
/* étiquettes de clés */
.tags{list-style:none;margin:0;padding:0;display:grid;gap:18px}
.tags li{position:relative;padding-left:22px}
.tags li::before{content:"";position:absolute;left:4px;top:50%;width:62px;height:30px;margin-top:-15px;border:3px solid var(--st);border-radius:50%;z-index:2;clip-path:inset(0 50% 0 0)}
.tag{display:grid;grid-template-columns:auto 1fr;gap:2px 16px;position:relative;z-index:1;padding:20px 22px 22px 56px;text-decoration:none;background:var(--br);color:var(--onb);
 clip-path:polygon(34px 0,100% 0,100% 100%,34px 100%,0 calc(100% - 26px),0 26px);transform-origin:0 50%;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.tags li:nth-child(3n+2) .tag{background:var(--st);color:#0d0d0e}.v1 .tags li:nth-child(3n+2) .tag{color:#fff}
.tags li:nth-child(3n) .tag{background:var(--ink);color:var(--bg)}
.tag::before{content:"";position:absolute;left:18px;top:50%;width:16px;height:16px;margin-top:-8px;border-radius:50%;background:var(--bg);box-shadow:inset 0 0 0 2px rgba(0,0,0,.25)}
.tag .n{grid-row:1/3;font-family:"IBM Plex Mono",monospace;font-weight:600;font-size:15px;padding-top:4px;opacity:.85}
.tag h3{font-size:22px;line-height:1.15;font-weight:700;text-transform:uppercase;letter-spacing:.01em}
.tag p{font-size:16px;opacity:.9}
.tag:hover,.tag:focus-visible{transform:rotate(-2.5deg)}
/* réflexes */
.rg{display:grid;gap:32px}
.rx{list-style:none;margin:0;padding:0;counter-reset:r}
.rx li{counter-increment:r;display:grid;grid-template-columns:56px 1fr;gap:2px 14px;padding:20px 0;border-top:1px solid var(--line)}
.rx li::before{content:"0" counter(r);grid-row:1/3;font-family:"IBM Plex Mono",monospace;font-size:28px;font-weight:600;color:var(--brt);line-height:1}
.rx b{font-size:21px;text-transform:uppercase;letter-spacing:.01em}.rx p{color:var(--mute)}
/* étapes = combinaison */
.combo{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.combo li{display:grid;grid-template-columns:72px 1fr;gap:2px 16px;align-items:center;padding:16px 18px}
.combo .d{grid-row:1/3;width:64px;height:64px;border-radius:50%;border:2px solid var(--br);display:grid;place-items:center;font-family:"IBM Plex Mono",monospace;font-size:22px;font-weight:600;color:var(--brt);background:repeating-conic-gradient(var(--line) 0 2deg,transparent 2deg 12deg)}
.combo h3{font-size:20px;text-transform:uppercase}.combo p{color:var(--mute);font-size:16px}
.score{display:flex;flex-wrap:wrap;align-items:center;gap:12px 26px;margin-top:34px;padding:24px 26px}
.score .n{font-size:56px;font-weight:700;font-weight:600;color:var(--brt);line-height:1}
.score .n small{font-size:.45em;color:var(--mute)}
.score a{color:var(--brt);font-weight:600}
/* zone : tableau à clés */
.hooks{list-style:none;margin:30px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.hooks li{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--line);min-width:0}
.hooks li::before{content:"";flex:none;width:12px;height:12px;border-radius:50%;border:2px solid var(--br)}
.hooks li span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.hooks li:first-child{background:var(--br);color:var(--onb);border-color:var(--br)}.hooks li:first-child::before{border-color:var(--onb)}
/* faq */
.faq details{border-top:1px solid var(--line)}.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;padding:20px 44px 20px 0;font-weight:600;font-size:20px;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:14px;font-family:"IBM Plex Mono",monospace;font-size:28px;color:var(--brt);transition:transform .25s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq p{padding:0 0 22px;color:var(--mute);max-width:44em}
/* contact */
.cg{display:grid;gap:34px}
.big{display:block;font-family:"IBM Plex Mono",monospace;font-size:clamp(1.8rem,8.4vw,3rem);font-weight:600;color:var(--brt);text-decoration:none;margin:22px 0;white-space:nowrap}
form{padding:30px 24px;display:grid;gap:16px}
label,legend{display:block;font-weight:600;margin-bottom:6px;font-size:16px}
input,textarea{width:100%;font:inherit;color:inherit;background:var(--bg);border:1px solid var(--line);padding:12px 14px;min-height:50px}
textarea{min-height:104px;resize:vertical}
input:focus,textarea:focus{outline:2px solid var(--brt);outline-offset:0}
fieldset{border:0;margin:0;padding:0}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips label{margin:0;font-weight:500}
.chips input{position:absolute;opacity:0;width:1px;height:1px}
.chips span{display:inline-flex;align-items:center;min-height:42px;padding:0 14px;border:1px solid var(--line);cursor:pointer;font-size:16px}
.chips input:checked+span{background:var(--br);color:var(--onb);border-color:var(--br)}
.chips input:focus-visible+span{outline:3px solid var(--brt);outline-offset:2px}
.err{color:var(--brt);font-weight:600;min-height:1em}
.small{font-size:14px;color:var(--mute)}
footer{border-top:1px solid var(--line);padding:40px 0 30px;color:var(--mute);font-size:15px}
footer .w{display:grid;gap:14px}footer b{color:var(--ink)}
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:1fr auto;gap:8px;padding:8px 8px calc(8px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--br)}
.mbar .b{min-height:56px;padding:0 16px;font-size:16px}
.mbar .b.g b{font-weight:700}
.rv{opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}.rv.in{opacity:1;transform:none}
@media (min-width:760px){
 .tc em{display:inline}
 .tags{grid-template-columns:1fr 1fr;gap:22px 30px}
 .hooks{grid-template-columns:repeat(4,minmax(0,1fr))}
 .rg,.cg{grid-template-columns:1fr 1fr;gap:56px}
 .combo{grid-template-columns:1fr 1fr}
 .plates{grid-template-columns:1.1fr 1fr 1fr;align-items:stretch}
}
@media (min-width:1000px){
 .nav{display:flex}.tc{margin-left:24px}
 .v0 .hg{grid-template-columns:1.05fr .95fr;align-items:center;gap:50px;padding:56px 0 80px}
 .v1 .hg{grid-template-columns:.8fr 1.2fr;align-items:center;gap:60px}.v1 .hg>.frame{order:0}.v1 .frame img{aspect-ratio:4/5}
 .tags{grid-template-columns:repeat(3,1fr)}
 .combo{grid-template-columns:repeat(4,1fr)}.combo li{grid-template-columns:1fr;text-align:left}.combo .d{grid-row:auto;margin-bottom:10px}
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

    ph = d.get("photos") or [["", "Clé dans une serrure"]]
    p0 = ph[0]
    root = ":root{" + ";".join(f"--{k}:{val}" for k, val in P.items() if k != "th") + "}"
    note, avis = d.get("note"), d.get("avis", 0)
    horaires = e(d["horaires"]) if d.get("horaires") else "Horaires à confirmer — appelez-nous"
    gq = e(d.get("maps", "#"))

    h = H1[v]
    titre = (f'<h1 class="rv"><span>{F(h[0])}</span> <span class="a">{F(h[1])}</span>'
             + (f' <span>{F(h[2])}</span>' if h[2] else "") + '</h1>')
    ey = f'<p class="m ey rv"><span>Serrurier</span><i>{e(lieu)}</i><i>Rayon {rayon} km</i></p>'
    sub = (f'<p class="sub rv">Ouverture de porte, changement de serrure, blindage et sécurisation après effraction, '
           f'à {e(ville)} et dans les communes voisines.</p>')
    sos = (f'<a class="sos rv" href="tel:{tel}"><span class="ic">{TEL}</span><b>Porte claquée ? Appelez</b>'
           f'<span>{e(tela)}</span></a>')
    ctas = f'<div class="ctas rv"><a class="b s" href="#contact">Devis serrure ou blindage →</a></div>'
    lignes = [("Métier", "Serrurier"), ("Secteur", f"{e(ville)} · {rayon} km"), ("Clients", "Particuliers &amp; pros"),
              ("Ligne", f'<a href="tel:{tel}">{e(tela)}</a>')]
    if note:
        lignes.append(("Avis", f"{e(note)}/5 · {avis} avis Google"))
    plaque = '<dl class="m">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in lignes) + "</dl>"

    if v == 0:
        hero = (f'<section class="hero"><div class="w hg"><div>{ey}{titre}{sub}<div style="margin-top:28px">{sos}</div>{ctas}</div>'
                f'<div class="vault riv rv">{cadran()}<div class="ph"><img src="{photo(p0[0], 900)}" alt="{e(p0[1])}" width="900" height="900" fetchpriority="high"></div></div></div></section>')
    elif v == 1:
        hero = (f'<div class="band"><div class="w">{sos}<p class="m">Prix annoncé au téléphone avant l\'intervention</p></div></div>'
                f'<section class="hero"><div class="w hg"><figure class="frame riv rv" style="margin:0"><img src="{photo(p0[0], 1000)}" alt="{e(p0[1])}" width="800" height="1000" fetchpriority="high">'
                f'<figcaption class="m"><span>{e(nom)}</span><span>{e(ville)}</span></figcaption></figure>'
                f'<div>{ey}{titre}{sub}<div class="ctas rv"><a class="b g" href="tel:{tel}">{TEL}Appeler</a><a class="b s" href="#contact">Demander un devis</a></div>'
                f'<div class="plate riv rv" style="margin-top:28px">{plaque}</div></div></div></section>')
    else:
        hero = (f'<section class="hero"><div class="w" style="padding:30px 0 64px">{ey}{titre}'
                f'<div class="plates"><figure class="frame riv rv" style="margin:0;padding:12px"><img src="{photo(p0[0], 900)}" alt="{e(p0[1])}" width="900" height="700" fetchpriority="high" style="aspect-ratio:9/7"></figure>'
                f'<div class="plate riv rv" style="display:grid;align-content:space-between;gap:22px">{sub}{sos}</div>'
                f'<div class="plate riv rv">{plaque}</div></div></div></section>')

    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in [("services", "Services"), ("reflexes", "Porte claquée"), ("zone", "Zone"), ("contact", "Contact")])
    top = (f'<header class="top"><div class="w"><a class="logo" href="#">{KEY}<span>{e(nom)}</span></a>'
           f'<nav class="nav" aria-label="Sections">{nav}</nav>'
           f'<a class="tc" href="tel:{tel}" aria-label="Appeler le {e(tela)}">{TEL}<em>{e(tela)}</em></a></div></header>')

    tg = "".join(f'<li class="rv" style="transition-delay:{(i % 3) * 70}ms"><a class="tag" href="#contact"><span class="n">N°{i + 1:02d}</span>'
                 f'<h3>{e(a)}</h3><p>{e(b)}</p></a></li>' for i, (a, b) in enumerate(SERVICES))
    services = (f'<section class="sec" id="services"><div class="w"><div class="sh"><p class="m rv" style="color:var(--brt)">Le trousseau</p>'
                f'<h2 class="rv">Ouvrir, remplacer, renforcer.</h2>'
                f'<p class="lead rv">Du dépannage urgent à la sécurisation de votre porte, pour les particuliers comme pour les commerces.</p></div>'
                f'<ul class="tags">{tg}</ul></div></section>')

    rx = "".join(f'<li class="rv"><b>{e(a)}</b><p>{e(b)}</p></li>' for a, b in REFLEXES)
    reflexes = (f'<section class="sec" id="reflexes" style="background:var(--bg2)"><div class="w rg"><div>'
                f'<p class="m rv" style="color:var(--brt)">Porte claquée</p><h2 class="rv" style="margin:12px 0 18px">Avant d\'appeler, trois réflexes.</h2>'
                f'<p class="lead rv" style="margin-bottom:26px">Restez calme : une porte claquée s\'ouvre. Ces gestes évitent d\'abîmer la serrure.</p>{sos}</div>'
                f'<ol class="rx">{rx}</ol></div></section>')

    cb = "".join(f'<li class="riv rv"><span class="d">{i + 1}</span><h3>{e(a)}</h3><p>{F(b)}</p></li>' for i, (a, b) in enumerate(ETAPES))
    score = ""
    if note:
        score = (f'<div class="score riv rv"><p class="n">{e(note)}<small>/5</small></p><p>Note moyenne sur <b>{avis} avis</b> publics Google.<br>'
                 f'<a href="{gq}" target="_blank" rel="noopener">Voir les avis sur Google ↗</a></p></div>')
    etapes = (f'<section class="sec"><div class="w"><div class="sh"><p class="m rv" style="color:var(--brt)">La combinaison</p>'
              f'<h2 class="rv">Quatre crans, pas de surprise.</h2></div><ol class="combo">{cb}</ol>{score}</div></section>')

    vs = d.get("villes") or [ville]
    hk = "".join(f"<li><span>{e(n)}</span></li>" for n in vs)
    zone = (f'<section class="sec" id="zone"><div class="w"><div class="sh"><p class="m rv" style="color:var(--brt)">Zone d\'intervention</p>'
            f'<h2 class="rv">{e(ville)} et {rayon} km autour.</h2>'
            f'<p class="lead rv">Basé à {e(ville)}, {e(nom)} se déplace dans les communes voisines.</p></div><ul class="hooks m rv">{hk}</ul></div></section>')

    fq = "".join(f'<details><summary>{F(a)}</summary><p>{F(b)}</p></details>' for a, b in FAQ)
    faq = (f'<section class="sec"><div class="w rg"><div class="sh"><p class="m rv" style="color:var(--brt)">Questions</p>'
           f'<h2 class="rv">Ce qu\'on nous demande souvent.</h2></div><div class="faq rv">{fq}</div></div></section>')

    chips = "".join(f'<label><input type="radio" name="objet" value="{e(b)}"{" checked" if i == 0 else ""}><span>{e(b)}</span></label>'
                    for i, b in enumerate(BESOINS))
    adr = e(d["adresse"]) if d.get("adresse") else e(lieu)
    contact = (f'<section class="sec" id="contact" style="background:var(--bg2)"><div class="w cg"><div>'
               f'<p class="m rv" style="color:var(--brt)">Contact</p><h2 class="rv" style="margin-top:12px">Un appel suffit.</h2>'
               f'<a class="big rv" href="tel:{tel}">{e(tela)}</a>'
               f'<p class="lead rv">Pour une porte claquée, appelez : c\'est le plus rapide. Pour un devis (serrure, blindage), envoyez votre demande par SMS.</p>'
               f'<div class="plate riv rv" style="margin-top:26px"><dl class="m"><div><dt>Horaires</dt><dd>{horaires}</dd></div>'
               f'<div><dt>Secteur</dt><dd>{adr} · {rayon} km</dd></div><div><dt>Accès</dt><dd><a href="{gq}" target="_blank" rel="noopener">Google Maps ↗</a></dd></div></dl></div></div>'
               f'<form id="demande" class="riv rv" novalidate style="background:var(--bg)"><p class="m" style="color:var(--brt)">Demande par SMS</p>'
               f'<div><label for="f-nom">Votre nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>'
               f'<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div>'
               f'<fieldset><legend>Objet</legend><div class="chips">{chips}</div></fieldset>'
               f'<div><label for="f-msg">Votre porte, votre serrure</label><textarea id="f-msg" name="msg" placeholder="Ex. : porte d\'entrée claquée, clés à l\'intérieur, serrure trois points…"></textarea></div>'
               f'<p class="err" data-err role="alert"></p>'
               f'<button class="b g" type="submit" style="cursor:pointer;font:inherit;font-weight:600">Envoyer par SMS</button>'
               f'<p class="small">Le bouton ouvre votre application SMS avec la demande pré-remplie.</p></form></div></section>')

    foot = (f'<footer><div class="w"><div><b>{e(nom)}</b> · Serrurier à {e(lieu)}</div>'
            f'<p>{e(MENTION)}</p><p class="m">© <span id="yr"></span></p></div></footer>')
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a class="b g" href="tel:{tel}">{TEL}<b>Porte claquée ? Appeler</b></a>'
            f'<a class="b s" href="#contact" aria-label="Demande par SMS">SMS</a></nav>')
    head = tete(f"{nom} — Serrurier à {ville}",
                f"{nom}, serrurier à {ville} : ouverture de porte, changement de serrure, blindage, sécurisation après effraction.",
                POLICES, root + CSS)
    return (f'{head}<body class="v{v}">{top}<main>{hero}{services}{reflexes}{etapes}{zone}{faq}{contact}</main>{foot}{mbar}'
            f'{script_sms(tel, nom)}{REVEAL_JS}</body></html>')
