"""Garage — « Bon d'atelier ».

Asphalte anthracite, jaune signalisation ou rouge course, bandes diagonales.
Barlow Condensed italique grasse + Barlow. Les prestations sont une fiche d'intervention
à cocher qui EST le formulaire de rendez-vous ; voyants de tableau de bord pour le diagnostic ;
plaque d'immatriculation ; bandeau défilant façon marquage au sol.
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

POLICES = "family=Barlow+Condensed:ital,wght@0,600;0,700;0,800;1,600;1,700;1,800&family=Barlow:wght@400;500;600"

PALETTES = [
    # fond, panneau, texte, secondaire, couleur, texte sur couleur, couleur en texte, papier du bon, filet
    dict(bg="#15171a", pan="#1f2226", ink="#f2f2ee", mute="#a9adb3", acc="#ffcc00", onacc="#111111", acct="#ffcc00", paper="#f4f1e8", line="rgba(242,242,238,.14)"),
    dict(bg="#111214", pan="#1c1e21", ink="#f4f4f1", mute="#a7abb0", acc="#d90f0a", onacc="#ffffff", acct="#ff5a52", paper="#f2f2ef", line="rgba(244,244,241,.14)"),
    dict(bg="#e9e8e3", pan="#dcdbd5", ink="#141518", mute="#55585e", acc="#ffc400", onacc="#111111", acct="#141518", paper="#ffffff", line="rgba(20,21,24,.16)"),
]

SERVICES = [
    ("Entretien & révision", "Révision constructeur, vidange, filtres, niveaux."),
    ("Freinage", "Plaquettes, disques, liquide de frein."),
    ("Pneus", "Montage, équilibrage, parallélisme."),
    ("Diagnostic", "Lecture des codes défaut et recherche de panne."),
    ("Climatisation", "Recharge et contrôle de la clim."),
    ("Batterie & démarrage", "Test et remplacement de batterie."),
    ("Préparation contrôle technique", "On vérifie avant le passage."),
    ("Embrayage & distribution", "Réparations mécaniques plus lourdes."),
]

TITRES = [("Votre voiture", "entre de", "bonnes mains."), ("Entretien.", "Réparation.", "Sans surprise."), ("Votre garage", "à {ville}.", "De confiance.")]

TEL = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
CAL = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="3" y="5" width="18" height="16"/><path d="M3 10h18M8 3v4M16 3v4M8 15h3"/></svg>'

_V = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"'
VOYANTS = [
    ("Moteur", f'<svg {_V}><path d="M3 10v5M3 12.5h2M5 9h2V7h6v2h3l2 2h2v-2h1v7h-1v-2h-2l-2 3H8l-3-3V9z"/></svg>'),
    ("Batterie", f'<svg {_V}><rect x="3" y="7" width="18" height="12"/><path d="M6 7V5h3v2M15 7V5h3v2M6.5 13h3M8 11.5v3M14.5 13h3"/></svg>'),
    ("Huile", f'<svg {_V}><path d="M2 11h3l2-2h5l2 2 7-3-5 8H6l-1-2H2zM20 14.5c0 1 .7 1.8 1.5 1.8"/><path d="M9 9V7M7.5 7h3"/></svg>'),
    ("Freins", f'<svg {_V}><circle cx="12" cy="12" r="6"/><path d="M4.5 6.5a9 9 0 0 0 0 11M19.5 6.5a9 9 0 0 1 0 11M12 9v3.5M12 15v.1"/></svg>'),
    ("Température", f'<svg {_V}><path d="M12 3v11M12 14a2.5 2.5 0 1 0 .1 0M12 6h3M12 9h3M3 19c2 1.5 4-1.5 6 0s4 1.5 6 0 4-1.5 6 0"/></svg>'),
    ("Pneus", f'<svg {_V}><path d="M6 6.5C3.5 9.5 3.5 15 6 18h12c2.5-3 2.5-8.5 0-11.5M12 8v5M12 15.5v.1M7 18.5v2M10 18.5v2M14 18.5v2M17 18.5v2"/></svg>'),
]

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.55 Barlow,system-ui,sans-serif;overflow-x:hidden}
img{display:block;max-width:100%}
a{color:inherit}
h1,h2,h3,.c{font-family:"Barlow Condensed","Arial Narrow",sans-serif;font-style:italic;font-weight:800;text-transform:uppercase;line-height:.88;letter-spacing:-.01em;margin:0}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.w{max-width:1280px;margin:0 auto;padding:0 18px}
.hz{height:10px;background:repeating-linear-gradient(-45deg,var(--acc) 0 14px,#111 14px 28px)}
.lab{font:700 13px/1.2 "Barlow Condensed",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:0 24px;font:800 italic 20px/1 "Barlow Condensed",sans-serif;text-transform:uppercase;letter-spacing:.02em;text-decoration:none;border:2px solid var(--acc);background:var(--acc);color:var(--onacc);clip-path:polygon(0 0,100% 0,calc(100% - 12px) 100%,0 100%);padding-right:34px;transition:transform .2s}
.btn:hover{transform:translateX(4px)}
.btn.g{background:transparent;color:var(--ink);border-color:var(--ink);clip-path:none;padding-right:24px}
/* en-tête */
.hd{position:sticky;top:0;z-index:20;background:var(--bg);border-bottom:1px solid var(--line)}
.hd .w{display:flex;align-items:center;justify-content:space-between;height:64px;gap:14px}
.logo{display:flex;flex-direction:column;text-decoration:none;min-width:0}
.logo b{font:800 italic 24px/1 "Barlow Condensed",sans-serif;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.logo small{font:600 11px/1.3 Barlow,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.nav{display:none;gap:28px}
.nav a{font:700 15px/1 "Barlow Condensed",sans-serif;letter-spacing:.1em;text-transform:uppercase;text-decoration:none;padding:8px 0;border-bottom:2px solid transparent}
.nav a:hover{border-color:var(--acc)}
.hd .btn{min-height:42px;font-size:16px;padding:0 26px 0 14px;flex:none}
/* plaque */
.plq{display:inline-flex;align-items:stretch;height:52px;background:#fff;color:#111;border:2px solid #111;border-radius:6px;overflow:hidden;box-shadow:0 0 0 2px #fff;max-width:100%}
.plq i,.plq u{display:flex;flex-direction:column;align-items:center;justify-content:center;width:30px;background:#0b3fa8;color:#fff;font:700 13px/1 Barlow,sans-serif;font-style:normal;text-decoration:none;flex:none}
.plq i::before{content:"";width:12px;height:12px;border-radius:50%;border:2px dotted #ffd400;margin-bottom:3px}
.plq span{display:flex;align-items:center;padding:0 14px;font:700 30px/1 "Barlow Condensed",sans-serif;letter-spacing:.04em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
/* v1 : photo plein cadre */
.h0{position:relative;min-height:calc(100svh - 74px);display:flex;align-items:flex-end;overflow:hidden;background:var(--pan)}
.h0 .bgp{position:absolute;inset:0}
.h0 .bgp img{width:100%;height:100%;object-fit:cover}
.h0::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,11,12,.35) 0%,rgba(10,11,12,.55) 40%,rgba(10,11,12,.94) 100%)}
.h0 .w{position:relative;z-index:2;width:100%;padding-top:120px;padding-bottom:42px}
.h0 h1{font-size:clamp(54px,8.6vw,140px);color:#f4f4f1}
.h0 h1 span{display:block}
.h0 h1 span:nth-child(2){color:var(--acct);-webkit-text-stroke:0}
.h0 .sub{color:#e2e3e5;max-width:46ch;margin:20px 0 26px}
.h0 .lab{color:#c9ccd0}
.h0 .plq{margin-bottom:22px}
.acts{display:flex;flex-wrap:wrap;gap:12px}
.h0 .btn.g{color:#f4f4f1;border-color:#f4f4f1}
/* v2 : diagonale */
.h1x{display:grid;background:var(--bg);overflow:hidden;position:relative}
.h1x .ph{position:relative;aspect-ratio:16/10;clip-path:polygon(0 0,100% 0,100% 82%,0 100%);background:var(--pan)}
.h1x .ph img{width:100%;height:100%;object-fit:cover}
.h1x .tx{padding:6px 18px 44px;position:relative}
.h1x h1{font-size:clamp(56px,8.2vw,136px)}
.h1x h1 span{display:block}
.h1x h1 span:nth-child(3){color:var(--acct)}
.h1x .sub{color:var(--mute);max-width:44ch;margin:18px 0 26px}
.band{position:absolute;z-index:3;background:var(--acc);height:26px;width:160%;left:-30%;top:calc(min(62.5vw,9999px) - 40px);transform:rotate(-7deg);display:flex;align-items:center;gap:0;overflow:hidden}
.band::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 22px,rgba(0,0,0,.85) 22px 34px);transform:skewX(-30deg)}
/* v3 : le bon */
.h2x{background:var(--bg);padding:34px 0 50px;position:relative;overflow:hidden}
.h2x::before{content:"";position:absolute;right:-150px;top:-88px;width:300px;height:120px;background:repeating-linear-gradient(-45deg,var(--acc) 0 22px,#111 22px 44px);transform:rotate(-8deg);opacity:.95}
.h2x .w{display:grid;gap:30px;position:relative}
.h2x h1{font-size:clamp(56px,7.6vw,128px)}
.h2x h1>span{white-space:nowrap}
.h2x h1 span{display:block}
.h2x h1 span:nth-child(2){color:var(--bg);-webkit-text-stroke:2px var(--ink);paint-order:stroke}
.h2x .sub{color:var(--mute);max-width:44ch;margin:18px 0 26px}
.or{background:var(--paper);color:#141518;border:2px solid #141518;box-shadow:10px 10px 0 #141518;position:relative;font-size:15px}
.or header{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:14px 16px;border-bottom:2px solid #141518;background:var(--acc);color:#111}
.or header b{font:800 italic 22px/1 "Barlow Condensed",sans-serif;text-transform:uppercase}
.or header small{font:700 12px/1 Barlow,sans-serif;letter-spacing:.12em}
.or dl{margin:0;display:grid;grid-template-columns:auto 1fr}
.or dt,.or dd{margin:0;padding:11px 16px;border-bottom:1px dashed #9a9c9f}
.or dt{font:700 13px/1.4 "Barlow Condensed",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#4a4d52}
.or dd{font-weight:600;min-width:0;overflow-wrap:anywhere}
.or .chk{display:flex;flex-wrap:wrap;gap:6px 14px}
.or .chk span::before{content:"☐ ";font-weight:400}
.or .chk span.x::before{content:"☒ "}
.or .sig{display:flex;justify-content:space-between;align-items:end;padding:18px 16px 14px;font:600 italic 16px/1 "Barlow Condensed",sans-serif;color:#4a4d52;gap:12px}
.or .sig i{flex:1;border-bottom:1px solid #141518;height:22px}
.or .tp{position:absolute;right:-8px;top:-46px;width:130px;aspect-ratio:1;transform:rotate(5deg);border:6px solid #fff;box-shadow:0 6px 18px rgba(0,0,0,.25);background:var(--pan);display:none}
.or .tp img{width:100%;height:100%;object-fit:cover}
/* bandeau défilant */
.mq{background:var(--acc);color:var(--onacc);overflow:hidden;border-block:3px solid #111;transform:rotate(-1.2deg);margin:0 -20px}
.mq div{display:flex;width:max-content;animation:mq 38s linear infinite}
.mq span{font:800 italic 30px/1 "Barlow Condensed",sans-serif;text-transform:uppercase;padding:14px 0;white-space:nowrap}
.mq span::after{content:"/";margin:0 22px;opacity:.55}
@keyframes mq{to{transform:translateX(-50%)}}
/* sections */
section{scroll-margin-top:70px}
.sec{padding:80px 0}
.sh{display:grid;gap:14px;margin-bottom:36px}
.sh h2{font-size:clamp(46px,7vw,104px)}
.sh h2 em{color:var(--acct);font-style:italic}
.sh p{color:var(--mute);max-width:52ch;margin:0}
.num{font:800 italic 15px/1 "Barlow Condensed",sans-serif;letter-spacing:.1em;color:var(--acct)}
/* fiche d'intervention = formulaire */
.bon{background:var(--paper);color:#141518;border:2px solid #141518;position:relative}
.bon::before{content:"";position:absolute;left:0;right:0;top:-9px;height:9px;background:radial-gradient(circle at 7px 9px,var(--bg) 6px,transparent 6.5px) 0 0/14px 9px repeat-x}
.bon-h{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 20px;padding:18px 18px 16px;border-bottom:3px solid #141518}
.bon-h b{font:800 italic clamp(26px,4vw,40px)/1 "Barlow Condensed",sans-serif;text-transform:uppercase}
.bon-h span{font:700 13px/1.4 "Barlow Condensed",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#4a4d52;align-self:end}
.bon-g{display:grid}
fieldset.ops{margin:0;padding:0 0 6px;border:0;border-bottom:3px solid #141518;min-width:0}
.ops h3,.coord h3{font-size:22px;padding:16px 18px 6px;font-style:italic}
.ops h3 small,.coord h3 small{color:#4a4d52;font:700 13px/1 Barlow,sans-serif;letter-spacing:.1em;margin-right:8px;font-style:normal}
.op{display:grid;grid-template-columns:46px 1fr;gap:2px 14px;align-items:start;padding:14px 18px;border-top:1px dashed #9a9c9f;cursor:pointer;transition:background .2s}
.op:hover{background:rgba(0,0,0,.04)}
.op input{position:absolute;opacity:0;width:1px;height:1px}
.op .bx{grid-row:span 2;width:34px;height:34px;border:2.5px solid #141518;display:grid;place-items:center;margin-top:2px;background:#fff}
.op .bx svg{width:24px;height:24px;opacity:0;transform:scale(.4);transition:.2s}
.op input:checked+.bx{background:var(--acc)}
.op input:checked+.bx svg{opacity:1;transform:none}
.op input:focus-visible+.bx{outline:3px solid #141518;outline-offset:3px}
.op strong{font:800 italic 23px/1.05 "Barlow Condensed",sans-serif;text-transform:uppercase}
.op strong small{font:700 12px/1 Barlow,sans-serif;letter-spacing:.1em;color:#4a4d52;margin-right:8px;font-style:normal;vertical-align:3px}
.op span.d{font-size:15px;color:#3c3f44}
.coord{padding-bottom:18px}
.f{display:grid;gap:6px;padding:10px 18px}
.f label{font:700 13px/1 "Barlow Condensed",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#3c3f44}
.f input,.f select,.f textarea{width:100%;font:500 17px/1.3 Barlow,sans-serif;color:#141518;background:#fff;border:2px solid #141518;border-radius:0;padding:12px;min-height:50px;-webkit-appearance:none;appearance:none}
.f textarea{min-height:96px;resize:vertical}
.f input:focus,.f select:focus,.f textarea:focus{outline:3px solid var(--acc);outline-offset:0;box-shadow:0 0 0 5px #141518}
.sel{display:flex;flex-wrap:wrap;gap:8px}
.sel label{display:inline-flex}
.sel input{position:absolute;opacity:0;width:1px;height:1px}
.sel span{border:2px solid #141518;padding:9px 14px;font:700 15px/1 "Barlow Condensed",sans-serif;letter-spacing:.08em;text-transform:uppercase;cursor:pointer;background:#fff}
.sel input:checked+span{background:#141518;color:#fff}
.sel input:focus-visible+span{outline:3px solid var(--acc);outline-offset:2px}
.cnt{margin:6px 18px 0;padding:12px 14px;background:#141518;color:#fff;font:700 15px/1.3 "Barlow Condensed",sans-serif;letter-spacing:.06em;text-transform:uppercase}
.cnt b{color:var(--acc)}
.sub-b{padding:8px 18px 0;display:grid;gap:10px}
.sub-b button{width:100%;cursor:pointer;font-family:inherit}
.bon .btn{border-color:#141518;clip-path:none;padding-right:24px}
[data-err]{color:#b00b06;font-weight:600;margin:0;min-height:1em}
.alt{font-size:15px;color:#3c3f44;margin:0}
.alt a{font-weight:700;white-space:nowrap}
/* diagnostic */
.dg{background:var(--pan)}
.dg .w{display:grid;gap:40px}
.dash{background:#0b0c0d;border-radius:28px 28px 8px 8px;padding:26px 18px;border:2px solid #2b2e33;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;box-shadow:inset 0 0 40px rgba(0,0,0,.9)}
.vy{display:grid;justify-items:center;gap:8px;padding:12px 4px;color:#3a3e44;transition:color .3s,filter .3s;cursor:default}
.vy svg{width:44px;height:44px}
.vy small{font:700 12px/1 "Barlow Condensed",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#8d9298}
.vy.on,.vy:hover{color:#ffb400;filter:drop-shadow(0 0 10px rgba(255,170,0,.7))}
.vy.on:nth-child(2){color:#ff3b30;filter:drop-shadow(0 0 10px rgba(255,59,48,.7))}
.pts{display:grid;gap:0;margin:26px 0 30px}
.pts div{display:grid;grid-template-columns:60px 1fr;padding:16px 0;border-top:1px solid var(--line)}
.pts b{font:800 italic 34px/1 "Barlow Condensed",sans-serif;color:var(--acct)}
.pts strong{display:block;font:700 italic 24px/1.1 "Barlow Condensed",sans-serif;text-transform:uppercase}
.pts span{color:var(--mute)}
/* étapes */
.road{display:grid;gap:0;position:relative}
.st{display:grid;grid-template-columns:70px 1fr;gap:16px;padding:18px 0;position:relative}
.st::before{content:"";position:absolute;left:27px;top:74px;bottom:-14px;border-left:4px dashed var(--acc)}
.st:last-child::before{display:none}
.st b{width:58px;height:58px;display:grid;place-items:center;background:var(--acc);color:var(--onacc);font:800 italic 30px/1 "Barlow Condensed",sans-serif;clip-path:polygon(12% 0,100% 0,88% 100%,0 100%)}
.st strong{display:block;font:800 italic 28px/1 "Barlow Condensed",sans-serif;text-transform:uppercase;margin-top:6px}
.st span{color:var(--mute)}
/* note */
.nt{background:var(--acc);color:var(--onacc)}
.nt .w{display:grid;gap:18px;padding-top:56px;padding-bottom:56px;align-items:center}
.nt .big{font:800 italic clamp(110px,20vw,260px)/.8 "Barlow Condensed",sans-serif;letter-spacing:-.02em;margin:0}
.nt .big small{font-size:.3em}
.nt p{margin:0 0 14px;max-width:40ch;font-size:19px;font-weight:500}
.nt a{font:800 italic 20px/1 "Barlow Condensed",sans-serif;text-transform:uppercase;display:inline-block;padding:12px 0;border-bottom:3px solid currentColor;text-decoration:none}
/* accès */
.ac{display:grid;gap:18px}
.pn{border:2px solid var(--ink);padding:22px 20px;position:relative}
.pn h3{font-size:34px;margin:8px 0 14px}
.pn p{margin:0 0 10px}
.pn .tl{font:800 italic clamp(34px,4vw,44px)/1 "Barlow Condensed",sans-serif;text-decoration:none;white-space:nowrap;color:var(--acct)}
.pn .lk{font:800 italic 19px/1 "Barlow Condensed",sans-serif;text-transform:uppercase;text-decoration:none;display:inline-block;padding:10px 0;border-bottom:3px solid var(--acc)}
.pn.ho{background:var(--ink);color:var(--bg)}
.pn.ho .lab{color:var(--bg);opacity:.8}
.vil{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px;align-items:center}
.vil b{font:700 13px/1 "Barlow Condensed",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);margin-right:6px}
.vil span{border:1.5px solid var(--line);padding:6px 10px;font:600 14px/1 Barlow,sans-serif;color:var(--mute)}
.ft{border-top:1px solid var(--line);padding:40px 0 120px}
.ft .nm{font:800 italic clamp(44px,9vw,130px)/.85 "Barlow Condensed",sans-serif;text-transform:uppercase;margin:0 0 20px;overflow-wrap:anywhere}
.ft p{color:var(--mute);font-size:14px;margin:0 0 8px}.ft p.nm{color:var(--ink)}
.ft a{white-space:nowrap}
.mbar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1fr 1.25fr;background:#0b0c0d;border-top:3px solid var(--acc);padding-bottom:env(safe-area-inset-bottom)}
.mbar a{display:flex;align-items:center;justify-content:center;gap:10px;min-height:60px;text-decoration:none;color:#fff;font:800 italic 20px/1 "Barlow Condensed",sans-serif;text-transform:uppercase}
.mbar a+a{background:var(--acc);color:var(--onacc)}
.rv{opacity:0;transform:translateX(-24px);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.8,.2,1)}
.rv.in{opacity:1;transform:none}
@media (min-width:700px){
 .w{padding:0 36px}
 .dash{grid-template-columns:repeat(6,1fr)}
 .ac{grid-template-columns:repeat(3,1fr)}
 .or .tp{display:block}
 .h1x .tx{padding:6px 36px 50px}
 .two{display:grid;grid-template-columns:1fr 1fr}
}
@media (min-width:1000px){
 .nav{display:flex}
 .mbar{display:none}
 .ft{padding-bottom:40px}
 .h0 .w{display:grid;grid-template-columns:1fr auto;align-items:end;gap:40px}
 .h0 .plq{margin:0 0 6px;height:64px}
 .h0 .plq span{font-size:38px}
 .h1x{grid-template-columns:1fr 1.05fr;min-height:calc(100svh - 74px)}
 .h1x .ph{order:2;aspect-ratio:auto;clip-path:polygon(22% 0,100% 0,100% 100%,0 100%)}
 .h1x .tx{order:1;display:flex;flex-direction:column;justify-content:center;padding:60px 0 60px max(36px,calc((100vw - 1280px)/2 + 36px));margin-right:-140px;z-index:2}
 .band{width:26px;height:140%;left:calc(51.2% + 3px);top:-20%;transform:rotate(12.2deg)}
 .band::before{background:repeating-linear-gradient(0deg,transparent 0 22px,rgba(0,0,0,.85) 22px 34px);transform:none}
 .h2x{padding:60px 0 80px}
 .h2x::before{right:-120px;top:-40px;width:420px;height:180px}
 .h2x .w{grid-template-columns:1.1fr .9fr;align-items:center;gap:60px}
 .bon-g{grid-template-columns:1.25fr 1fr}
 fieldset.ops{border-bottom:0;border-right:3px solid #141518}
 .dg .w{grid-template-columns:1fr 1fr;align-items:center;gap:70px}
 .dash{grid-template-columns:repeat(3,1fr);padding:44px 30px;gap:26px}.vy svg{width:72px;height:72px}.vy small{font-size:14px}
 .road{grid-template-columns:repeat(4,1fr);gap:24px}
 .st{grid-template-columns:1fr;gap:16px}
 .st::before{left:70px;right:-14px;top:27px;bottom:auto;border-left:0;border-top:4px dashed var(--acc)}
 .nt .w{grid-template-columns:auto 1fr;gap:50px}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""

COCHE = '<svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="3.4" stroke-linecap="square" aria-hidden="true"><path d="M4 12.5l5 5L20 6"/></svg>'

JS = """<script>
(()=>{const f=document.getElementById('demande');if(!f)return;const o=f.querySelector('[name=objet]'),c=f.querySelector('[data-cnt]');
const up=()=>{const l=[...f.querySelectorAll('[name=op]:checked')].map(x=>x.value);o.value=l.length?'Interventions : '+l.join(', '):'';
c.innerHTML=l.length?'<b>'+l.length+'</b> intervention'+(l.length>1?'s':'')+' cochée'+(l.length>1?'s':''):'Cochez une ou plusieurs interventions'};
f.addEventListener('change',up);up();
const v=document.querySelectorAll('.vy');if(v.length&&!matchMedia('(prefers-reduced-motion: reduce)').matches){let i=0;setInterval(()=>{v.forEach(x=>x.classList.remove('on'));v[i%v.length].classList.add('on');i++},1400)}})();
</script>"""


def _horaires(d):
    h = (d.get("horaires") or "").strip()
    return e(h) if h else "Horaires à confirmer — appelez-nous"


def page(d):
    v = d.get("v", 0) % 3
    p = PALETTES[v]
    nom, ville, cp = e(d["nom"]), e(d["ville"]), e(d.get("cp") or "")
    tel, tela = e(d["tel"]), e(d["tel_aff"])
    ph = (d.get("photos") or [["", "Atelier de mécanique"]]) * 6

    def img(i, w, lazy=True):
        lz = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return f'<img src="{e(photo(ph[i][0], w))}" alt="{e(ph[i][1])}"{lz} decoding="async">'

    t = [x.replace("{ville}", d["ville"]) for x in TITRES[v]]
    def ligne(x, modele):  # une ligne qui contient la ville rétrécit si la ville est longue
        k = f' style="font-size:{11 / len(x):.2f}em"' if "{ville}" in modele and len(x) > 11 else ""
        return f"<span{k}>{e(x)}</span>"
    h1 = "<h1>" + "".join(ligne(x, m) for x, m in zip(t, TITRES[v])) + "</h1>"
    sub = f"Entretien, vidange, freins, pneus, diagnostic et réparation toutes marques à {ville}. Prenez rendez-vous à l'atelier en un appel."
    acts = f'<div class="acts"><a class="btn" href="#rdv">{CAL}Prendre RDV atelier</a><a class="btn g" href="tel:{tel}">{TEL}{tela}</a></div>'
    dep = (d.get("cp") or "")[:2]
    plaque = f'<div class="plq" role="img" aria-label="Garage à {ville}"><i>F</i><span>{e(d["ville"].upper())}</span>{f"<u>{e(dep)}</u>" if dep else ""}</div>'

    if v == 0:
        hero = f'''<section class="h0"><div class="bgp">{img(0, 1800, False)}</div><div class="w"><div class="rv">
<p class="lab" style="margin:0 0 16px">Atelier mécanique · {ville}</p>{h1}<p class="sub">{sub}</p>{acts}</div>{plaque}</div></section>'''
    elif v == 1:
        hero = f'''<section class="h1x"><div class="ph">{img(0, 1500, False)}</div><div class="band" aria-hidden="true"></div>
<div class="tx"><div style="margin:0 0 22px">{plaque}</div>{h1}<p class="sub">{sub}</p>{acts}</div></section>'''
    else:
        hero = f'''<section class="h2x"><div class="w"><div><p class="lab" style="margin:0 0 16px">Garage toutes marques · {ville}</p>{h1}<p class="sub">{sub}</p>{acts}</div>
<div class="or rv" aria-label="Exemple de bon d'atelier"><div class="tp">{img(1, 400)}</div><header><b>Ordre de réparation</b><small>{cp or ville}</small></header>
<dl><dt>Garage</dt><dd>{nom}</dd><dt>Lieu</dt><dd>{ville}</dd><dt>Véhicule</dt><dd>Toutes marques</dd>
<dt>Travaux</dt><dd class="chk"><span class="x">Entretien</span><span>Freins</span><span>Pneus</span><span class="x">Diagnostic</span></dd><dt>Devis</dt><dd>Avant travaux</dd></dl>
<div class="sig">Bon pour accord<i></i></div></div></div></section>'''

    mq = "".join(f"<span>{x}</span>" for x in ["Vidange", "Freins", "Pneus", "Diagnostic", "Climatisation", "Batterie", "Distribution", "Embrayage", "Révision"]) * 2
    ops = "".join(f'''<label class="op"><input type="checkbox" name="op" value="{e(s)}"><span class="bx">{COCHE}</span><strong><small>OP-{i:02d}</small>{e(s)}</strong><span class="d">{e(dsc)}</span></label>''' for i, (s, dsc) in enumerate(SERVICES, 1))
    delais = "".join(f'<label><input type="radio" name="date" value="{x}"{" checked" if i == 1 else ""}><span>{x}</span></label>' for i, x in enumerate(["Urgent", "Cette semaine", "Pas pressé"]))
    voy = "".join(f'<div class="vy{" on" if i == 0 else ""}">{s}<small>{n}</small></div>' for i, (n, s) in enumerate(VOYANTS))
    pts = "".join(f'<div><b>{i}</b><p style="margin:0"><strong>{a}</strong><span>{b}</span></p></div>' for i, (a, b) in enumerate([("Valise de diagnostic", "Lecture des défauts sur toutes marques."), ("Explication claire", "On vous montre ce qui ne va pas."), ("Devis avant travaux", "Vous décidez, sans surprise.")], 1))
    steps = "".join(f'<div class="st rv" style="transition-delay:{i * 90}ms"><b>{i + 1}</b><p style="margin:0"><strong>{a}</strong><span>{b}</span></p></div>' for i, (a, b) in enumerate([("Vous appelez", "Décrivez le problème ou l'entretien."), ("On fixe un créneau", "Selon vos besoins."), ("Devis clair", "Le prix est annoncé avant les travaux."), ("Vous repartez", "Voiture vérifiée et prête.")]))
    note = ""
    if d.get("note"):
        q = e(f'{d["nom"]} {d["ville"]} avis')
        note = f'''<section class="nt" id="avis"><div class="w"><p class="big">{e(d["note"])}<small>/5</small></p><div><p>Note moyenne sur Google, calculée sur {int(d.get("avis") or 0)} avis clients publics.</p>
<a href="https://www.google.com/search?q={q}" target="_blank" rel="noopener">Lire les avis →</a></div></div></section>'''
    adr = e(d["adresse"]) + "<br>" if d.get("adresse") else ""
    vil = "".join(f"<span>{e(x)}</span>" for x in (d.get("villes") or [])[1:11])
    vil = f'<div class="vil rv"><b>Tout près de</b>{vil}</div>' if vil else ""

    corps = f'''{hero}
<div style="overflow:hidden;padding:6px 0 8px;margin-top:-6px;position:relative;z-index:4"><div class="mq" aria-hidden="true"><div>{mq}</div></div></div>
<section class="sec" id="rdv"><div class="w"><div class="sh rv"><span class="num">01 — Services &amp; rendez-vous</span><h2>Cochez, <em>on s'occupe du reste.</em></h2>
<p>Entretien courant, réparation, pneus et diagnostic électronique : un seul garage pour tout. Cochez ce dont votre voiture a besoin, la demande part par SMS à l'atelier.</p></div>
<form id="demande" class="bon rv" novalidate><div class="bon-h"><b>Bon d'atelier</b><span>{nom} · {ville}</span></div>
<div class="bon-g"><fieldset class="ops"><legend class="sr">Interventions</legend><h3><small>A</small>Interventions</h3>{ops}</fieldset>
<div class="coord"><h3><small>B</small>Vos coordonnées</h3><input type="hidden" name="objet">
<div class="two"><div class="f"><label for="nom">Nom</label><input id="nom" name="nom" autocomplete="name" required></div>
<div class="f"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>
<fieldset class="f" style="border:0;margin:0"><legend style="font:700 13px/1 'Barlow Condensed',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#3c3f44;padding:0;margin-bottom:8px">Délai</legend><div class="sel">{delais}</div></fieldset>
<div class="f"><label for="msg">Votre véhicule et le problème</label><textarea id="msg" name="msg" placeholder="Ex. : Clio 4 diesel, voyant moteur allumé depuis hier…"></textarea></div>
<p class="cnt" data-cnt aria-live="polite">Cochez une ou plusieurs interventions</p>
<div class="sub-b"><p data-err role="alert"></p><button class="btn" type="submit">Envoyer le bon par SMS</button><p class="alt">Plus rapide : appelez le <a href="tel:{tel}">{tela}</a></p></div></div></div></form></div></section>
<section class="sec dg" id="diagnostic"><div class="w"><div class="dash rv" aria-hidden="true">{voy}</div>
<div class="rv"><span class="num">02 — Diagnostic</span><h2 style="font-size:clamp(46px,6.4vw,96px);margin-top:14px">Un voyant allumé ? <span style="color:var(--acct)">On trouve la panne.</span></h2>
<p style="color:var(--mute);margin:18px 0 0">Bruit bizarre, voyant orange, perte de puissance : on branche la valise, on cherche la cause et on vous explique avant de réparer.</p>
<div class="pts">{pts}</div><a class="btn" href="#rdv">{CAL}Prendre RDV atelier</a></div></div></section>
<section class="sec"><div class="w"><div class="sh rv"><span class="num">03 — Comment ça se passe</span><h2>Un appel, <em>et c'est parti.</em></h2></div><div class="road">{steps}</div></div></section>
{note}
<section class="sec" id="acces"><div class="w"><div class="sh rv"><span class="num">04 — Accès &amp; horaires</span><h2>Passez <em>à l'atelier.</em></h2></div>
<div class="ac"><div class="pn ho rv"><span class="lab">Horaires</span><h3>Ouverture</h3><p>{_horaires(d)}</p><p style="opacity:.8">Rendez-vous conseillé.</p></div>
<div class="pn rv"><span class="lab">Adresse</span><h3>{ville}</h3><p>{adr}{cp} {ville}</p><a class="lk" href="{e(d["maps"])}" target="_blank" rel="noopener">Itinéraire →</a></div>
<div class="pn rv"><span class="lab">Téléphone</span><h3>Atelier</h3><p><a class="tl" href="tel:{tel}">{tela}</a></p><p style="color:var(--mute)">Le plus rapide pour un rendez-vous.</p></div></div>{vil}</div></section>'''

    css = ":root{" + ";".join(f"--{k}:{x}" for k, x in p.items()) + "}" + CSS
    titre = f'{d["nom"]} — Garage à {d["ville"]} · Entretien, réparation, pneus'
    desc = f'{d["nom"]}, garage à {d["ville"]} : entretien, réparation, pneus, diagnostic. Appelez le {d["tel_aff"]}.'
    return f'''{tete(titre, desc, POLICES, css)}
<body>
<div class="hz" aria-hidden="true"></div>
<header class="hd"><div class="w"><a class="logo" href="#top" id="top"><b>{nom}</b><small>Garage · {ville}</small></a>
<nav class="nav" aria-label="Sections"><a href="#rdv">Services</a><a href="#diagnostic">Diagnostic</a><a href="#acces">Accès</a></nav>
<a class="btn" href="#rdv">RDV<span class="sr"> atelier</span></a></div></header>
<main>{corps}</main>
<footer class="ft"><div class="hz" aria-hidden="true" style="margin-top:-40px;margin-bottom:40px"></div><div class="w"><p class="nm">{nom}</p>
<p>Garage à {ville} : entretien, réparation, pneus, diagnostic, toutes marques. · <a href="tel:{tel}">{tela}</a></p><p>{e(MENTION)} © <span id="yr">2026</span></p></div></footer>
<nav class="mbar" aria-label="Actions rapides"><a href="tel:{tel}">{TEL}Appeler</a><a href="#rdv">{CAL}RDV atelier</a></nav>
{script_sms(d["tel"], d["nom"])}{JS}{REVEAL_JS}
</body></html>'''
