"""Coiffeur — « Magazine mode ».

Noir & blanc haute couture + une seule couleur (rose poudré, champagne ou rose sur noir).
Bodoni Moda en très grand (italiques) + Manrope fin. Mise en page de magazine :
couverture / double page / éditorial noir selon la variante, sommaire des prestations,
article avec lettrine, folios, carnet pratique, rendez-vous.
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..800;1,6..96,400..700&family=Manrope:wght@300..600"

PALETTES = [
    # papier, encre, texte secondaire, couleur (aplat), couleur (texte), filet
    dict(paper="#f8f4f1", ink="#121011", mute="#5a5254", acc="#ecc9c3", acct="#8a4549", line="rgba(18,16,17,.16)", inv="#121011", invt="#f8f4f1"),
    dict(paper="#f3eee5", ink="#16130e", mute="#5b5447", acc="#dcc59c", acct="#74551f", line="rgba(22,19,14,.16)", inv="#16130e", invt="#f3eee5"),
    dict(paper="#0e0d0d", ink="#f3eee9", mute="#b9b0aa", acc="#e8bab4", acct="#efc2bc", line="rgba(243,238,233,.2)", inv="#f3eee9", invt="#0e0d0d"),
]

SERVICES = [
    ("Coupe", "Femmes, hommes et enfants, avec shampooing et coiffage."),
    ("Couleur & mèches", "Coloration, mèches, balayage."),
    ("Brushing & coiffage", "Pour tous les jours ou un événement."),
    ("Barbe", "Taille et entretien de la barbe."),
    ("Enfants", "Une coupe rapide, sans stress."),
    ("Soins", "Soins pour des cheveux en forme."),
]

TITRES = [("Une coupe", "qui vous", "ressemble."), ("Envie", "de", "changement ?"), ("Votre salon", "à {ville}.", "Sur rendez-vous.")]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
FL = '<svg viewBox="0 0 40 12" width="34" height="10" aria-hidden="true"><path d="M0 6h37M32 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:300 16px/1.65 Manrope,system-ui,sans-serif;letter-spacing:.005em;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
h1,h2,h3{font-family:"Bodoni Moda",Didot,"Times New Roman",serif;font-weight:500;margin:0;line-height:.95;letter-spacing:-.02em}
em,.it{font-style:italic}
:focus-visible{outline:2px solid var(--acct);outline-offset:3px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.w{max-width:1320px;margin:0 auto;padding:0 20px}
.k{font:500 11px/1.2 Manrope,sans-serif;letter-spacing:.22em;text-transform:uppercase}
.mute{color:var(--mute)}
.ph{background:var(--acc);overflow:hidden;position:relative}
.ph img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.05);transition:filter .8s,transform 1.2s cubic-bezier(.2,.7,.2,1)}
.ph:hover img{filter:grayscale(.2);transform:scale(1.03)}
.btn{display:inline-flex;align-items:center;gap:14px;min-height:52px;padding:0 26px;background:var(--inv);color:var(--invt);text-decoration:none;font:500 12px/1 Manrope,sans-serif;letter-spacing:.2em;text-transform:uppercase;border:1px solid var(--inv);transition:background .3s,color .3s}
.btn:hover{background:transparent;color:var(--ink)}
.btn.o{background:transparent;color:var(--ink);border-color:var(--line)}
.btn.o:hover{border-color:var(--ink)}
.lk{font:500 12px/1 Manrope,sans-serif;letter-spacing:.2em;text-transform:uppercase;text-decoration:none;display:inline-flex;gap:12px;align-items:center;padding:14px 0;border-bottom:1px solid currentColor}
/* en-tête */
.hd{position:sticky;top:0;z-index:20;background:var(--paper);border-bottom:1px solid var(--line)}
.hd .w{display:flex;align-items:center;justify-content:space-between;height:60px;gap:16px}
.logo{font:italic 500 22px/1 "Bodoni Moda",serif;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;letter-spacing:-.01em}
.nav{display:none;gap:34px}
.nav a{font:500 11px/1 Manrope,sans-serif;letter-spacing:.2em;text-transform:uppercase;text-decoration:none;padding:8px 0;border-bottom:1px solid transparent}
.nav a:hover{border-color:currentColor}
.hd .btn{min-height:40px;padding:0 16px;font-size:11px;flex:none}
/* couverture (v1) */
.cov{padding:14px 0 40px;border-bottom:1px solid var(--line)}
.ctop{display:flex;justify-content:space-between;gap:12px;padding-bottom:10px;border-bottom:1px solid var(--ink)}
.ctop span:nth-child(2){display:none}
.mast{font-weight:800;text-transform:uppercase;letter-spacing:-.045em;line-height:.82;text-align:center;margin:16px 0 4px;white-space:nowrap;overflow:hidden}
.cgrid{display:grid;gap:22px;margin-top:22px}
.cph{order:1}.cph .ph{aspect-ratio:3/2}.clines{display:none!important}.cside{order:2}.clines{order:3}
.clines{display:grid;gap:0;border-top:1px solid var(--line)}
.clines a{display:grid;grid-template-columns:42px 1fr;gap:4px 10px;padding:14px 0;border-bottom:1px solid var(--line);text-decoration:none}
.clines b{font:italic 400 26px/1 "Bodoni Moda",serif;grid-row:span 2}
.clines strong{font:500 18px/1.1 "Bodoni Moda",serif}
.clines small{color:var(--mute);font-size:13px}
.cside h1{font-size:clamp(46px,7vw,104px);font-style:italic;font-weight:400}
.cside h1>span{display:block}
.cside h1>span:nth-child(2){padding-left:.9em;font-style:normal}
.cside p{max-width:34ch;margin:18px 0 26px}
/* double page (v2) */
.spread{display:grid;border-bottom:1px solid var(--line)}
.sp-l{padding:34px 20px 30px;display:flex;flex-direction:column;gap:22px;position:relative;z-index:2}
.sp-l h1{font-size:clamp(54px,9.4vw,150px);font-weight:400;line-height:.86}
.sp-l h1>span{display:block}
.sp-l h1>span:nth-child(1){font-style:italic}
.sp-l h1>span:nth-child(2){font-family:Manrope,sans-serif;font-weight:200;font-size:.42em;letter-spacing:.02em;padding:.3em 0 .25em 1.6em;line-height:1}
.sp-l h1>span:nth-child(3){white-space:nowrap}
.sp-l .lead{max-width:38ch}
.sp-r{aspect-ratio:4/5;position:relative}
.sp-r .ph{position:absolute;inset:0}
.folio{display:flex;justify-content:space-between;font:italic 400 14px/1 "Bodoni Moda",serif;color:var(--mute);border-top:1px solid var(--line);padding-top:12px;margin-top:auto}
.tag{position:absolute;left:0;bottom:0;background:var(--acc);color:#121011;padding:14px 18px;font:500 11px/1.4 Manrope,sans-serif;letter-spacing:.2em;text-transform:uppercase;z-index:2}
/* éditorial noir (v3) */
.edito{position:relative;border-bottom:1px solid var(--line);overflow:hidden}
.ed-g{display:grid;gap:0}
.ed-ph{aspect-ratio:1/1;position:relative}
.ed-ph .ph{position:absolute;inset:0}.ed-ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,var(--paper) 97%)}
.ed-t{padding:0 20px 40px;position:relative;z-index:2;margin-top:-92px}
.ed-t h1{font-size:clamp(42px,8.6vw,136px);font-weight:400;line-height:.88}
.ed-t h1>span{display:block}
.ed-t h1>span:nth-child(2){font-style:italic;color:var(--acct)}
.ed-t h1>span:nth-child(3){font-style:italic}
.ed-t p{max-width:40ch;margin:22px 0 28px}
.vert{display:none}
.ed-mini{display:none}.ed-mini .ph{height:100%}
/* sections */
section{scroll-margin-top:64px}
.sec{padding:84px 0}
.shead{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;border-bottom:1px solid var(--ink);padding-bottom:14px;margin-bottom:8px}
.shead h2{font-size:clamp(48px,8vw,120px);font-style:italic;font-weight:400}
.shead .k{text-align:right}
.som li{list-style:none}
.som ol{margin:0;padding:0}
.som a{display:grid;grid-template-columns:56px 1fr;gap:4px 14px;padding:22px 0;border-bottom:1px solid var(--line);text-decoration:none;position:relative}
.som .n{font:italic 400 40px/1 "Bodoni Moda",serif;grid-row:span 2;color:var(--acct)}
.som h3{font-size:clamp(26px,3.4vw,44px);font-weight:500;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.som p{margin:4px 0 0;color:var(--mute);font-size:15px}
.som .pg{display:none}
.som a:hover h3{transform:translateX(14px);font-style:italic}
.art{display:grid;gap:34px}
.art-ph{position:relative}
.art-ph .ph{aspect-ratio:3/4}
.art-ph h2{position:relative;margin-top:-1.2em;font-size:clamp(40px,6vw,86px);font-weight:400;padding-right:10px}
.art-ph h2 em{display:block}
.art-tx .drop::first-letter{float:left;font:400 5.4em/.78 "Bodoni Moda",serif;margin:.06em .1em 0 0;color:var(--acct)}
.art-tx p{margin:0 0 18px}
.pull{font:italic 400 clamp(28px,3.4vw,44px)/1.1 "Bodoni Moda",serif;border-top:1px solid var(--ink);border-bottom:1px solid var(--line);padding:24px 0;margin:28px 0}
.pts{display:grid;gap:0;margin-top:10px}
.pts div{display:grid;grid-template-columns:48px 1fr;padding:16px 0;border-top:1px solid var(--line)}
.pts b{font:italic 400 22px/1.2 "Bodoni Moda",serif;color:var(--acct)}
.pts strong{display:block;font-weight:600}
.pts span{color:var(--mute);font-size:15px}
.strip{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 20px 8px;margin:0 -20px;scrollbar-width:none}
.strip::-webkit-scrollbar{display:none}
.strip figure{margin:0;flex:0 0 78%;scroll-snap-align:start}
.strip .ph{aspect-ratio:4/5}
.strip figcaption{display:flex;gap:10px;font-size:12px;color:var(--mute);padding-top:10px}
.strip figcaption i{font-family:"Bodoni Moda",serif;color:var(--ink)}
.temps{display:grid;gap:0;counter-reset:t}
.temps div{padding:24px 0;border-top:1px solid var(--line);display:grid;grid-template-columns:64px 1fr;align-items:baseline}
.temps b{font:italic 400 34px/1 "Bodoni Moda",serif}
.temps strong{font:500 22px/1.2 "Bodoni Moda",serif;display:block}
.temps span{color:var(--mute);font-size:15px}
.note{background:var(--inv);color:var(--invt);padding:70px 0}
.note .w{display:grid;gap:26px;align-items:end}
.note .big{font:italic 400 clamp(120px,22vw,300px)/.8 "Bodoni Moda",serif;letter-spacing:-.04em}
.note .big small{font-size:.24em;font-style:normal;letter-spacing:0;margin-left:.1em}
.note p{max-width:36ch;margin:0 0 18px}
.note .lk{color:var(--invt)}
.carnet{display:grid;gap:0}
.carnet>div{padding:26px 0;border-bottom:1px solid var(--line)}
.carnet h3{font:italic 400 30px/1 "Bodoni Moda",serif;margin:12px 0 14px}
.carnet p{margin:0 0 10px}
.carnet .tel{font:500 28px/1.1 "Bodoni Moda",serif;text-decoration:none;white-space:nowrap}
.villes{margin-top:26px;font-size:14px;color:var(--mute)}
.villes b{color:var(--ink);font-weight:500}
.rdv{display:grid;gap:40px;padding-top:90px;padding-bottom:90px}
.rdv h2{font-size:clamp(54px,9vw,140px);font-weight:400;line-height:.86}
.rdv h2 em{display:block;color:var(--acct)}
.rdv .lead{max-width:36ch;margin-top:22px}
.f{display:grid;gap:8px}
.f label{font:500 11px/1 Manrope,sans-serif;letter-spacing:.2em;text-transform:uppercase}
.f input,.f select,.f textarea{width:100%;font:400 17px/1.4 Manrope,sans-serif;color:var(--ink);background:transparent;border:0;border-bottom:1px solid var(--ink);padding:10px 0 12px;border-radius:0;-webkit-appearance:none;appearance:none}
.f select{background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:calc(100% - 12px) 55%,calc(100% - 7px) 55%;background-size:5px 5px;background-repeat:no-repeat}
.f select option{color:#121011;background:#fff}
.f textarea{min-height:90px;resize:vertical}
.f input:focus,.f select:focus,.f textarea:focus{outline:0;border-bottom-width:2px}
form{display:grid;gap:26px}
.two{display:grid;gap:26px}
[data-err]{color:var(--acct);font-weight:500;min-height:1em;margin:0}
.ft{border-top:1px solid var(--ink);padding:40px 0 110px}
.ft .nm{font:italic 400 clamp(44px,9vw,140px)/.9 "Bodoni Moda",serif;letter-spacing:-.03em;margin-bottom:26px;overflow-wrap:anywhere}
.ft .row{display:grid;gap:10px;font-size:13px;color:var(--mute)}
.ft a{text-decoration:none;border-bottom:1px solid var(--line)}
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1fr 1.5fr;background:var(--inv);color:var(--invt);padding-bottom:env(safe-area-inset-bottom)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:10px;min-height:58px;text-decoration:none;font:500 12px/1 Manrope,sans-serif;letter-spacing:.18em;text-transform:uppercase}
.mbar a+a{background:var(--acc);color:#121011}
.rv{opacity:0;transform:translateY(22px);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .w{padding:0 40px}
 .ctop span:nth-child(2){display:inline}
 .two{grid-template-columns:1fr 1fr}
 .strip{margin:0;padding:0;overflow:visible;display:grid;grid-template-columns:1.15fr .85fr 1fr;align-items:start}
 .strip figure:nth-child(2){margin-top:90px}
 .strip figure:nth-child(3){margin-top:30px}
 .temps{grid-template-columns:repeat(4,1fr);gap:28px}
 .temps div{display:block}
 .temps b{display:block;margin-bottom:22px;font-size:48px}
 .carnet{grid-template-columns:repeat(3,1fr);gap:40px}
 .som .pg{display:block;position:absolute;right:0;top:28px;font:italic 400 15px/1 "Bodoni Moda",serif;color:var(--mute)}
 .som a{grid-template-columns:110px 1fr 80px}
 .som .n{font-size:64px}
}
@media (min-width:1000px){
 .nav{display:flex}
 .mbar{display:none}
 .ft{padding-bottom:40px}
 .ft .row{grid-template-columns:1fr auto;align-items:end}
 .cgrid{grid-template-columns:.8fr 1.3fr 1.2fr;align-items:end;margin-top:30px}
 .cph,.cside,.clines{order:0}.clines{display:grid!important}.cph .ph{aspect-ratio:4/5}
 .cside{margin-left:-180px;position:relative;z-index:2;padding-bottom:20px}
 .cside h1{text-shadow:0 0 0 var(--paper)}
 .clines{align-self:start}
 .spread{grid-template-columns:1fr 1fr;min-height:calc(100svh - 60px)}
 .spread::after{content:"";position:absolute}
 .sp-l{padding:56px 40px 30px 40px;border-right:1px solid var(--line)}
 .sp-l h1{margin-right:-34%}
 .sp-l h1>span:nth-child(3){mix-blend-mode:normal}
 .sp-r{aspect-ratio:auto}
 .ed-g{grid-template-columns:5fr 7fr;min-height:calc(100svh - 60px)}
 .ed-ph{aspect-ratio:auto}
 .ed-ph::after{background:linear-gradient(90deg,transparent 35%,rgba(14,13,13,.82))}
 .ed-t{margin:0;padding:70px 60px 50px 48px;display:flex;flex-direction:column;justify-content:center}
 .ed-t h1{margin-left:-2em}
 .ed-mini{display:block;position:absolute;right:40px;bottom:40px;width:160px;aspect-ratio:3/4}
 .ed-t p,.ed-t .acts{max-width:40ch}
 .vert{display:block;position:absolute;right:40px;top:70px;writing-mode:vertical-rl;color:var(--mute)}
 .som a{grid-template-columns:150px 1fr 1fr 80px;align-items:center}
 .som .n{grid-row:auto}
 .som p{margin:0}
 .art{grid-template-columns:5fr 6fr;gap:80px;align-items:start}
 .art-ph{position:sticky;top:90px}
 .art-tx{columns:2;column-gap:40px;padding-top:40px}
 .art-tx .pull,.art-tx .pts{column-span:all}
 .note .w{grid-template-columns:auto 1fr}
 .rdv{grid-template-columns:1fr 1fr;gap:80px}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""


def _horaires(d):
    h = (d.get("horaires") or "").strip()
    return e(h) if h else "Horaires à confirmer — appelez-nous"


def page(d):
    v = d.get("v", 0) % 3
    p = PALETTES[v]
    nom, ville, cp = e(d["nom"]), e(d["ville"]), e(d.get("cp") or "")
    tel, tela = e(d["tel"]), e(d["tel_aff"])
    ph = d.get("photos") or [["", "Salon de coiffure"]] * 6
    ph = (ph * 6)[:6]
    def img(i, w, lazy=True):
        lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return f'<div class="ph"><img src="{e(photo(ph[i][0], w))}" alt="{e(ph[i][1])}"{lz} decoding="async"></div>'
    t1, t2, t3 = (x.replace("{ville}", d["ville"]) for x in TITRES[v])
    nw = lambda t: e(t).replace('rendez-vous', '<span style="white-space:nowrap">rendez-vous</span>')
    h1 = f'<h1><span>{nw(t1)}</span><span>{nw(t2)}</span><span>{nw(t3)}</span></h1>'
    sous = f"Salon de coiffure à {ville} : coupe, couleur, brushing et barbe, pour femmes, hommes et enfants. Prenez rendez-vous en un appel."
    acts = f'<div class="acts"><a class="btn" href="tel:{tel}">{TEL}Prendre rendez-vous</a></div>'
    a_note = bool(d.get("note"))

    # ---- haut de page : trois compositions
    if v == 0:
        n = len(d["nom"])
        fs = min(15.5, 142 / max(n, 6))  # vw — le nom remplit la largeur
        lignes = "".join(f'<a href="#prestations"><b>{i:02d}</b><strong>{e(s[0])}</strong><small>{e(s[1])}</small></a>' for i, s in enumerate(SERVICES[:3], 1))
        hero = f'''<section class="cov"><div class="w">
<div class="ctop k"><span>Coiffure · {ville}</span><span>Édition {cp or ville}</span><span>Sur rendez-vous</span></div>
<p class="mast" aria-hidden="true" style="font-family:'Bodoni Moda',serif;font-size:min({fs:.2f}vw,{fs * 14.4:.0f}px)">{nom}</p>
<div class="cgrid"><div class="clines rv">{lignes}</div>
<figure class="cph" style="margin:0">{img(0, 1100, False)}</figure>
<div class="cside rv"><p class="k mute">Coiffeur à {ville}</p>{h1}<p>{sous}</p>{acts}</div></div>
</div></section>'''
    elif v == 1:
        hero = f'''<section class="spread"><div class="sp-l"><p class="k mute">Le salon de {ville}</p>{h1}
<p class="lead">{sous}</p>{acts}<div class="folio"><span>— {nom}</span><span>p. 02</span></div></div>
<div class="sp-r">{img(0, 1400, False)}<span class="tag">Femmes · Hommes · Enfants</span></div></section>'''
    else:
        hero = f'''<section class="edito"><div class="ed-g"><div class="ed-ph">{img(0, 1200, False)}</div>
<div class="ed-t"><p class="k mute" style="margin:0 0 22px">Coiffure · {ville}</p>{h1}<p>{sous}</p>{acts}</div></div>
<span class="vert k">Sur rendez-vous — {ville}</span><div class="ed-mini">{img(1, 500)}</div></section>'''

    som = "".join(f'<li><a href="#rdv"><span class="n">{i:02d}</span><h3>{e(t)}</h3><p>{e(s)}</p><span class="pg">p. {i * 4 + 2:02d}</span></a></li>' for i, (t, s) in enumerate(SERVICES, 1))
    pts = "".join(f'<div><b>{r}</b><p style="margin:0"><strong>{a}</strong><span>{b}</span></p></div>' for r, a, b in [("I", "Diagnostic", "On regarde la nature de vos cheveux."), ("II", "Conseils sur mesure", "Une coupe et une couleur qui vous vont."), ("III", "Résultat soigné", "Et des astuces pour la coiffer chez vous.")])
    strip = "".join(f'<figure class="rv" style="transition-delay:{i * 120}ms">{img(i + 2, 900)}<figcaption><i>Fig. {i + 1}</i><span>{e(ph[i + 2][1])}</span></figcaption></figure>' for i in range(3))
    temps = "".join(f'<div class="rv"><b>{r}</b><p style="margin:0"><strong>{a}</strong><span>{b}</span></p></div>' for r, a, b in [("I", "Vous appelez", "Ou envoyez-nous un SMS."), ("II", "On fixe l'heure", "Selon vos disponibilités."), ("III", "On vous coiffe", "Dans un salon accueillant."), ("IV", "Vous repartez", "Avec le sourire.")])
    note = ""
    if a_note:
        q = e(f'{d["nom"]} {d["ville"]} avis')
        note = f'''<section class="note" id="avis"><div class="w"><p class="big rv">{e(d["note"])}<small>/5</small></p>
<div class="rv"><p class="k" style="margin-bottom:18px">La note Google</p><p>Note moyenne de {e(d["note"])}/5, calculée sur {int(d.get("avis") or 0)} avis clients publics.</p>
<a class="lk" href="https://www.google.com/search?q={q}" target="_blank" rel="noopener">Lire les avis {FL}</a></div></div></section>'''
    adr = e(d["adresse"]) + "<br>" if d.get("adresse") else ""
    villes = ", ".join(e(x) for x in (d.get("villes") or [])[1:9])
    villes = f'<p class="villes"><b>Tout près de</b> — {villes}</p>' if villes else ""
    opts = "".join(f"<option>{x}</option>" for x in ["Coupe", "Couleur", "Brushing", "Barbe", "Enfant", "Autre"])
    quand = "".join(f"<option>{x}</option>" for x in ["Aujourd'hui", "Cette semaine", "Plus tard"])

    corps = f'''{hero}
<section class="sec som" id="prestations"><div class="w"><div class="shead rv"><h2>Sommaire</h2><span class="k mute">Prestations</span></div>
<ol>{som}</ol></div></section>
<section class="sec" id="salon" style="padding-top:0"><div class="w art"><div class="art-ph rv">{img(1, 1000)}<h2>On prend le temps <em>de vous écouter.</em></h2></div>
<div class="art-tx rv"><p class="k mute">L'entretien · Conseil</p><p class="drop">Avant de couper, on parle de ce que vous voulez, de vos cheveux et de votre quotidien. Pour une coupe facile à coiffer chez vous.</p>
<p>Coupe, couleur, brushing ou barbe : chaque rendez-vous commence par un vrai échange, devant le miroir.</p>
<p class="pull">«&nbsp;Avant de couper, on parle.&nbsp;»</p><div class="pts">{pts}</div></div></div></section>
<section class="sec" style="padding-top:0" aria-label="Ambiance"><div class="w"><div class="strip">{strip}</div></div></section>
<section class="sec" style="padding-top:0"><div class="w"><div class="shead rv"><h2>Le <span style="white-space:nowrap">rendez-vous</span></h2><span class="k mute">En quatre temps</span></div><div class="temps">{temps}</div></div></section>
{note}
<section class="sec" id="infos"><div class="w"><div class="shead rv"><h2>Carnet</h2><span class="k mute">Infos pratiques</span></div>
<div class="carnet"><div class="rv"><p class="k mute">Horaires</p><h3>Quand venir</h3><p>{_horaires(d)}</p><p class="mute">Sur rendez-vous de préférence.</p></div>
<div class="rv"><p class="k mute">Adresse</p><h3>{ville}</h3><p>{adr}{cp} {ville}</p><a class="lk" href="{e(d["maps"])}" target="_blank" rel="noopener">Itinéraire {FL}</a></div>
<div class="rv"><p class="k mute">Téléphone</p><h3>Rendez-vous</h3><p><a class="tel" href="tel:{tel}">{tela}</a></p><p class="mute">Le plus rapide pour réserver.</p></div></div>{villes}</div></section>
<section id="rdv"><div class="w rdv"><div class="rv"><p class="k mute">Rendez-vous</p><h2>Prendre <em>rendez-vous.</em></h2>
<p class="lead">Appelez le <a href="tel:{tel}" style="white-space:nowrap">{tela}</a>, c'est le plus rapide. Ou laissez votre demande : elle part par SMS au salon.</p></div>
<form id="demande" class="rv" novalidate><div class="two"><div class="f"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div class="f"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" required></div></div>
<div class="two"><div class="f"><label for="objet">Prestation</label><select id="objet" name="objet">{opts}</select></div>
<div class="f"><label for="date">Quand ?</label><select id="date" name="date">{quand}</select></div></div>
<div class="f"><label for="msg">Précisions</label><textarea id="msg" name="msg" placeholder="Ex. : coupe + couleur, plutôt mardi après-midi…"></textarea></div>
<p data-err role="alert"></p><div><button class="btn" type="submit" style="cursor:pointer">Envoyer ma demande {FL}</button></div></form></div></section>'''

    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in p.items()) + "}" + CSS
    titre = f'{d["nom"]} — Coiffeur à {d["ville"]} · Coupe, couleur, barbe'
    desc = f'{d["nom"]}, coiffeur à {d["ville"]} : coupe, couleur, barbe. Appelez le {d["tel_aff"]}.'
    return f'''{tete(titre, desc, POLICES, css)}
<body>
<header class="hd"><div class="w"><a class="logo" href="#top" id="top">{nom}</a>
<nav class="nav" aria-label="Sections"><a href="#prestations">Prestations</a><a href="#salon">Le salon</a><a href="#infos">Infos</a><a href="#rdv">Rendez-vous</a></nav>
<a class="btn" href="tel:{tel}">RDV<span class="sr"> par téléphone</span></a></div></header>
<main>{corps}</main>
<footer class="ft"><div class="w"><p class="nm">{nom}</p><div class="row"><p style="margin:0">Coiffeur à {ville} : coupe, couleur, brushing, barbe. · <a href="tel:{tel}" style="white-space:nowrap">{tela}</a></p>
<p style="margin:0">{e(MENTION)} © <span id="yr">2026</span></p></div></div></footer>
<nav class="mbar" aria-label="Actions rapides"><a href="#rdv">Écrire</a><a href="tel:{tel}">{TEL}Prendre RDV</a></nav>
{script_sms(d["tel"], d["nom"])}{REVEAL_JS}
</body></html>'''
