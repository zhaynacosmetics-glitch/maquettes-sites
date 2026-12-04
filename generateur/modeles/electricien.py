"""Électricien — direction « Schéma / tableau électrique ».

Graphite + blanc cassé, jaune électrique en accent rare. Space Grotesk + JetBrains Mono.
Grille de plan, repères numérotés, services = disjoncteurs d'un tableau (survol = le module s'allume).
Variantes : 0 graphite (texte | fiche), 1 papier clair (photo | texte, bandeau de cotes), 2 noir chaud ambre
(titre pleine largeur, photo en bandeau + nomenclature).
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@400;500;600;700"

PAL = [
    # graphite / jaune
    dict(bg="#121416", bg2="#191c1f", ink="#f1efe8", mute="#a9adb2", line="rgba(241,239,232,.14)", grid="rgba(241,239,232,.045)",
         acc="#ffd400", on="#121416", pap="#ebe8df", pink="#15171a", pmute="#4f535a", pline="rgba(21,23,26,.16)", th="dark"),
    # papier clair / graphite / jaune
    dict(bg="#ecebe4", bg2="#e2e1d9", ink="#16181b", mute="#50545a", line="rgba(22,24,27,.16)", grid="rgba(22,24,27,.055)",
         acc="#ffd400", on="#16181b", pap="#16181b", pink="#f1efe8", pmute="#a9adb2", pline="rgba(241,239,232,.14)", th="light"),
    # noir chaud / ambre
    dict(bg="#16130f", bg2="#1e1a15", ink="#f4ede0", mute="#b3aa9b", line="rgba(244,237,224,.14)", grid="rgba(244,237,224,.045)",
         acc="#ffb81c", on="#16130f", pap="#f2ead9", pink="#1b1712", pmute="#5a5246", pline="rgba(27,23,18,.16)", th="dark"),
]

H1 = [("Plus de courant ?", "On arrive.", "Électricien à {ville}."),
      ("Une panne ?", "Un appel,", "et la lumière revient."),
      ("Votre électricien", "à {ville}.", "Du tableau à la prise.")]

SERVICES = [
    ("Dépannage électrique", "Coupure, court-circuit, disjoncteur qui saute : on trouve la panne et on la répare."),
    ("Mise aux normes", "Mise en sécurité de votre installation, pour votre tranquillité."),
    ("Tableau électrique", "Remplacement ou création de tableau, ajout de circuits et de protections."),
    ("Éclairage", "Spots, luminaires, éclairage extérieur et détecteurs de présence."),
    ("Prises & circuits", "Ajout de prises, de lignes dédiées et d'interrupteurs."),
    ("Borne de recharge", "Installation d'une borne pour votre voiture électrique."),
    ("Chauffage électrique", "Pose et remplacement de radiateurs et sèche-serviettes."),
    ("Interphone & VMC", "Interphone, visiophone et ventilation."),
]

POINTS = [("Diagnostic complet", "On contrôle le tableau, les protections et la terre."),
          ("Panne localisée", "On trouve le circuit en défaut sans tout démonter."),
          ("Travaux propres", "Câblage soigné, saignées rebouchées, chantier nettoyé.")]

ETAPES = [("Vous appelez", "Décrivez la panne ou le projet."),
          ("On se déplace", "Un électricien vient chez vous, à {ville} et alentour."),
          ("Devis clair", "Les travaux et le prix expliqués avant de commencer."),
          ("C'est réglé", "Installation testée et remise en service.")]

FAQ = [("Intervenez-vous rapidement ?", "Appelez le {tel} : on vous dit tout de suite quand on peut passer."),
       ("Dans quelles communes vous déplacez-vous ?", "À {ville} et dans un rayon d'environ {rayon} km."),
       ("Mon disjoncteur saute, que faire ?", "Débranchez les derniers appareils branchés, puis remontez le disjoncteur. S'il saute encore, laissez-le baissé et appelez-nous."),
       ("Faites-vous des devis ?", "Oui, pour une mise aux normes, un tableau, une borne ou une rénovation. Remplissez le formulaire ou appelez-nous.")]

BESOINS = ["Panne", "Mise aux normes", "Tableau", "Éclairage", "Borne", "Autre"]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
BOLT = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z" fill="currentColor"/></svg>'

CSS = r"""
*,*::before,*::after{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 "Space Grotesk",system-ui,sans-serif;padding-bottom:76px}
img{display:block;max-width:100%;height:auto}a{color:inherit}h1,h2,h3,p{margin:0}
.m{font-family:"JetBrains Mono",ui-monospace,monospace;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.w{width:min(1240px,100% - 32px);margin-inline:auto}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
/* entête */
.top{border-bottom:1px solid var(--line);position:relative;z-index:5;background:var(--bg)}
.top .w{display:flex;align-items:center;gap:20px;min-height:64px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:700;letter-spacing:-.01em;min-width:0}
.logo b{display:grid;place-items:center;flex:none;width:34px;height:34px;background:var(--acc);color:var(--on)}
.logo span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.nav{display:none;gap:4px;margin-left:auto}
.nav a{text-decoration:none;padding:8px 10px;color:var(--mute)}.nav a:hover{color:var(--ink)}
.nav a i{font-style:normal;color:var(--ink);opacity:.5;margin-right:4px}
.tcall{margin-left:auto;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;border:1px solid var(--line);text-decoration:none;font-weight:600;white-space:nowrap}
.tcall:hover{border-color:var(--acc)}
.tcall em{font-style:normal;display:none}
/* hero */
.hero{position:relative;background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:40px 40px;border-bottom:1px solid var(--line)}
.hg{display:grid;gap:28px;padding:34px 0 40px}
.kick{display:flex;flex-wrap:wrap;gap:6px 14px;color:var(--mute)}
.kick span::before{content:"";display:inline-block;width:7px;height:7px;background:var(--acc);margin-right:8px;vertical-align:1px}
h1{font-weight:600;font-size:clamp(2.7rem,12vw,5.6rem);line-height:.94;letter-spacing:-.045em;margin:18px 0 20px}
h1 span{display:block}h1 .a{color:var(--acc)}h1 .c{color:var(--mute);font-size:.5em;letter-spacing:-.025em;margin-top:.35em;line-height:1.05}
[data-th=light] h1 .a{color:var(--ink);background:linear-gradient(transparent 64%,var(--acc) 64%,var(--acc) 92%,transparent 92%);width:fit-content}
.sub{max-width:34em;color:var(--mute);font-size:18px}
.ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.b{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 22px;font-weight:600;text-decoration:none;border:1px solid var(--line);font-size:16px;transition:background .2s,border-color .2s,color .2s}
.b.y{background:var(--acc);color:var(--on);border-color:var(--acc)}
.b.y:hover{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.b.g:hover{border-color:var(--acc)}
.fig{position:relative;border:1px solid var(--line);background:var(--bg2);padding:10px}
.fig::before,.fig::after{content:"";position:absolute;width:14px;height:14px;border:2px solid var(--acc)}
.fig::before{top:-1px;left:-1px;border-right:0;border-bottom:0}.fig::after{bottom:-1px;right:-1px;border-left:0;border-top:0}
.fig img{width:100%;aspect-ratio:4/3;object-fit:cover;filter:grayscale(.25) contrast(1.05);background:var(--bg2)}
.fig figcaption{display:flex;justify-content:space-between;gap:10px;padding:10px 2px 2px;color:var(--mute);font-size:11px}
.spec{display:grid;border-top:1px solid var(--line);margin:0}.v1 .hg .spec{margin-top:34px}
.spec div{display:grid;grid-template-columns:96px 1fr;gap:12px;padding:11px 0;border-bottom:1px solid var(--line)}
.spec dt{color:var(--mute)}.spec dd{margin:0;font-weight:500;overflow-wrap:anywhere}
.spec a{text-decoration:none;border-bottom:1px solid var(--acc)}
.cote{display:flex;align-items:center;gap:10px;color:var(--mute);margin-top:14px}
.cote i{flex:1;height:1px;background:var(--line);position:relative}
.cote i::before,.cote i::after{content:"";position:absolute;top:-5px;width:1px;height:11px;background:var(--mute)}.cote i::after{right:0}
/* sections */
.sec{padding:72px 0;border-bottom:1px solid var(--line)}
.sh{display:grid;gap:14px;margin-bottom:38px}
.sh .m{color:var(--mute)}.sh .m b{color:var(--acc);font-weight:600}
[data-th=light] .sh .m b{color:var(--ink);background:var(--acc);padding:0 4px}
h2{font-weight:600;font-size:clamp(2rem,6.4vw,3.6rem);line-height:1;letter-spacing:-.035em;max-width:16em}
.lead{color:var(--mute);max-width:36em}
/* tableau = services */
.board{background:var(--bg2);border:1px solid var(--line);padding:18px;position:relative}
.board-h{display:flex;justify-content:space-between;gap:12px;color:var(--mute);padding:0 2px 14px;border-bottom:1px dashed var(--line);margin-bottom:16px}
.row{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.mod{display:grid;grid-template-columns:58px 1fr;gap:4px 16px;align-items:start;text-decoration:none;padding:16px;background:var(--bg);border:1px solid var(--line);position:relative;transition:border-color .25s,background .25s;height:100%}
.mod .lab{grid-column:2;color:var(--mute);display:flex;align-items:center;gap:8px}
.led{width:8px;height:8px;border-radius:50%;background:var(--line);transition:background .25s,box-shadow .25s}
.sw{grid-row:1/4;width:46px;height:74px;border:1px solid var(--line);background:var(--bg2);position:relative;align-self:center}
.sw i{position:absolute;left:8px;right:8px;height:30px;bottom:7px;background:var(--mute);transition:transform .3s cubic-bezier(.3,1.4,.5,1),background .25s}
.mod h3{grid-column:2;font-size:19px;font-weight:600;letter-spacing:-.01em;line-height:1.2}
.mod p{grid-column:2;color:var(--mute);font-size:15px;line-height:1.5}
.mod:hover,.mod:focus-visible{border-color:var(--acc)}
.mod:hover .sw i,.mod:focus-visible .sw i{transform:translateY(-23px);background:var(--acc)}
.mod:hover .led,.mod:focus-visible .led{background:var(--acc);box-shadow:0 0 0 4px color-mix(in srgb,var(--acc) 25%,transparent),0 0 14px var(--acc)}
.rail{height:12px;margin:6px 0 16px;background:repeating-linear-gradient(90deg,var(--line) 0 6px,transparent 6px 12px);border-block:1px solid var(--line)}
.board-f{margin-top:14px;color:var(--mute);display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
.board-f a{color:var(--ink)}
/* normes : bande papier */
.paper{background:var(--pap);color:var(--pink);--line:var(--pline);--mute:var(--pmute);--ink:var(--pink)}
.ng{display:grid;gap:40px}
.uni{list-style:none;margin:0;padding:0 0 0 30px;position:relative}
.uni::before{content:"";position:absolute;left:9px;top:8px;bottom:8px;width:2px;background:var(--pink)}
.uni li{position:relative;padding:0 0 28px}
.uni li::before{content:"";position:absolute;left:-28px;top:4px;width:16px;height:16px;border:2px solid var(--pink);background:var(--pap)}
.uni li:nth-child(2)::before{border-radius:50%}
.uni li:last-child{padding-bottom:0}
.uni .m{color:var(--pmute)}.uni b{display:block;font-size:20px;margin:4px 0 2px;letter-spacing:-.01em}
.uni p{color:var(--pmute)}
.proc{border:2px solid var(--pink);padding:22px;margin-top:8px}
.proc h3{font-size:22px;letter-spacing:-.02em;margin:8px 0 14px}
.proc ol{list-style:none;margin:0 0 20px;padding:0;counter-reset:p}
.proc li{counter-increment:p;display:grid;grid-template-columns:42px 1fr;padding:10px 0;border-top:1px solid var(--pline)}
.proc li::before{content:"0" counter(p);font:600 13px/1.9 "JetBrains Mono",monospace}
.paper .b.y{background:var(--pink);color:var(--pap);border-color:var(--pink)}
.paper .b.y:hover{background:var(--acc);color:#121416;border-color:var(--acc)}
/* circuit étapes */
.circ{list-style:none;margin:0;padding:0;display:grid;gap:0;position:relative}
.circ li{position:relative;padding:0 0 30px 46px}
.circ li::before{content:"";position:absolute;left:10px;top:24px;bottom:0;width:2px;background:var(--line)}
.circ li:last-child::before{display:none}
.circ .t{position:absolute;left:0;top:0;width:22px;height:22px;border:2px solid var(--acc);border-radius:50%;background:var(--bg)}
.circ .t::after{content:"";position:absolute;inset:5px;border-radius:50%;background:var(--acc)}
.circ .m{color:var(--mute)}.circ h3{font-size:21px;letter-spacing:-.015em;margin:4px 0}.circ p{color:var(--mute)}
/* mesure (avis) */
.meter{display:grid;gap:20px;align-items:center;border:1px solid var(--line);padding:22px;background:var(--bg2)}
.lcd{font-family:"JetBrains Mono",monospace;font-weight:600;font-size:clamp(4rem,18vw,7.5rem);line-height:1;letter-spacing:-.04em;color:var(--acc);background:var(--bg);border:1px solid var(--line);padding:18px 22px;display:flex;align-items:baseline;gap:10px}
[data-th=light] .lcd{color:var(--ink);background:var(--acc);border-color:var(--acc)}
.lcd small{font-size:.3em;color:var(--mute)}[data-th=light] .lcd small{color:var(--ink)}
.meter p{font-size:19px}.meter .m{color:var(--mute);display:block;margin-bottom:6px}
.meter a{display:inline-block;margin-top:12px}
/* zone */
.zg{display:grid;gap:34px;align-items:start}
.radar{width:100%;max-width:440px;aspect-ratio:1;justify-self:center}
.radar circle{fill:none;stroke:var(--line)}.radar .x{stroke:var(--line)}
.radar .c{fill:var(--acc);stroke:none}.radar text{fill:var(--mute);font:500 11px "JetBrains Mono",monospace;letter-spacing:.06em}
.radar .vn{fill:var(--ink);font:600 15px "Space Grotesk",sans-serif;letter-spacing:0}
.comm{list-style:none;margin:24px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));border-top:1px solid var(--line);border-left:1px solid var(--line)}
.comm li{padding:10px 12px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);font-size:15px;display:flex;gap:10px;align-items:baseline;min-width:0}
.comm li span{overflow-wrap:anywhere}
.comm .m{color:var(--mute);font-size:11px;flex:none}
.comm li:first-child{background:var(--acc);color:var(--on)}.comm li:first-child .m{color:var(--on)}
/* faq */
.faq{border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:56px 1fr 24px;gap:8px;align-items:baseline;padding:20px 0;font-size:19px;font-weight:600;letter-spacing:-.01em}
.faq summary::-webkit-details-marker{display:none}
.faq summary .m{color:var(--mute)}
.faq summary::after{content:"+";font:500 22px "JetBrains Mono",monospace;color:var(--mute);transition:transform .2s}
.faq details[open] summary::after{transform:rotate(45deg);color:var(--acc)}
.faq details p{padding:0 0 22px 64px;color:var(--mute);max-width:44em}
/* contact */
.cg{display:grid;gap:36px}
.big{font-size:clamp(2.2rem,9vw,4.2rem);font-weight:600;letter-spacing:-.04em;line-height:1;text-decoration:none;display:inline-block;margin:10px 0 18px;border-bottom:3px solid var(--acc);padding-bottom:6px;white-space:nowrap}
.info{margin:22px 0 0}
form{border:1px solid var(--line);background:var(--bg2);padding:22px;display:grid;gap:16px}
form .m{color:var(--mute)}
label{display:block;font-weight:500;margin-bottom:6px;font-size:15px}
input,textarea{width:100%;font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:0;padding:13px 14px;min-height:50px}
input:focus,textarea:focus{outline:2px solid var(--acc);outline-offset:0;border-color:var(--acc)}
textarea{min-height:110px;resize:vertical}
fieldset{border:0;margin:0;padding:0}legend{font-weight:500;margin-bottom:8px;font-size:15px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips label{margin:0;position:relative}
.chips input{position:absolute;opacity:0;width:1px;height:1px;min-height:0}
.chips span{display:inline-flex;align-items:center;min-height:42px;padding:0 14px;border:1px solid var(--line);font-size:14px;cursor:pointer;font-family:"JetBrains Mono",monospace}
.chips input:checked+span{background:var(--acc);color:var(--on);border-color:var(--acc)}
.chips input:focus-visible+span{outline:3px solid var(--acc);outline-offset:2px}
.err{color:var(--acc);min-height:1.2em;font-weight:600;font-size:15px}
[data-th=light] .err{color:#a10e0e}
form .b{width:100%;border:0;cursor:pointer;font:inherit;font-weight:600}
.small{font-size:13px;color:var(--mute)}
/* pied */
footer{padding:40px 0 30px;color:var(--mute);font-size:14px}
footer .w{display:grid;gap:14px}
footer b{color:var(--ink);font-size:16px}
/* barre mobile */
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:20;display:grid;grid-template-columns:1.5fr 1fr;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--line)}
.mbar a{min-height:52px;font-size:15px;padding:0 12px}
/* révélation */
.rv{opacity:0;transform:translateY(14px);transition:opacity .6s ease,transform .6s ease}.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .row{grid-template-columns:repeat(2,1fr)}
 .ng{grid-template-columns:1fr 1fr;gap:56px}
 .meter{grid-template-columns:auto 1fr;gap:34px;padding:30px}
 .cg{grid-template-columns:1fr 1fr;gap:56px}
 .tcall em{display:inline}
}
@media (min-width:1000px){
 body{padding-bottom:0}.mbar{display:none}
 .nav{display:flex}.tcall{margin-left:12px}
 .hg{grid-template-columns:7fr 5fr;gap:56px;padding:64px 0 72px;align-items:end}
 .v1 .hg{grid-template-columns:5fr 7fr;align-items:center}.v1 .fig{order:-1}
 .v1 .fig img{aspect-ratio:4/5}
 .v2 .hg{grid-template-columns:1fr 1.25fr .9fr;align-items:start}.v2 h1{grid-column:1/-1;font-size:clamp(4rem,8.6vw,8.4rem);margin:10px 0 0}
 .v2 .kick{grid-column:1/-1}.v2 .fig img{aspect-ratio:16/10}
 .sec{padding:110px 0}
 .sh{grid-template-columns:260px 1fr;align-items:start;gap:28px;margin-bottom:54px}
 .row{grid-template-columns:repeat(4,1fr)}
 .mod{grid-template-columns:1fr;grid-template-rows:auto 92px auto 1fr;gap:12px;padding:18px 16px 20px}
 .mod .lab{grid-column:1;justify-content:space-between}
 .sw{grid-row:auto;justify-self:center;width:50px;height:84px}
 .sw i{height:34px}.mod:hover .sw i,.mod:focus-visible .sw i{transform:translateY(-34px)}
 .mod h3,.mod p{grid-column:1}
 .circ{grid-template-columns:repeat(4,1fr);gap:24px}
 .circ li{padding:46px 0 0}
 .circ li::before{left:22px;right:-24px;top:10px;bottom:auto;width:auto;height:2px}
 .zg{grid-template-columns:1.2fr 1fr;gap:64px}
 footer .w{grid-template-columns:1fr 2fr auto;align-items:end}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""


def page(d):
    v = d.get("v", 0) % 3
    P = PAL[v]
    nom, ville, cp = d["nom"], d["ville"], d.get("cp", "")
    tel, tela = d["tel"], d["tel_aff"]
    rayon = d.get("rayon", 25)

    def F(t):
        return e(t.replace("{ville}", ville).replace("{rayon}", str(rayon)).replace("{nom}", nom).replace("{tel}", tela)).replace(" ?", "\u00a0?").replace(" :", "\u00a0:")

    ph = d.get("photos") or [["", "Électricien au travail"]]
    p0 = ph[0]
    root = ":root{" + ";".join(f"--{k}:{val}" for k, val in P.items() if k != "th") + "}"
    note = d.get("note")
    avis = d.get("avis", 0)
    horaires = e(d["horaires"]) if d.get("horaires") else "Horaires à confirmer — appelez-nous"
    gq = "https://www.google.com/search?q=" + e((nom + " " + ville).replace(" ", "+"))

    # ---------- haut de page
    h = H1[v]
    titre = f'<h1 class="rv"><span>{F(h[0])}</span><span class="a">{F(h[1])}</span><span class="c">{F(h[2])}</span></h1>'
    kick = f'<p class="kick m rv"><span>Électricien</span><span>{e(ville)} {e(cp)}</span><span>Rayon {rayon} km</span></p>'
    texte = (f'<p class="sub rv">Dépannage, mise aux normes, tableau électrique, éclairage et rénovation, '
             f'à {e(ville)} et dans les communes voisines.</p>'
             f'<div class="ctas rv"><a class="b y" href="tel:{tel}">{TEL}Appeler le {e(tela)}</a>'
             f'<a class="b g" href="#contact">Demander un devis →</a></div>')
    lignes = [("Réf.", e(nom)), ("Zone", f"{e(ville)} + {rayon} km"), ("Clients", "Particuliers &amp; pros"),
              ("Ligne", f'<a href="tel:{tel}">{e(tela)}</a>')]
    if note:
        lignes.append(("Avis", f"{e(note)}/5 · {avis} avis Google"))
    spec = '<dl class="spec m">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in lignes) + "</dl>"
    fig = (f'<figure class="fig rv" style="margin:0"><img src="{photo(p0[0], 1100)}" alt="{e(p0[1])}" width="1100" height="825" fetchpriority="high">'
           f'<figcaption class="m"><span>Fig. 01</span><span>Photo d\'illustration</span></figcaption></figure>')
    cote = f'<div class="cote m rv" aria-hidden="true"><span>{e(ville)}</span><i></i><span>{rayon} km</span></div>'
    if v == 0:
        hero = f'<div class="hg"><div>{kick}{titre}{texte}</div><div>{fig}{spec}</div></div>'
    elif v == 1:
        hero = f'<div class="hg"><div>{kick}{titre}{texte}{spec}</div>{fig}</div>'
    else:
        hero = f'{"" }<div class="hg">{kick}{titre}<div>{texte}{cote}</div>{fig}<div class="rv">{spec}</div></div>'

    nav = "".join(f'<a href="#{a}"><i>{i:02d}</i>{b}</a>' for i, (a, b) in enumerate(
        [("services", "Tableau"), ("normes", "Mise aux normes"), ("zone", "Zone"), ("contact", "Devis")], 1))
    top = (f'<header class="top"><div class="w"><a class="logo" href="#"><b>{BOLT}</b><span>{e(nom)}</span></a>'
           f'<nav class="nav m" aria-label="Sections">{nav}</nav>'
           f'<a class="tcall" href="tel:{tel}" aria-label="Appeler le {e(tela)}">{TEL}<em>{e(tela)}</em></a></div></header>')

    # ---------- tableau (services)
    mods = "".join(
        f'<li class="rv" style="transition-delay:{(i % 4) * 60}ms"><a class="mod" href="#contact">'
        f'<span class="sw" aria-hidden="true"><i></i></span>'
        f'<span class="lab m">C{i + 1}<span class="led" aria-hidden="true"></span></span>'
        f'<h3>{e(a)}</h3><p>{e(b)}</p></a></li>' for i, (a, b) in enumerate(SERVICES))
    r1, r2 = mods.split("</li>")[:4], mods.split("</li>")[4:8]
    board = (f'<div class="board rv"><div class="board-h m"><span>Tableau · {e(nom)}</span><span aria-hidden="true">C1 — C{len(SERVICES)}</span></div>'
             f'<ul class="row">{"</li>".join(r1)}</li></ul><div class="rail" aria-hidden="true"></div>'
             f'<ul class="row">{"</li>".join(r2)}</li></ul>'
             f'<div class="board-f m"><span>Survolez un module</span><a href="#contact">Un besoin ? Écrivez-nous</a></div></div>')
    services = (f'<section class="sec" id="services"><div class="w"><div class="sh"><p class="m rv"><b>§ 01</b> Services</p>'
                f'<div><h2 class="rv">Toute votre électricité, du dépannage à la rénovation.</h2>'
                f'<p class="lead rv" style="margin-top:16px">Un seul interlocuteur pour la panne urgente comme pour les travaux, '
                f'chez les particuliers comme chez les professionnels.</p></div></div>{board}</div></section>')

    # ---------- normes
    uni = "".join(f'<li class="rv"><span class="m">Q{i + 1}</span><b>{e(a)}</b><p>{e(b)}</p></li>' for i, (a, b) in enumerate(POINTS))
    normes = (f'<section class="sec paper" id="normes"><div class="w ng"><div>'
              f'<p class="m rv" style="color:var(--pmute)">§ 02 — Mise aux normes</p>'
              f'<h2 class="rv" style="margin:14px 0 18px">Une installation sûre, sans mauvaise surprise.</h2>'
              f'<p class="lead rv">Disjoncteur qui saute, prises qui chauffent, vieux tableau à fusibles ? Une installation fatiguée '
              f'peut être dangereuse. On fait le point et on la remet en sécurité.</p>'
              f'<div class="proc rv"><p class="m">Procédure · disjoncteur qui saute</p><h3>Avant d\'appeler :</h3><ol>'
              f'<li>Débranchez les derniers appareils branchés.</li><li>Remontez le disjoncteur.</li>'
              f'<li>S\'il saute encore, laissez-le baissé et appelez-nous.</li></ol>'
              f'<a class="b y" href="tel:{tel}">{TEL}J\'ai une panne, j\'appelle</a></div></div>'
              f'<div><p class="m rv" style="color:var(--pmute);margin-bottom:22px">Schéma d\'intervention</p><ul class="uni">{uni}</ul></div></div></section>')

    # ---------- circuit (étapes)
    circ = "".join(f'<li class="rv" style="transition-delay:{i * 80}ms"><span class="t" aria-hidden="true"></span><span class="m">T{i + 1}</span>'
                   f'<h3>{e(a)}</h3><p>{F(b)}</p></li>' for i, (a, b) in enumerate(ETAPES))
    etapes = (f'<section class="sec"><div class="w"><div class="sh"><p class="m rv"><b>§ 03</b> Déroulé</p>'
              f'<h2 class="rv">Un appel, et on s\'occupe de tout.</h2></div><ol class="circ">{circ}</ol></div></section>')

    # ---------- mesure (avis) — seulement si note connue
    mesure = ""
    if note:
        mesure = (f'<section class="sec" id="avis"><div class="w"><div class="meter rv"><div class="lcd" aria-hidden="true">{e(note)}<small>/5</small></div>'
                  f'<div><span class="m">Mesure · avis Google</span><p>Note moyenne de <b>{e(note)}/5</b> sur <b>{avis} avis</b> publics Google.</p>'
                  f'<a class="b g" href="{gq}" target="_blank" rel="noopener">Lire les avis sur Google ↗</a></div></div></div></section>')

    # ---------- zone
    vs = d.get("villes") or [ville]
    comm = "".join(f'<li><span class="m">Z{i + 1:02d}</span><span>{e(n)}</span></li>' for i, n in enumerate(vs))
    radar = (f'<svg class="radar rv" viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="190"/><circle cx="200" cy="200" r="127"/>'
             f'<circle cx="200" cy="200" r="64"/><path class="x" d="M200 0v400M0 200h400"/><circle class="c" cx="200" cy="200" r="7"/>'
             f'<text class="vn" x="214" y="192">{e(ville)}</text><text x="206" y="18">{rayon} KM</text>'
             f'<text x="206" y="81">{round(rayon * 2 / 3)} KM</text><text x="206" y="144">{round(rayon / 3)} KM</text></svg>')
    zone = (f'<section class="sec" id="zone"><div class="w zg"><div><p class="m rv" style="color:var(--mute)"><b style="color:var(--acc)">§ 04</b> Zone d\'intervention</p>'
            f'<h2 class="rv" style="margin:14px 0 18px">{e(ville)} et {rayon} km autour.</h2>'
            f'<p class="lead rv">Basé à {e(ville)}, {e(nom)} intervient dans les communes voisines.</p>'
            f'<ul class="comm rv">{comm}</ul></div>{radar}</div></section>')

    # ---------- faq
    faq = "".join(f'<details><summary><span class="m">Q.{i + 1:02d}</span><span>{F(a)}</span></summary><p>{F(b)}</p></details>'
                  for i, (a, b) in enumerate(FAQ))
    faq = (f'<section class="sec"><div class="w"><div class="sh"><p class="m rv"><b>§ 05</b> Questions</p>'
           f'<div><h2 class="rv" style="margin-bottom:30px">Questions fréquentes.</h2><div class="faq rv">{faq}</div></div></div></div></section>')

    # ---------- contact
    chips = "".join(f'<label><input type="radio" name="objet" value="{e(b)}"{" checked" if i == 0 else ""}><span>{e(b)}</span></label>'
                    for i, b in enumerate(BESOINS))
    adr = e(d["adresse"]) if d.get("adresse") else f"{e(ville)} {e(cp)}"
    contact = (f'<section class="sec" id="contact" style="border-bottom:0"><div class="w cg"><div>'
               f'<p class="m rv" style="color:var(--mute)"><b style="color:var(--acc)">§ 06</b> Contact</p>'
               f'<h2 class="rv" style="margin:14px 0 14px">Une panne ? Un projet ?</h2>'
               f'<p class="lead rv">Pour une panne, appelez directement : c\'est le plus rapide. Pour un devis, envoyez votre demande par SMS en 30 secondes.</p>'
               f'<a class="big rv" href="tel:{tel}">{e(tela)}</a>'
               f'<dl class="spec m info rv"><div><dt>Horaires</dt><dd>{horaires}</dd></div><div><dt>Adresse</dt><dd>{adr}</dd></div>'
               f'<div><dt>Accès</dt><dd><a href="{e(d.get("maps", "#"))}" target="_blank" rel="noopener">Itinéraire ↗</a></dd></div></dl></div>'
               f'<form id="demande" class="rv" novalidate><p class="m">Demande de devis · réponse par téléphone</p>'
               f'<div><label for="f-nom">Votre nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>'
               f'<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div>'
               f'<fieldset><legend>Objet</legend><div class="chips">{chips}</div></fieldset>'
               f'<div><label for="f-msg">Décrivez le problème</label><textarea id="f-msg" name="msg" placeholder="Ex. : le disjoncteur saute dès que j\'allume le four…"></textarea></div>'
               f'<p class="err" data-err role="alert"></p>'
               f'<button class="b y" type="submit">Envoyer par SMS →</button>'
               f'<p class="small">Le bouton ouvre votre application SMS avec la demande pré-remplie.</p></form></div></section>')

    foot = (f'<footer><div class="w"><div><b>{e(nom)}</b><br>Électricien à {e(ville)}</div>'
            f'<p>{e(MENTION)}</p><p class="m">© <span id="yr"></span></p></div></footer>')
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a class="b y" href="tel:{tel}">{TEL}Appeler</a>'
            f'<a class="b g" href="#contact">Devis SMS</a></nav>')

    head = tete(f"{nom} — Électricien à {ville}",
                f"{nom}, électricien à {ville} : dépannage, mise aux normes, tableau électrique, éclairage, borne de recharge.",
                POLICES, root + CSS)
    return (f'{head}<body data-th="{P["th"]}" class="v{v}">{top}<main><section class="hero"><div class="w">{hero}</div></section>'
            f'{services}{normes}{etapes}{mesure}{zone}{faq}{contact}</main>{foot}{mbar}'
            f'{script_sms(tel, nom)}{REVEAL_JS}</body></html>')
