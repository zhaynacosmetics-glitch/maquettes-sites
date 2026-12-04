"""Menuisier — « Établi ».

Chêne clair, noyer, crème, vert sapin. Newsreader (serif éditorial) + Work Sans.
Veinage du bois en fond (SVG très discret), croquis d'assemblages (tenon/mortaise, queue d'aronde,
mi-bois) en SVG, services en « liste de débit » (repères A1…A6), réglet gradué, galerie en bandeau.
v0 : panneau noyer + photo emboîtés par un tenon · v1 : une de magazine + bandeau panoramique ·
v2 : fond noyer et trois planches photo en escalier.
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400..500&family=Work+Sans:wght@400;500;600"

PALETTES = [
    # fond, carte, encre, secondaire, chêne (aplat), noyer (panneau), sapin (bouton), clair sur noyer
    dict(bg="#f4ede1", card="#fbf7f0", ink="#2b2119", mute="#5d4f43", oak="#dcc39c", wal="#4a3426", fir="#1f4a3a", lt="#ecd6b0"),
    dict(bg="#eceee6", card="#f8f9f4", ink="#1c2620", mute="#4b584e", oak="#d3bb93", wal="#1f3b30", fir="#7a4625", lt="#e8d2a4"),
    dict(bg="#f2e8d9", card="#fbf6ee", ink="#2a1c14", mute="#62503f", oak="#d0b082", wal="#2f2017", fir="#2b5a44", lt="#e6c592"),
]

TITRES = [
    ("Le bois,", "fait", "à votre mesure."),
    ("Menuiserie", "sur mesure", "à {ville}."),
    ("Du croquis", "à la pose,", "un seul artisan."),
]

SERVICES = [
    ("Sur-mesure", "Meubles, bibliothèques, dressings : dessinés pour votre pièce, à la bonne cote."),
    ("Portes", "Portes intérieures et d'entrée, pose, ajustage et remplacement."),
    ("Fenêtres", "Fenêtres et volets : remplacement, pose et réglages."),
    ("Escaliers", "Escalier neuf, rénovation de marches, garde-corps et main courante."),
    ("Placards", "Placards et rangements qui exploitent chaque recoin, sous pente compris."),
    ("Agencement", "Cuisine, bureau, commerce : un agencement pensé avec vous."),
]

ETAPES = [
    ("Prise de cotes", "On vient mesurer chez vous et on écoute ce que vous voulez."),
    ("Croquis & devis", "Un dessin simple et un devis clair, avant de commencer."),
    ("Fabrication", "Le bois est débité, assemblé et fini avec soin."),
    ("Pose", "Installation chez vous, réglages et vérifications ensemble."),
]

TEL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
FL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'

# veinage du bois : quelques courbes très claires, répétées
VEINE = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='160' fill='none' "
         "stroke='%23ffffff' stroke-opacity='.06' stroke-width='1.2'%3E%3Cpath d='M0 20c80-14 140 16 210 4s150-18 210-2'/%3E"
         "%3Cpath d='M0 48c70 8 130-14 200-6s160 22 220 4'/%3E%3Cpath d='M0 78c90-20 150 26 230 10s130-14 190-4'/%3E"
         "%3Cpath d='M0 104c60 10 120-6 180 2s170 12 240-6'/%3E%3Cellipse cx='300' cy='132' rx='34' ry='9'/%3E"
         "%3Cellipse cx='300' cy='132' rx='18' ry='4'/%3E%3Cpath d='M0 140c110-12 200 10 266-6M340 136c30-6 60-4 80 0'/%3E%3C/svg%3E\")")

# croquis d'assemblages (décor)
SK_TENON = '''<svg viewBox="0 0 220 150" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true">
<path d="M20 40h70v90H20z"/><path d="M20 40l18-14h70L90 40M90 40l18-14v90l-18 14"/><path d="M48 60h14v40H48z" stroke-dasharray="3 3"/><path d="M52 33h14" />
<path d="M130 74h60v28h-60z"/><path d="M130 74l14-10h60l-14 10M190 74l14-10v28l-14 10"/><path d="M106 80h24v16h-24zM106 80l8-6h24"/>
<path d="M100 88H74" stroke-dasharray="2 4"/><path d="M78 84l-5 4 5 4"/></svg>'''
SK_ARONDE = '''<svg viewBox="0 0 220 150" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true">
<path d="M24 30h80v26l-8 0 6 22H82l6-22H64l6 22H50l6-22H40l6 22H26l6-22h-8z"/>
<path d="M24 98h12l-6 22h20l-6-22h16l-6 22h20l-6-22h16l-6 22h20l-6-22h12v34H24z" opacity=".9"/>
<path d="M130 40h66v90h-66z"/><path d="M130 40h66" /><path d="M130 62l10 0-6 18h22l-6-18h18l-6 18h22l-6-18h12" stroke-dasharray="3 3"/>
<path d="M64 84v8" stroke-dasharray="2 3"/></svg>'''
SK_MIBOIS = '''<svg viewBox="0 0 220 150" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true">
<path d="M14 66h110v14H82v14H14z"/><path d="M14 66l14-12h110l-14 12M124 66l14-12v14l-14 12"/>
<path d="M150 30h28v54h-14v-54" /><path d="M150 30v108h28V84" /><path d="M150 30l12-10h28l-12 10M178 30l12-10v108l-12 10"/>
<path d="M124 80h26" stroke-dasharray="2 4"/><path d="M144 76l5 4-5 4"/></svg>'''

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.65 "Work Sans",system-ui,sans-serif;overflow-x:hidden}
img{display:block;max-width:100%}
a{color:inherit}
h1,h2,h3{font-family:Newsreader,Georgia,serif;font-weight:400;line-height:1;margin:0;letter-spacing:-.02em}
h1 em,h2 em{font-style:italic}
:focus-visible{outline:2px solid var(--fir);outline-offset:3px}
.w{max-width:1260px;margin:0 auto;padding:0 20px}
.ey{font:500 12px/1.3 "Work Sans",sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--mute);margin:0}
.ey b{color:var(--ink);font-weight:600}
.ph{overflow:hidden;background:var(--oak);position:relative}
.ph img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.ph:hover img{transform:scale(1.035)}
.grain{background-color:var(--wal);background-image:VEINE;color:var(--card)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 24px;background:var(--fir);color:#fff;text-decoration:none;font:500 15px/1 "Work Sans",sans-serif;letter-spacing:.02em;border:1.5px solid var(--fir);border-radius:2px;transition:background .25s,color .25s,gap .25s;white-space:nowrap}
.btn:hover{gap:16px}
.btn.l{background:transparent;color:inherit;border-color:currentColor}
.btn.l:hover{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.grain .btn.l:hover{background:var(--card);color:var(--wal);border-color:var(--card)}
.acts{display:flex;flex-wrap:wrap;gap:10px}
/* réglet gradué */
.regle{height:22px;border-top:1.5px solid currentColor;background:repeating-linear-gradient(90deg,currentColor 0 1px,transparent 1px 10px) 0 0/100% 7px no-repeat,repeating-linear-gradient(90deg,currentColor 0 1.5px,transparent 1.5px 50px) 0 0/100% 14px no-repeat;opacity:.55}
/* en-tête */
.hd{border-bottom:1px solid color-mix(in srgb,var(--ink) 16%,transparent);background:var(--bg);position:sticky;top:0;z-index:20}
.hd .w{display:flex;align-items:center;justify-content:space-between;gap:14px;height:64px}
.logo{display:flex;align-items:baseline;gap:10px;text-decoration:none;min-width:0}
.logo b{font:500 22px/1 Newsreader,Georgia,serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.logo small{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute);display:none}
.nav{display:none;gap:28px;font-size:15px}
.nav a{text-decoration:none;padding:4px 0;border-bottom:1px solid transparent}
.nav a:hover{border-color:currentColor}
.hd .btn{min-height:40px;padding:0 16px;font-size:14px;flex:none}
/* héros communs */
.h1t{font-size:clamp(46px,10.5vw,112px);line-height:.94}
.h1t span{display:block}
.h1t{overflow-wrap:break-word;hyphens:manual}
.lead{font-size:18px;max-width:42ch;margin:22px 0 28px}
.nt{display:inline-flex;align-items:center;gap:8px;font-size:14px;margin-top:22px}
.nt b{font:500 22px/1 Newsreader,serif}
/* v0 : tenon */
.h0{display:grid;grid-template-columns:1fr}
.h0 .ph{aspect-ratio:4/3.2}
.h0 .pan{position:relative;z-index:2;padding:56px 20px 48px}
.h0 .pan::before{content:"";position:absolute;left:24px;top:-26px;width:88px;height:27px;background:inherit;background-position:0 0;border-radius:1px 1px 0 0}
.h0 .pan::after{content:"";position:absolute;left:24px;top:0;width:88px;border-top:1.5px dashed color-mix(in srgb,var(--lt) 70%,transparent)}
.h0 .ey,.h2x .ey{color:var(--lt)}
.h0 .lead,.h2x .lead{color:color-mix(in srgb,var(--card) 88%,var(--wal))}
.h0 .h1t em,.h2x .h1t em{color:var(--lt)}
.h0 .btn,.h2x .btn{background:var(--lt);border-color:var(--lt);color:var(--wal)}
.h0 .btn.l,.h2x .btn.l{background:transparent;color:var(--lt);border-color:var(--lt)}
.h0 .cote{display:flex;align-items:center;gap:10px;margin-top:34px;font:italic 15px/1 Newsreader,serif;color:var(--lt)}
.h0 .cote::before,.h0 .cote::after{content:"";height:1px;flex:1;background:currentColor;opacity:.5}
/* v1 : une */
.h1x{padding:34px 0 0}
.h1x .mast{display:flex;justify-content:space-between;gap:12px;border-bottom:1.5px solid var(--ink);padding-bottom:10px;margin-bottom:26px}
.h1x .h1t em{color:var(--fir)}
.h1x .cols{display:grid;gap:10px}
.h1x .lead{margin-top:0}
.h1x .regle{margin:34px 0 0;color:var(--ink)}
.h1x .pano{aspect-ratio:16/10;margin-top:0}
.h1x .leg{display:flex;justify-content:space-between;gap:12px;font-size:13px;color:var(--mute);padding:10px 0 0}
/* v2 : planches */
.h2x{padding:52px 0 64px;overflow:hidden}
.h2x .gr{display:grid;gap:40px}
.h2x .pl{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;align-items:start}
.h2x .pl .ph{aspect-ratio:1/2.3;outline:1px solid color-mix(in srgb,var(--lt) 35%,transparent);outline-offset:5px}
.h2x .pl .ph:nth-child(2){margin-top:34px}
.h2x .pl .ph:nth-child(3){margin-top:68px}
/* sections */
.sec{padding:84px 0}
.sh{display:grid;gap:16px;margin-bottom:40px}
.sh h2,.h2{font-size:clamp(38px,6.4vw,68px)}
.sh h2 em,.h2 em{color:var(--fir)}
.sh p{margin:0;max-width:48ch;color:var(--mute)}
/* liste de débit */
.deb{border-top:1.5px solid var(--ink)}
.deb li{list-style:none;display:grid;grid-template-columns:44px 1fr;gap:4px 14px;padding:22px 6px;border-bottom:1px solid color-mix(in srgb,var(--ink) 22%,transparent);position:relative;transition:background .3s}
.deb li::after{content:"";position:absolute;left:0;bottom:-1px;height:2px;width:0;background:var(--fir);transition:width .6s cubic-bezier(.2,.7,.2,1)}
.deb li:hover{background:color-mix(in srgb,var(--oak) 30%,transparent)}
.deb li:hover::after{width:100%}
.deb .rp{font:500 12px/1.9 "Work Sans",sans-serif;letter-spacing:.12em;color:var(--mute);grid-row:span 2}
.deb h3{font-size:clamp(28px,4vw,42px)}
.deb p{margin:0;color:var(--mute);max-width:52ch}
.deb ul{padding:0;margin:0}
.thd{display:none}
/* croquis */
.cro{background:var(--card);border-block:1px solid color-mix(in srgb,var(--ink) 14%,transparent)}
.cro .gr{display:grid;gap:44px}
.sk{display:grid;gap:14px;grid-template-columns:1fr}
.sk figure{margin:0;padding:20px;border:1px solid color-mix(in srgb,var(--ink) 18%,transparent);background:repeating-linear-gradient(0deg,transparent 0 23px,color-mix(in srgb,var(--oak) 35%,transparent) 23px 24px);color:var(--wal)}
.sk svg{width:100%;height:auto;max-height:150px}
.sk figcaption{display:flex;justify-content:space-between;gap:10px;font:italic 18px/1.2 Newsreader,serif;color:var(--ink);margin-top:10px}
.sk figcaption small{font:500 11px/1.6 "Work Sans",sans-serif;font-style:normal;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
/* bandeau galerie */
.band{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 20px 14px;scrollbar-width:thin}
.band .ph{flex:0 0 78%;aspect-ratio:4/5;scroll-snap-align:start}
.band .ph:nth-child(even){aspect-ratio:5/4;align-self:end}
/* étapes */
.et{display:grid;gap:0;counter-reset:et}
.et li{list-style:none;padding:22px 0 22px 64px;position:relative;border-top:1px solid color-mix(in srgb,var(--card) 25%,transparent)}
.et li::before{counter-increment:et;content:counter(et,decimal-leading-zero);position:absolute;left:0;top:18px;font:italic 400 36px/1 Newsreader,serif;color:var(--lt)}
.et h3{font-size:26px;margin-bottom:6px}
.et p{margin:0;color:color-mix(in srgb,var(--card) 82%,var(--wal))}
.et ol{padding:0;margin:0}
.grain .h2 em{color:var(--lt)}
.grain .ey{color:var(--lt)}
/* note */
.av{display:flex;flex-wrap:wrap;align-items:center;gap:18px 28px;padding:34px 0;border-block:1.5px solid var(--ink)}
.av .big{font:400 clamp(64px,10vw,110px)/.9 Newsreader,serif;margin:0}
.av .big small{font-size:.35em;color:var(--mute)}
.av p{margin:0;max-width:34ch}
/* zone */
.zn{display:grid;gap:30px}
.zn .vl{font:italic 400 clamp(22px,3vw,30px)/1.45 Newsreader,serif;margin:0}
.zn .vl span{white-space:nowrap}
.zn .vl span+span::before{content:"· ";color:var(--mute)}
/* contact */
.ct{display:grid;gap:34px}
.ct dl{margin:24px 0 0;display:grid;gap:0}
.ct dt{font:500 12px/1 "Work Sans",sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--mute);padding-top:16px}
.ct dd{margin:6px 0 0;padding-bottom:16px;border-bottom:1px solid color-mix(in srgb,var(--ink) 18%,transparent);font-size:18px}
.ct dd .t{font:500 30px/1.1 Newsreader,serif;text-decoration:none}
.ct dd small{display:block;font-size:14px;margin-top:4px}
.frm{background:var(--card);padding:26px 20px;border:1px solid color-mix(in srgb,var(--ink) 18%,transparent);position:relative}
.frm::before{content:"";position:absolute;inset:8px;border:1px dashed color-mix(in srgb,var(--ink) 18%,transparent);pointer-events:none}
.frm h3{font-size:30px;margin-bottom:4px}
.frm .sub{margin:0 0 18px;color:var(--mute);font-size:15px}
.f{display:grid;gap:6px;margin-bottom:14px;position:relative}
.f label,legend{font-size:14px;font-weight:500}
.f input,.f textarea{width:100%;font:inherit;font-size:16px;color:var(--ink);background:var(--bg);border:0;border-bottom:1.5px solid var(--ink);padding:12px 12px;border-radius:0}
.f textarea{min-height:110px;resize:vertical}
.f input:focus,.f textarea:focus{outline:2px solid var(--fir);outline-offset:0}
.two{display:grid;gap:0 14px}
fieldset{border:0;padding:0;margin:0 0 16px;min-width:0}
.ch{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.ch label{position:relative}
.ch input{position:absolute;opacity:0;inset:0}
.ch span{display:inline-block;padding:9px 14px;border:1px solid color-mix(in srgb,var(--ink) 40%,transparent);font-size:14px;cursor:pointer;transition:background .2s}
.ch input:checked+span{background:var(--wal);color:var(--card);border-color:var(--wal)}
.ch input:focus-visible+span{outline:2px solid var(--fir);outline-offset:2px}
[data-err]{color:#9b2c1c;font-weight:500;min-height:1.2em;margin:0 0 10px}
.frm .btn{width:100%;position:relative}
/* pied */
.ft{padding:56px 0 120px;font-size:14px}
.ft .nm{font:400 clamp(34px,6vw,64px)/1 Newsreader,serif;margin:0 0 16px}
.ft p{margin:0 0 8px;color:color-mix(in srgb,var(--card) 80%,var(--wal))}
.ft a{color:var(--lt)}
/* barre mobile */
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1fr 1fr;background:var(--wal);padding:8px 8px calc(8px + env(safe-area-inset-bottom));gap:8px;box-shadow:0 -6px 24px rgba(30,20,10,.25)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:50px;text-decoration:none;font-weight:600;font-size:15px;color:var(--card);border:1px solid color-mix(in srgb,var(--lt) 50%,transparent)}
.mbar a+a{background:var(--lt);color:var(--wal);border-color:var(--lt)}
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s,transform .8s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .logo small{display:inline}
 .sk{grid-template-columns:repeat(3,1fr)}
 .two{grid-template-columns:1fr 1fr}
 .band .ph{flex-basis:38%}
 .h1x .cols{grid-template-columns:1.5fr 1fr;align-items:end}
 .deb li{grid-template-columns:80px 1fr 1.2fr;align-items:baseline;padding:26px 10px}
 .deb .rp{grid-row:auto}
 .thd{display:grid;grid-template-columns:80px 1fr 1.2fr;gap:14px;padding:0 10px 10px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}
}
@media (min-width:1000px){
 .w{padding:0 40px}
 .nav{display:flex}
 .h0{grid-template-columns:1fr 1.1fr;min-height:calc(100vh - 64px);max-height:860px}
 .h0 .ph{aspect-ratio:auto;order:2}
 .h0 .pan{padding:80px 64px 60px 40px;display:flex;flex-direction:column;justify-content:center}
 .h0 .pan::before{left:auto;right:-30px;top:44%;width:31px;height:96px;border-radius:0 1px 1px 0}
 .h0 .pan::after{left:auto;right:0;top:44%;width:0;height:96px;border-top:0;border-right:1.5px dashed color-mix(in srgb,var(--lt) 70%,transparent)}
 .h0 .pan>div{max-width:560px;margin-left:auto}
 .h1x{padding-top:48px}
 .h2x{padding:90px 0}
 .h2x .gr{grid-template-columns:1.05fr 1fr;align-items:center;gap:60px}
 .sh{grid-template-columns:1.3fr 1fr;align-items:end;gap:40px}
 .cro .gr{grid-template-columns:.8fr 1.6fr;align-items:center}
 .sk{grid-template-columns:1fr 1fr 1fr}
 .band{padding:0 40px 14px}
 .band .ph{flex-basis:27%}
 .etg{display:grid;grid-template-columns:1fr 1.3fr;gap:60px}
 .ct{grid-template-columns:1fr 1.05fr;gap:70px}
 .frm{padding:40px}
 .zn{grid-template-columns:1fr 1.3fr;align-items:start}
 .mbar{display:none}
 .ft{padding-bottom:60px}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
""".replace("VEINE", VEINE)


def _horaires(d):
    h = (d.get("horaires") or "").strip()
    return e(h) if h else "Horaires à confirmer — appelez-nous"


def page(d):
    v = d.get("v", 0) % 3
    p = PALETTES[v]
    nom, ville, tel, tela = e(d["nom"]), e(d["ville"]), e(d["tel"]), e(d["tel_aff"])
    ph = d.get("photos") or [["", "Atelier de menuiserie"]]

    def img(i, w, cls="", lazy=True):
        x = ph[i % len(ph)]
        lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return f'<div class="ph {cls}"><img src="{e(photo(x[0], w))}" alt="{e(x[1])}"{lz} decoding="async"></div>'

    t = [x.replace("{ville}", d["ville"]) for x in TITRES[v]]
    h1 = f'<h1 class="h1t"><span>{e(t[0])}</span><span><em>{e(t[1])}</em></span><span>{e(t[2])}</span></h1>'
    lead = f'<p class="lead">Menuisier à {ville} : meubles et rangements sur mesure, portes, fenêtres, escaliers, placards et agencement. On mesure, on dessine, on fabrique, on pose.</p>'
    acts = f'<div class="acts"><a class="btn" href="tel:{tel}">{TEL}Appeler {tela}</a><a class="btn l" href="#devis">Demander un devis</a></div>'
    nt = ""
    if d.get("note"):
        nt = f'<p class="nt"><b>{e(d["note"])}</b>/5 · {int(d.get("avis") or 0)} avis Google</p>'

    if v == 0:
        hero = f'''<section class="h0">{img(0, 1600, "", False)}<div class="pan grain"><div>
<p class="ey">Menuiserie · <b style="color:inherit">{ville}</b></p><div style="height:22px"></div>{h1}{lead}{acts}{nt}
<p class="cote">sur mesure, à la cote près</p></div></div></section>'''
    elif v == 1:
        hero = f'''<section class="h1x"><div class="w"><div class="mast"><p class="ey">Menuisier · <b>{ville}</b></p><p class="ey">Devis sur place</p></div>
<div class="cols">{h1}<div>{lead}{acts}{nt}</div></div><div class="regle" aria-hidden="true"></div></div>
<div class="w">{img(0, 2000, "pano", False)}<p class="leg"><span>Illustration</span><span>Sur-mesure · Portes · Fenêtres · Escaliers</span></p></div></section>'''
    else:
        hero = f'''<section class="h2x grain"><div class="w gr"><div><p class="ey">Menuisier à {ville}</p><div style="height:22px"></div>{h1}{lead}{acts}{nt}</div>
<div class="pl">{img(0, 700, "", False)}{img(1, 700)}{img(2, 700)}</div></div></section>'''

    deb = "".join(f'<li><span class="rp">A{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(SERVICES))
    sk = "".join(f'<figure>{s}<figcaption>{n}<small>{c}</small></figcaption></figure>' for s, n, c in
                 [(SK_TENON, "Tenon &amp; mortaise", "Croquis 1"), (SK_ARONDE, "Queue d'aronde", "Croquis 2"), (SK_MIBOIS, "Mi-bois", "Croquis 3")])
    band = "".join(img(i, 900) for i in range(1, len(ph) + 1))
    et = "".join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in ETAPES)

    av = ""
    if d.get("note"):
        q = e(f'{d["nom"]} {d["ville"]} avis')
        av = f'''<div class="w"><div class="av rv"><p class="big">{e(d["note"])}<small> /5</small></p><p>Note moyenne sur Google, calculée sur {int(d.get("avis") or 0)} avis publics.</p>
<a class="btn l" href="https://www.google.com/search?q={q}" target="_blank" rel="noopener">Lire les avis</a></div></div>'''

    vl = " ".join(f"<span>{e(x)}</span>" for x in (d.get("villes") or [d["ville"]])[:12])
    lieu = " ".join(x for x in [e(d.get("adresse") or ""), e(d.get("cp") or ""), ville] if x)
    besoins = "".join(f'<label><input type="radio" name="objet" value="{x}"{" checked" if i == 0 else ""}><span>{x}</span></label>'
                      for i, x in enumerate(["Sur-mesure", "Porte", "Fenêtre", "Escalier", "Placard", "Agencement"]))

    corps = f'''{hero}
<section class="sec" id="ouvrages"><div class="w"><div class="sh rv"><div><p class="ey">Liste de débit</p><h2 style="margin-top:14px">Six ouvrages, <em>un même soin.</em></h2></div>
<p>Du placard sous l'escalier à l'agencement complet d'une pièce : dites-nous ce que vous avez en tête, on vous dit comment le faire.</p></div>
<div class="thd" aria-hidden="true"><span>Repère</span><span>Ouvrage</span><span>Détail</span></div><ul class="deb rv">{deb}</ul></div></section>
<section class="sec cro" id="atelier"><div class="w gr"><div class="rv"><p class="ey">Carnet d'atelier</p><h2 class="h2" style="margin:14px 0 18px">Le métier, <em>c'est l'assemblage.</em></h2>
<p style="color:var(--mute);margin:0;max-width:40ch">Essences, finitions, quincaillerie : on choisit ensemble selon votre projet, l'usage et votre budget.</p></div>
<div class="sk rv">{sk}</div></div></section>
<section class="sec" style="padding-bottom:60px" aria-label="Illustrations"><div class="w"><div class="sh rv" style="margin-bottom:26px"><h2>Le bois, <em>de près.</em></h2><p>Images d'illustration. Faites défiler.</p></div></div>
<div class="band" tabindex="0" aria-label="Galerie d'illustrations, défilement horizontal">{band}</div></section>
{av}
<section class="sec grain" id="methode"><div class="w etg"><div class="rv"><p class="ey">Méthode</p><h2 class="h2" style="margin-top:14px">Mesurer deux fois, <em>couper une fois.</em></h2></div><ol class="et rv">{et}</ol></div></section>
<section class="sec" id="zone"><div class="w zn"><div class="rv"><p class="ey">Zone d'intervention</p><h2 class="h2" style="margin-top:14px">{ville} et <em>{int(d.get("rayon") or 25)} km</em> autour.</h2></div>
<div class="rv"><p class="vl">{vl}</p><p style="margin-top:20px"><a href="{e(d["maps"])}" target="_blank" rel="noopener">Voir sur la carte</a></p></div></div></section>
<section class="sec" id="devis" style="padding-top:0"><div class="w"><div class="regle" aria-hidden="true" style="margin-bottom:60px"></div><div class="ct">
<div class="rv"><p class="ey">Contact</p><h2 class="h2" style="margin-top:14px">Parlons de <em>votre projet.</em></h2>
<p style="color:var(--mute);max-width:42ch">Le plus simple : un appel. Ou décrivez votre besoin, la demande part par SMS et on vous rappelle.</p>
<dl><dt>Téléphone</dt><dd><a class="t" href="tel:{tel}">{tela}</a></dd><dt>Horaires</dt><dd>{_horaires(d)}</dd>
<dt>Atelier</dt><dd>{lieu}<small><a href="{e(d["maps"])}" target="_blank" rel="noopener">Itinéraire</a></small></dd></dl></div>
<form id="demande" class="frm rv" novalidate><h3>Demande de devis</h3><p class="sub">Trois lignes suffisent, on vous rappelle.</p>
<fieldset><legend>Ouvrage</legend><div class="ch">{besoins}</div></fieldset>
<div class="two"><div class="f"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div class="f"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>
<div class="f"><label for="msg">Votre projet</label><textarea id="msg" name="msg" placeholder="Ex. : un placard sous pente de 2,40 m dans une chambre…"></textarea></div>
<p data-err role="alert"></p><button class="btn" type="submit">Envoyer par SMS {FL}</button></form></div></div></section>'''

    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in p.items()) + "}" + CSS
    titre = f'{d["nom"]} — Menuisier à {d["ville"]} · Sur-mesure, portes, fenêtres, escaliers'
    desc = f'{d["nom"]}, menuisier à {d["ville"]} : sur-mesure, portes, fenêtres, escaliers, placards, agencement. Appelez le {d["tel_aff"]}.'
    return f'''{tete(titre, desc, POLICES, css)}
<body>
<header class="hd"><div class="w"><a class="logo" href="#top" id="top"><b>{nom}</b><small>Menuisier</small></a>
<nav class="nav" aria-label="Sections"><a href="#ouvrages">Ouvrages</a><a href="#atelier">Atelier</a><a href="#methode">Méthode</a><a href="#zone">Zone</a></nav>
<a class="btn" href="#devis">Devis</a></div></header>
<main>{corps}</main>
<footer class="ft grain"><div class="w"><p class="nm">{nom}</p><p>Menuisier à {ville} : sur-mesure, portes, fenêtres, escaliers, placards, agencement. · <a href="tel:{tel}">{tela}</a></p>
<p>{e(MENTION)} © <span id="yr">2026</span></p></div></footer>
<nav class="mbar" aria-label="Actions rapides"><a href="tel:{tel}">{TEL}Appeler</a><a href="#devis">Devis {FL}</a></nav>
{script_sms(d["tel"], d["nom"])}{REVEAL_JS}
</body></html>'''
