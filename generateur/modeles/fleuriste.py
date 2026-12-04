"""Fleuriste — « Botanique ».

Vert sauge, rose poudré, crème, terracotta. Cormorant (italique) + Jost.
Formes organiques (arches, galets, cercles), galerie en mosaïque, occasions en cartes douces,
pastille de texte circulaire, brins dessinés au trait, commande par SMS avec choix de l'occasion.
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Cormorant:ital,wght@0,400..600;1,400..600&family=Jost:wght@300..500"

PALETTES = [
    # fond, carte, encre, secondaire, sauge (aplat), vert profond (panneau), rose (aplat), terracotta (texte/bouton)
    dict(bg="#f7f1e8", card="#fffaf3", ink="#2a2b22", mute="#5b5c50", sg="#b7c2a8", sgd="#3f4f38", rs="#efcfc7", tc="#a3462b"),
    dict(bg="#e6ebdf", card="#f5f7f0", ink="#1f2a1d", mute="#4b5848", sg="#c3cfb4", sgd="#2f4030", rs="#ecc4bf", tc="#983f28"),
    dict(bg="#f8e9e4", card="#fdf5f2", ink="#3a2522", mute="#684f4a", sg="#b4c3ab", sgd="#44523f", rs="#f0c8c0", tc="#963c26"),
]

TITRES = [("Des fleurs", "pour dire", "ce qui compte."), ("Un bouquet", "fait", "pour vous."), ("Votre fleuriste", "à {ville},", "avec le cœur.")]

OCCASIONS = [
    ("Mariage", "Bouquet de mariée, décoration, boutonnières. Prenez rendez-vous pour en parler.", "rs"),
    ("Deuil", "Gerbes, couronnes et compositions, avec délicatesse.", "sg"),
    ("Anniversaire", "Un bouquet composé selon ses goûts, l'occasion et votre budget.", "card"),
    ("Entreprise", "Fleurs pour un accueil, un événement ou un cadeau : parlons-en.", "rs"),
]

CREATIONS = [
    ("Bouquets", "Bouquets du jour ou sur mesure, selon votre budget."),
    ("Plantes", "Plantes d'intérieur et d'extérieur."),
    ("Mariages", "Bouquet de mariée, décoration, boutonnières."),
    ("Deuil", "Gerbes, couronnes et compositions."),
    ("Livraison", "Livraison possible : demandez-nous pour votre adresse."),
    ("Cadeaux", "Petites attentions et compositions."),
]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
BRIN = '<svg class="brin" viewBox="0 0 60 120" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" aria-hidden="true"><path d="M30 118C30 80 28 50 33 6"/><path d="M30 92c-10-2-17-10-18-21 10 1 17 9 18 21zM30 74c10-3 16-11 16-22-10 2-16 10-16 22zM31 52c-8-3-13-10-13-19 8 2 13 9 13 19zM32 34c7-3 11-9 11-17-7 2-11 8-11 17z"/><circle cx="33" cy="6" r="3.5"/></svg>'

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:300 17px/1.7 Jost,system-ui,sans-serif;overflow-x:hidden}
img{display:block;max-width:100%}
a{color:inherit}
h1,h2,h3{font-family:Cormorant,Garamond,Georgia,serif;font-weight:500;line-height:.98;margin:0;letter-spacing:-.01em}
h1 em,h2 em,h3 em{font-style:italic;color:var(--tc)}
:focus-visible{outline:2px solid var(--tc);outline-offset:4px;border-radius:4px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.w{max-width:1240px;margin:0 auto;padding:0 20px}
.ey{font:400 13px/1.3 Jost,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--mute);display:inline-flex;align-items:center;gap:10px}
.ey::before{content:"";width:22px;height:1px;background:currentColor}
.ph{overflow:hidden;background:var(--sg)}
.ph img{width:100%;height:100%;object-fit:cover;transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.ph:hover img{transform:scale(1.04)}
.arch{border-radius:999px 999px 18px 18px}
.rond{border-radius:50%}
.galet{border-radius:62% 38% 46% 54%/58% 44% 56% 42%}
.pill{border-radius:999px}
.btn{white-space:nowrap;display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 28px;border-radius:999px;background:var(--tc);color:#fff;text-decoration:none;font:400 16px/1 Jost,sans-serif;letter-spacing:.02em;border:1.5px solid var(--tc);transition:background .3s,color .3s,transform .3s}
.btn:hover{background:transparent;color:var(--tc);transform:translateY(-2px)}
.btn.l{background:transparent;color:var(--ink);border-color:var(--ink)}
.btn.l:hover{background:var(--ink);color:var(--bg)}
.acts{display:flex;flex-wrap:wrap;gap:10px}
.brin{width:44px;height:88px;color:var(--sgd);opacity:.8}
/* en-tête */
.hd{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.hd .w{display:flex;align-items:center;justify-content:space-between;height:66px;gap:14px}
.logo{font:italic 500 26px/1 Cormorant,serif;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.nav{display:none;gap:30px}
.nav a{text-decoration:none;font-size:15px;padding:6px 0;background:linear-gradient(var(--tc),var(--tc)) 0 100%/0 1px no-repeat;transition:background-size .4s}
.nav a:hover{background-size:100% 1px}
.hd .btn{min-height:42px;padding:0 18px;font-size:14px;flex:none}
/* pastille tournante */
.badge{width:124px;height:124px;border-radius:50%;background:var(--card);display:grid;place-items:center;position:relative;color:var(--ink);text-decoration:none;box-shadow:0 10px 30px rgba(60,40,30,.12)}
.badge svg.t{position:absolute;inset:0;animation:tour 22s linear infinite}
.badge text{font:400 10.5px Jost,sans-serif;letter-spacing:.2em;text-transform:uppercase;fill:currentColor}
.badge b{font:italic 500 30px/1 Cormorant,serif;color:var(--tc)}
@keyframes tour{to{transform:rotate(360deg)}}
/* v1 : arche */
.ha{padding:26px 0 60px;position:relative;overflow:hidden}
.ha .w{display:grid;gap:26px;position:relative}
.ha h1{font-size:clamp(54px,9vw,138px);font-weight:400}
.ha h1>span{display:block}
.ha h1>span:nth-child(2){font-style:italic;color:var(--tc);padding-left:.8em}
.ha .ph.arch{aspect-ratio:1/1.05;max-width:440px;width:78%;justify-self:center}
.ha .fig{position:relative;display:grid}
.ha .badge{position:absolute;left:0;bottom:-18px}
.ha .sub{max-width:36ch;margin:0}.hacts{margin-top:26px}
.ha .acts{display:flex;flex-wrap:wrap;gap:10px}
.ha .bulle{display:none}
.blob{position:absolute;border-radius:62% 38% 46% 54%/58% 44% 56% 42%;z-index:-1}
/* v2 : mosaïque */
.hm{padding:30px 0 60px;position:relative;overflow:hidden}
.hm .w{display:grid;gap:34px}
.hm h1{font-size:clamp(58px,7.6vw,128px);font-weight:400}.hm h1>span{white-space:nowrap}
.hm h1>span{display:block}
.hm h1>span:nth-child(2){font-style:italic;color:var(--tc);font-size:.72em;padding-left:1.4em}
.hm h1>span:nth-child(3){font-style:italic}
.hm .sub{max-width:38ch;margin:20px 0 26px}
.cl{position:relative;height:430px}
.cl .ph{position:absolute}
.cl .a{left:0;top:0;width:62%;height:100%}
.cl .b{right:0;top:30px;width:44%;aspect-ratio:1}
.cl .c{right:4%;bottom:0;width:40%;aspect-ratio:1.15}
.cl .badge{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);z-index:2}
/* v3 : grand cadre */
.hg{padding:16px 0 50px;position:relative}
.hg .fr{position:relative;height:56svh;min-height:330px;border-radius:0 0 50% 50%/0 0 18% 18%;overflow:hidden;margin:0 12px}
.hg .fr .ph{position:absolute;inset:0}
.hg .card{background:var(--bg);margin:-90px 20px 0;position:relative;z-index:2;border-radius:200px 200px 24px 24px;padding:46px 22px 30px;text-align:center}
.hg h1{font-size:clamp(50px,8.4vw,128px);font-weight:400}
.hg h1>span{display:block}
.hg h1>span:nth-child(2){font-style:italic;color:var(--tc)}
.hg .sub{max-width:44ch;margin:20px auto 26px}
.hg .acts{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.hg .brin{position:absolute;left:50%;top:-44px;transform:translateX(-50%);width:40px}
.hg .badge{position:absolute;right:26px;top:26px;z-index:3;width:110px;height:110px}
/* défilant */
.mq{background:var(--sgd);color:#f6f1e7;overflow:hidden;padding:16px 0}
.mq div{display:flex;width:max-content;animation:mq 50s linear infinite}
.mq span{font:italic 400 32px/1 Cormorant,serif;white-space:nowrap;padding:0 26px;display:flex;align-items:center;gap:52px}
.mq span::after{content:"✿";font-style:normal;font-size:16px;color:var(--rs)}
@keyframes mq{to{transform:translateX(-50%)}}
/* sections */
section{scroll-margin-top:72px}
.sec{padding:90px 0}
.sh{display:grid;gap:16px;margin-bottom:40px;max-width:760px}
.sh h2{font-size:clamp(44px,6.4vw,92px);font-weight:400}
.sh p{margin:0;color:var(--mute);max-width:48ch}
.occ{display:grid;gap:16px}
.oc{border-radius:180px 180px 26px 26px;padding:54px 24px 28px;text-align:center;display:grid;justify-items:center;gap:10px;text-decoration:none;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.oc:hover{transform:translateY(-6px)}
.oc.rs{background:var(--rs)}.oc.sg{background:var(--sg)}.oc.card{background:var(--card)}
.oc h3{font-size:40px;font-style:italic;font-weight:500}
.oc p{margin:0;font-size:15.5px;color:var(--ink);max-width:28ch}
.oc span{font-size:14px;letter-spacing:.08em;border-bottom:1px solid currentColor;margin-top:8px;padding-bottom:2px}
.oc .brin{width:34px;height:68px;color:var(--ink);opacity:.75}
.mos{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.mos .ph{aspect-ratio:1}
.mos .m1{grid-column:span 2;aspect-ratio:16/10;border-radius:24px}
.mos .m2{border-radius:999px 999px 16px 16px;aspect-ratio:3/4}
.mos .m3{border-radius:50%;align-self:center}
.mos .m4{border-radius:62% 38% 46% 54%/58% 44% 56% 42%}
.mos .m5{border-radius:16px 16px 999px 999px;aspect-ratio:3/4}
.crea{display:grid;gap:40px;margin-top:10px}
.crea ul{list-style:none;margin:0;padding:0}
.crea li{display:grid;grid-template-columns:44px 1fr;gap:2px 10px;padding:18px 0;border-top:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}
.crea li i{font:italic 400 22px/1.2 Cormorant,serif;color:var(--tc);grid-row:span 2}
.crea li strong{font:500 26px/1.1 Cormorant,serif}
.crea li span{color:var(--mute);font-size:15.5px}
.mes{background:var(--sgd);color:#f6f1e7;border-radius:40px;margin:0 12px;padding:70px 0;overflow:hidden;position:relative}
.mes .w{display:grid;gap:40px;align-items:center}
.mes h2{font-size:clamp(44px,6.4vw,92px);font-weight:400}
.mes h2 em{color:var(--rs)}
.mes .ey{color:#d9dccf}
.mes p{color:#e9e6dc}
.mes .ph{aspect-ratio:1;max-width:460px;width:100%;justify-self:center}
.pts{display:grid;gap:0;margin:26px 0 30px}
.pts div{padding:16px 0;border-top:1px solid rgba(246,241,231,.22);display:grid;grid-template-columns:40px 1fr}
.pts b{font:italic 400 24px/1.1 Cormorant,serif;color:var(--rs)}
.pts strong{font-weight:500;display:block}
.pts span{color:#d9dccf;font-size:15.5px}
.mes .btn{background:var(--rs);border-color:var(--rs);color:#2a2b22}
.mes .btn:hover{background:transparent;color:var(--rs)}
.steps{display:grid;gap:18px}
.stp{display:grid;grid-template-columns:76px 1fr;gap:16px;align-items:center}
.stp b{width:76px;height:76px;display:grid;place-items:center;background:var(--rs);border-radius:62% 38% 46% 54%/58% 44% 56% 42%;font:italic 500 34px/1 Cormorant,serif;color:var(--ink)}
.stp:nth-child(even) b{background:var(--sg);border-radius:42% 58% 60% 40%/48% 52% 48% 52%}
.stp strong{font:500 26px/1.1 Cormorant,serif;display:block}
.stp span{color:var(--mute);font-size:15.5px}
.nt{text-align:center;padding:80px 0}
.nt .big{font:italic 400 clamp(110px,18vw,220px)/.85 Cormorant,serif;color:var(--tc);margin:10px 0 0!important;padding-bottom:.14em}
.nt .big small{font-size:.3em;color:var(--ink)}
.nt p{margin:14px auto 22px;max-width:40ch}
.cmd{display:grid;gap:34px}
.cmd .inf h2{font-size:clamp(46px,6.6vw,96px);font-weight:400}
.inf dl{margin:28px 0 0;display:grid;gap:0}
.inf dt{font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--mute);padding-top:16px;border-top:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}
.inf dd{margin:4px 0 16px;font:500 24px/1.25 Cormorant,serif}
.inf dd a.t{font-size:30px;text-decoration:none;white-space:nowrap;color:var(--tc)}
.inf dd small{display:block;font:300 15px/1.5 Jost,sans-serif;color:var(--mute)}
.frm{background:var(--card);border-radius:220px 220px 28px 28px;padding:70px 20px 28px;display:grid;gap:20px;box-shadow:0 20px 60px rgba(60,40,30,.08)}
.frm h3{font-size:36px;font-style:italic;text-align:center;margin-bottom:4px}
.chips{display:flex;flex-wrap:wrap;gap:8px;border:0;margin:0;padding:0;min-width:0}
.chips legend{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--mute);margin-bottom:10px;padding:0}
.chips label{display:inline-flex}
.chips input{position:absolute;opacity:0;width:1px;height:1px}
.chips span{padding:10px 16px;border-radius:999px;border:1px solid color-mix(in srgb,var(--ink) 30%,transparent);font-size:15px;cursor:pointer;transition:background .25s}
.chips input:checked+span{background:var(--sgd);border-color:var(--sgd);color:#f6f1e7}
.chips input:focus-visible+span{outline:2px solid var(--tc);outline-offset:3px}
.f{display:grid;gap:6px}
.f label{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}
.f input,.f textarea{width:100%;font:400 17px/1.4 Jost,sans-serif;color:var(--ink);background:var(--bg);border:1px solid transparent;border-radius:16px;padding:14px 16px;-webkit-appearance:none;appearance:none}
.f textarea{min-height:100px;resize:vertical}
.f input:focus,.f textarea:focus{outline:0;border-color:var(--tc);box-shadow:0 0 0 3px color-mix(in srgb,var(--tc) 22%,transparent)}
.two{display:grid;gap:20px}
[data-err]{color:var(--tc);font-weight:500;margin:0;min-height:1em;text-align:center}
.frm button{cursor:pointer;width:100%;font-family:inherit}
.vil{color:var(--mute);font-size:15px;margin-top:18px}
.ft{padding:60px 0 120px;text-align:center}
.ft .nm{font:italic 400 clamp(46px,8vw,110px)/.95 Cormorant,serif;margin:10px 0 18px;overflow-wrap:anywhere}
.ft p{color:var(--mute);font-size:14px;margin:0 auto 8px;max-width:60ch}
.ft a{white-space:nowrap}
.mbar{position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom));z-index:30;display:grid;grid-template-columns:1fr 1.6fr;gap:6px;background:var(--card);border-radius:999px;padding:6px;box-shadow:0 10px 30px rgba(40,30,20,.22)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:50px;border-radius:999px;text-decoration:none;font-size:15px;color:var(--ink)}
.mbar a+a{background:var(--tc);color:#fff}
.rv{opacity:0;transform:translateY(26px) scale(.98);transition:opacity 1s ease,transform 1s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .w{padding:0 36px}
 .occ{grid-template-columns:1fr 1fr}
 .mos{grid-template-columns:repeat(3,1fr)}
 .mos .m1{grid-column:span 2;grid-row:span 2;aspect-ratio:auto}
 .steps{grid-template-columns:1fr 1fr;gap:30px}
 .two{grid-template-columns:1fr 1fr}
 .frm{padding:80px 40px 36px}
 .cl{height:560px}
 .hg .card{margin:-130px auto 0;max-width:900px;padding:60px 40px 30px}
 .hg .fr{height:68svh;margin:0 24px}
}
@media (min-width:1000px){
 .nav{display:flex}
 .mbar{display:none}
 .ft{padding-bottom:60px}
 .ha{padding:40px 0 80px}
 .ha .w{grid-template-columns:1.35fr .85fr .5fr;align-items:end;gap:36px}
 .ha h1{font-size:clamp(60px,7.2vw,118px)}
 .ha h1{margin-bottom:10px}
 .ha .ph.arch{width:100%;max-width:none;aspect-ratio:3/4.3}
 .ha .bulle{display:block;aspect-ratio:1;width:100%;margin-bottom:24px}
 .ha .side{padding-bottom:10px;font-size:15.5px}
 .ha .badge{left:-62px;bottom:40px}
 .hm .w{grid-template-columns:1fr 1.05fr;align-items:center;gap:40px}
 .hm{padding:40px 0 80px}
 .cl{height:640px}
 .occ{grid-template-columns:repeat(4,1fr)}
 .crea{grid-template-columns:1.25fr 1fr;gap:70px;align-items:start}
 .crea ul{columns:1}
 .mes{margin:0 24px;padding:100px 0}
 .mes .w{grid-template-columns:1fr 1fr;gap:80px}
 .steps{grid-template-columns:repeat(4,1fr)}
 .stp{grid-template-columns:1fr;gap:18px}
 .cmd{grid-template-columns:1fr 1.1fr;gap:70px;align-items:start}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""

JS = """<script>
document.querySelectorAll('[data-occ]').forEach(a=>a.addEventListener('click',()=>{const r=document.querySelector('#demande input[name=objet][value="'+a.dataset.occ+'"]');if(r)r.checked=true}));
</script>"""


def _horaires(d):
    h = (d.get("horaires") or "").strip()
    return e(h) if h else "Horaires à confirmer — appelez-nous"


def page(d):
    v = d.get("v", 0) % 3
    p = PALETTES[v]
    nom, ville, cp = e(d["nom"]), e(d["ville"]), e(d.get("cp") or "")
    tel, tela = e(d["tel"]), e(d["tel_aff"])
    ph = (d.get("photos") or [["", "Bouquet de fleurs"]]) * 7

    def img(i, w, cls="", lazy=True, extra=""):
        lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return f'<div class="ph {cls}"{extra}><img src="{e(photo(ph[i][0], w))}" alt="{e(ph[i][1])}"{lz} decoding="async"></div>'

    t = [x.replace("{ville}", d["ville"]) for x in TITRES[v]]
    h1 = "<h1>" + "".join(f"<span>{e(x)}</span>" for x in t) + "</h1>"
    sub = f"Bouquets sur mesure, plantes, mariages et deuil, à {ville}. Dites-nous pour qui et pour quelle occasion : on compose, vous passez le chercher ou on organise la livraison."
    acts = f'<div class="acts"><a class="btn" href="#commande">Commander un bouquet</a><a class="btn l" href="tel:{tel}">{TEL}{tela}</a></div>'
    badge = f'''<a class="badge" href="#commande" aria-label="Commander un bouquet"><svg class="t" viewBox="0 0 124 124" aria-hidden="true"><defs><path id="cercle" d="M62 62m-47 0a47 47 0 1 1 94 0a47 47 0 1 1-94 0"/></defs><text textLength="292" lengthAdjust="spacing"><textPath href="#cercle" textLength="292">Commander un bouquet · par téléphone · </textPath></text></svg><b>✿</b></a>'''

    if v == 0:
        hero = f'''<section class="ha"><div class="blob" style="background:var(--rs);width:420px;height:380px;right:-120px;top:40px;opacity:.6"></div><div class="w">
<div class="rv"><p class="ey" style="margin:0 0 20px">Fleuriste · {ville}</p>{h1}<div class="hacts">{acts}</div></div>
<div class="fig">{img(0, 1000, "arch", False)}{badge}</div>
<div class="side rv">{img(2, 500, "rond bulle")}<p class="sub">{sub}</p></div></div></section>'''
    elif v == 1:
        hero = f'''<section class="hm"><div class="blob" style="background:var(--sg);width:520px;height:460px;left:-200px;bottom:-160px;opacity:.55"></div><div class="w">
<div class="rv"><p class="ey" style="margin:0 0 20px">Fleuriste · {ville}</p>{h1}<p class="sub">{sub}</p>{acts}</div>
<div class="cl">{img(0, 900, "arch a", False)}{img(2, 600, "rond b")}{img(3, 600, "galet c")}{badge}</div></div></section>'''
    else:
        hero = f'''<section class="hg"><div class="fr">{img(0, 1800, "", False)}</div>
<div class="card rv">{BRIN}<p class="ey" style="margin:0 0 18px;justify-content:center">Fleuriste · {ville}</p>{h1}<p class="sub">{sub}</p>{acts}</div></section>'''

    mq = "".join(f"<span>{x}</span>" for x in ["Anniversaire", "Naissance", "Merci", "Amour", "Mariage", "Deuil", "Juste comme ça", "Plantes"]) * 2
    occ = "".join(f'<a class="oc {c} rv" href="#commande" data-occ="{n}" style="transition-delay:{i * 90}ms">{BRIN}<h3>{n}</h3><p>{dsc}</p><span>Commander</span></a>' for i, (n, dsc, c) in enumerate(OCCASIONS))
    crea = "".join(f'<li><i>{r}.</i><strong>{n}</strong><span>{dsc}</span></li>' for r, (n, dsc) in zip(["i", "ii", "iii", "iv", "v", "vi"], CREATIONS))
    mos = "".join(img(i + 1, 900 if i == 0 else 600, f"m{i + 1} rv") for i in range(5))
    pts = "".join(f'<div><b>{r}</b><p style="margin:0"><strong>{a}</strong><span>{b}</span></p></div>' for r, a, b in [("i.", "Fleurs fraîches", "Choisies avec soin pour chaque composition."), ("ii.", "Conseil personnalisé", "Pour trouver les bonnes fleurs."), ("iii.", "Livraison possible", "Demandez-nous pour l'adresse de la personne.")])
    steps = "".join(f'<div class="stp rv" style="transition-delay:{i * 90}ms"><b>{i + 1}</b><p style="margin:0"><strong>{a}</strong><span>{b}</span></p></div>' for i, (a, b) in enumerate([("Vous appelez", "Ou envoyez-nous un SMS."), ("On compose", "Selon l'occasion et votre budget."), ("Livré ou à emporter", "Vous passez le chercher, ou on en parle."), ("Ça fait plaisir", "Le plus beau moment.")]))
    note = ""
    if d.get("note"):
        q = e(f'{d["nom"]} {d["ville"]} avis')
        note = f'''<section class="nt" id="avis"><div class="w rv"><p class="ey" style="justify-content:center">La note Google</p><p class="big">{e(d["note"])}<small> /5</small></p>
<p>Note moyenne calculée sur {int(d.get("avis") or 0)} avis clients publics.</p><a class="btn l" href="https://www.google.com/search?q={q}" target="_blank" rel="noopener">Lire les avis</a></div></section>'''
    adr = e(d["adresse"]) + ", " if d.get("adresse") else ""
    vil = ", ".join(e(x) for x in (d.get("villes") or [])[1:8])
    vil = f'<p class="vil">Tout près de {vil}.</p>' if vil else ""
    objets = "".join(f'<label><input type="radio" name="objet" value="{x}"{" checked" if i == 0 else ""}><span>{x}</span></label>' for i, x in enumerate(["Bouquet", "Anniversaire", "Mariage", "Deuil", "Entreprise", "Plante"]))
    quand = "".join(f'<label><input type="radio" name="date" value="{x}"{" checked" if i == 1 else ""}><span>{x}</span></label>' for i, x in enumerate(["Aujourd'hui", "Demain", "Plus tard"]))

    corps = f'''{hero}
<div class="mq" aria-hidden="true"><div>{mq}</div></div>
<section class="sec" id="occasions"><div class="w"><div class="sh rv"><p class="ey">Occasions</p><h2>Des fleurs pour <em>chaque moment</em> de la vie.</h2><p>Anniversaire, naissance, amour, merci ou deuil : on compose le bouquet qu'il faut.</p></div>
<div class="occ">{occ}</div></div></section>
<section class="sec" id="creations" style="padding-top:0"><div class="w crea"><div class="mos" aria-label="Illustrations">{mos}</div>
<div class="rv"><p class="ey">Créations</p><h2 style="font-size:clamp(44px,5.6vw,80px);font-weight:400;margin:16px 0 26px">Du bouquet du jour <em>au sur-mesure.</em></h2><ul>{crea}</ul></div></div></section>
<section class="mes" id="mesure"><div class="w"><div class="rv"><p class="ey">Sur mesure</p><h2 style="margin-top:16px">Chaque bouquet est <em>unique.</em></h2>
<p>Dites-nous pour qui, pour quelle occasion et votre budget : on compose un bouquet qui fera vraiment plaisir.</p><div class="pts">{pts}</div><a class="btn" href="#commande">Composer ma demande</a></div>
{img(5, 900, "galet rv")}</div></section>
<section class="sec"><div class="w"><div class="sh rv"><p class="ey">Commander</p><h2>Simple comme <em>un coup de fil.</em></h2></div><div class="steps">{steps}</div></div></section>
{note}
<section class="sec" id="commande" style="padding-top:{"0" if note else "20px"}"><div class="w cmd"><div class="inf rv"><p class="ey">Commande</p><h2 style="margin-top:16px">Commander <em>un bouquet.</em></h2>
<p style="color:var(--mute);max-width:40ch">Appelez pour commander, c'est le plus simple. Vous pouvez aussi nous envoyer votre demande par SMS.</p>
<dl><dt>Téléphone</dt><dd><a class="t" href="tel:{tel}">{tela}</a></dd><dt>Horaires</dt><dd>{_horaires(d)}</dd>
<dt>Boutique</dt><dd>{adr}{cp} {ville}<small><a href="{e(d["maps"])}" target="_blank" rel="noopener">Itinéraire jusqu'à la boutique</a></small></dd></dl>{vil}</div>
<form id="demande" class="frm rv" novalidate><h3>Votre demande</h3>
<fieldset class="chips"><legend>L'occasion</legend>{objets}</fieldset>
<fieldset class="chips"><legend>Pour quand ?</legend>{quand}</fieldset>
<div class="two"><div class="f"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div class="f"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>
<div class="f"><label for="msg">Votre demande</label><textarea id="msg" name="msg" placeholder="Ex. : pour un anniversaire, tons doux, livré vendredi…"></textarea></div>
<p data-err role="alert"></p><button class="btn" type="submit">Envoyer par SMS</button></form></div></section>'''

    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in p.items()) + "}" + CSS
    titre = f'{d["nom"]} — Fleuriste à {d["ville"]} · Bouquets, mariages, deuil'
    desc = f'{d["nom"]}, fleuriste à {d["ville"]} : bouquets, plantes, mariages, deuil. Appelez le {d["tel_aff"]}.'
    return f'''{tete(titre, desc, POLICES, css)}
<body>
<header class="hd"><div class="w"><a class="logo" href="#top" id="top">{nom}</a>
<nav class="nav" aria-label="Sections"><a href="#occasions">Occasions</a><a href="#creations">Créations</a><a href="#mesure">Sur mesure</a><a href="#commande">Boutique</a></nav>
<a class="btn" href="#commande">Commander</a></div></header>
<main>{corps}</main>
<footer class="ft"><div class="w">{BRIN}<p class="nm">{nom}</p><p>Fleuriste à {ville} : bouquets, plantes, mariages, deuil. · <a href="tel:{tel}">{tela}</a></p>
<p>{e(MENTION)} © <span id="yr">2026</span></p></div></footer>
<nav class="mbar" aria-label="Actions rapides"><a href="tel:{tel}">{TEL}Appeler</a><a href="#commande">Commander un bouquet</a></nav>
{script_sms(d["tel"], d["nom"])}{JS}{REVEAL_JS}
</body></html>'''
