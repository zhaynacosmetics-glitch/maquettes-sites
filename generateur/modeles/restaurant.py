"""Restaurant — « Bistrot éditorial ».

Papier crème, bordeaux, encre noire. Playfair Display (une de journal) + DM Sans.
La page se lit comme un quotidien : manchette, une photo, colonnes à lettrine,
carte imprimée à points de conduite, coupon de réservation à découper.

Variantes (d["v"]) :
  0 « La Une »      : crème + bordeaux. Manchette pleine largeur, grande photo, bandeau infos.
  1 « Colonnes »    : papier blanc + encre + vermillon. Une en deux colonnes, photo à droite à fond perdu.
  2 « Édition du soir » : nuit bordeaux + or. Photo plein écran, nom géant en pied, encart « En bref ».
"""
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

PAL = [
    dict(bg="#f3ebdd", paper="#fbf6ec", ink="#1d1517", mut="#574843", acc="#7b1730", on="#fbf6ec",
         gold="#86622a", rbg="#7b1730", rink="#fbf1e4", rmut="#ecd3c6", cbg="#fbf6ec"),
    dict(bg="#f7f4ee", paper="#ffffff", ink="#121212", mut="#4a4640", acc="#b0281f", on="#ffffff",
         gold="#8f6a2a", rbg="#121212", rink="#f7f4ee", rmut="#cfc8bd", cbg="#ffffff"),
    dict(bg="#1a0c11", paper="#25131a", ink="#f3e7d6", mut="#cdb9a5", acc="#e3b468", on="#1a0c11",
         gold="#e3b468", rbg="#5c1427", rink="#fbf1e4", rmut="#efcfc3", cbg="#fbf6ec"),
]

H1 = [("Une bonne table", "à {ville}."), ("Venez comme vous êtes,", "repartez ravis."), ("Ce soir,", "on vous garde une table.")]

CARTE = [("Entrées", "pour commencer"), ("Plats", "le cœur du repas"),
         ("Desserts", "pour finir en douceur"), ("Boissons", "pour accompagner")]

ROMAINS = ["I", "II", "III", "IV"]

CSS = r"""
:root{--bg:%(bg)s;--paper:%(paper)s;--ink:%(ink)s;--mut:%(mut)s;--acc:%(acc)s;--on:%(on)s;--gold:%(gold)s;
--rbg:%(rbg)s;--rink:%(rink)s;--rmut:%(rmut)s;--cbg:%(cbg)s;--serif:'Playfair Display',Georgia,'Times New Roman',serif;
--sans:'DM Sans',system-ui,-apple-system,'Segoe UI',sans-serif;--pad:clamp(18px,4vw,56px);--max:1280px}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%%;scroll-behavior:smooth;overflow-x:clip}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 var(--sans);overflow-x:clip}
img{display:block;max-width:100%%;height:auto}
a{color:inherit}
h1,h2,h3{font-family:var(--serif);font-weight:800;line-height:1.02;margin:0;letter-spacing:-.01em}
p{margin:0}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.skip{position:absolute;left:-999px;top:8px;background:var(--ink);color:var(--bg);padding:10px 14px;z-index:99}
.skip:focus{left:8px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.w{max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
.sc{font:600 .74rem/1.2 var(--sans);letter-spacing:.16em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.6em;min-height:52px;padding:0 26px;
background:var(--acc);color:var(--on);text-decoration:none;font:700 .92rem/1 var(--sans);letter-spacing:.08em;
text-transform:uppercase;border:2px solid var(--acc);transition:transform .25s,background .25s,color .25s}
.btn:hover{background:transparent;color:var(--acc)}
.btn.o{background:transparent;color:var(--ink);border-color:var(--ink)}
.btn.o:hover{background:var(--ink);color:var(--bg)}
.btn svg{width:18px;height:18px}
.rule{border:0;border-top:1px solid var(--ink);margin:0}
.dbl{border-top:3px double var(--ink)}

/* ---------- manchette (méta) */
.meta{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid var(--ink)}
.meta a{text-decoration:none}
.meta .mid{font-family:var(--serif);font-style:italic;font-size:.98rem;letter-spacing:0;text-transform:none;font-weight:400}
.plate{font-family:var(--serif);font-weight:900;line-height:.92;letter-spacing:-.025em;margin:0;font-size:var(--pf)}
.plate small{display:block;font:600 .74rem/1.3 var(--sans);letter-spacing:.2em;text-transform:uppercase;margin-top:26px}

/* ---------- héros 0 : La Une */
.h0{background:var(--bg);display:flex;flex-direction:column;min-height:100svh}
.h0 .mast{text-align:center;padding-bottom:14px}
.h0 .plate{padding:18px 0 6px}
.h0 .sub{display:flex;justify-content:center;gap:18px;align-items:center;border-top:3px double var(--ink);border-bottom:1px solid var(--ink);padding:9px 0}
.h0 .sub i{width:6px;height:6px;background:var(--acc);transform:rotate(45deg);display:block}
.h0 .ph{position:relative;flex:1;min-height:340px;overflow:hidden;background:#3a2a2a}
.h0 .ph img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;animation:zoom 14s ease-out both}
.h0 .ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,8,10,0) 35%%,rgba(15,8,10,.78))}
.h0 .cap{position:absolute;left:clamp(18px,3vw,44px);right:clamp(18px,3vw,44px);bottom:clamp(18px,3vw,40px);z-index:2;color:#fff;
display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.h0 .cap .k{color:#f3dcc8}
.h0 .cap h2{font-size:clamp(2.2rem,5.4vw,5rem);font-weight:700;margin-top:8px}
.h0 .cap h2 em{font-weight:500}
.h0 .cap .btn{background:var(--paper);color:var(--ink);border-color:var(--paper)}
.h0 .cap .btn:hover{background:transparent;color:#fff;border-color:#fff}

.h0 .ph,.h0 .strip{width:min(calc(100%% - 2*var(--pad)),calc(var(--max) - 2*var(--pad)));margin-left:auto;margin-right:auto}
/* bandeau infos commun */
.strip{display:grid;grid-template-columns:repeat(var(--n,3),1fr);border-bottom:1px solid var(--ink)}
.strip>div{padding:16px 20px 18px;border-left:1px solid var(--ink);min-width:0}
.strip>div:first-child{border-left:0;padding-left:0}
.strip .sc{color:var(--acc);margin-bottom:6px;display:block}
.strip p{font-family:var(--serif);font-size:1.12rem;line-height:1.3}
.strip p a{text-decoration-thickness:1px;text-underline-offset:3px}
.strip .st{color:var(--gold)}

/* ---------- héros 1 : Colonnes */
.h1{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);min-height:100svh;background:var(--paper)}
.h1 .col{padding:0 clamp(18px,4vw,64px) 36px;display:flex;flex-direction:column}
.h1 .plate{padding:clamp(22px,5vh,56px) 0 18px;border-bottom:3px double var(--ink)}
.h1 .head{font-family:var(--serif);font-style:italic;font-weight:500;font-size:clamp(1.7rem,2.8vw,2.6rem);line-height:1.1;padding:22px 0 16px}
.h1 .head b{font-style:normal;font-weight:800;color:var(--acc)}
.h1 .lede{font-size:1.02rem;color:var(--mut);max-width:46ch}
.lettrine::first-letter{float:left;font:900 4.1em/.8 var(--serif);color:var(--acc);margin:.06em .1em 0 0}
.h1 .tab{margin-top:auto;padding-top:22px}
.h1 .tab dl{margin:0 0 20px;border-top:1px solid var(--ink)}
.h1 .tab dl>div{display:grid;grid-template-columns:120px 1fr;gap:12px;padding:11px 0;border-bottom:1px solid rgba(0,0,0,.28)}
.h1 dt{color:var(--acc)}
.h1 dd{margin:0;font-family:var(--serif);font-size:1.08rem;line-height:1.3}
.h1 .acts{display:flex;gap:12px;flex-wrap:wrap}
.h1 .ph{position:relative;margin:0;background:#3a3030;min-height:420px}
.h1 .ph img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
.h1 .ph figcaption{position:absolute;left:0;bottom:0;background:var(--paper);padding:10px 16px;font:italic 400 .9rem var(--serif);color:var(--mut)}
.h1 .ph .stamp{position:absolute;top:28px;right:28px;width:112px;height:112px;border-radius:50%%;background:var(--acc);color:#fff;
display:grid;place-items:center;text-align:center;font:italic 700 1.05rem/1.1 var(--serif);transform:rotate(-8deg);padding:12px}

/* ---------- héros 2 : Édition du soir */
.h2{position:relative;min-height:100svh;display:flex;flex-direction:column;color:#fbf1e4;background:#120709;overflow:hidden}
.h2>img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;opacity:.62;animation:zoom 16s ease-out both}
.h2::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,7,9,.75),rgba(18,7,9,.1) 30%%,rgba(18,7,9,.35) 55%%,rgba(18,7,9,.96))}
.h2>*{position:relative;z-index:2}
.h2 .meta{border-color:rgba(251,241,228,.5);margin:0 var(--pad)}
.h2 .body{flex:1;display:grid;grid-template-columns:1fr 340px;gap:40px;align-items:end;padding:28px var(--pad) 0}
.h2 .k{color:var(--acc)}
.h2 .head{font-family:var(--serif);font-style:italic;font-size:clamp(1.6rem,3vw,2.6rem);line-height:1.1;margin:10px 0 0;max-width:15ch}
.h2 .bref{background:var(--cbg);color:#1d1517;padding:22px 24px 24px;border-top:6px solid var(--acc)}
.h2 .bref h2{font-size:1.5rem;font-style:italic;font-weight:700;padding-bottom:10px;border-bottom:3px double #1d1517;margin-bottom:6px}
.h2 .bref dl{margin:0 0 16px}
.h2 .bref dl>div{padding:9px 0;border-bottom:1px solid rgba(29,21,23,.3)}
.h2 .bref dt{color:#7b1730}
.h2 .bref dd{margin:2px 0 0;font-family:var(--serif);font-size:1.05rem;line-height:1.3}
.h2 .bref .btn{width:100%%;background:#7b1730;border-color:#7b1730;color:#fbf6ec}
.h2 .bref .btn:hover{background:transparent;color:#7b1730}
.h2 .plate{padding:14px var(--pad) 30px;color:#fbf1e4;border-top:1px solid rgba(251,241,228,.4);margin:28px var(--pad) 0;padding-left:0;padding-right:0}

@keyframes zoom{from{transform:scale(1.08)}to{transform:scale(1)}}

/* ---------- barre fixe (desktop) */
.fil{position:fixed;top:0;left:0;right:0;z-index:40;background:var(--bg);border-bottom:1px solid var(--ink);transform:translateY(-100%%);transition:transform .35s}
.fil.on{transform:none}
.fil .w{display:flex;align-items:center;justify-content:space-between;gap:20px;height:60px}
.fil b{font:900 1.35rem/1 var(--serif);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fil nav{display:flex;gap:26px;align-items:center}
.fil nav a{text-decoration:none}
.fil nav a:not(.btn):hover{color:var(--acc)}
.fil .btn{min-height:40px;padding:0 18px}

/* ---------- sections */
section{position:relative}
.sec{padding:clamp(64px,9vw,128px) 0}
.kick{display:flex;align-items:center;gap:14px;margin-bottom:22px;color:var(--acc)}
.kick::after{content:"";flex:1;height:1px;background:currentColor;opacity:.5}
.une{display:grid;grid-template-columns:5fr 7fr;gap:clamp(28px,5vw,80px);align-items:start}
.une h2{font-size:clamp(2.3rem,4.6vw,4.4rem)}
.une h2 em{color:var(--acc);font-weight:500}
.une .cols{columns:2;column-gap:36px;column-rule:1px solid rgba(127,110,100,.4);color:var(--mut)}
.une .cols p+p{margin-top:14px}
.quote{margin:34px 0 0;padding:22px 0;border-top:3px double var(--ink);border-bottom:1px solid var(--ink);
font:italic 500 clamp(1.5rem,2.6vw,2.2rem)/1.2 var(--serif)}
.quote span{color:var(--acc)}
.note{display:inline-flex;align-items:baseline;gap:10px;margin-top:22px;font-family:var(--serif)}
.note b{font-size:2.2rem;font-weight:900;color:var(--acc)}

.carte{background:var(--paper)}
.menu{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(28px,5vw,72px);align-items:stretch}
.card{border:1px solid var(--ink);outline:1px solid var(--ink);outline-offset:-9px;padding:clamp(30px,4.5vw,64px) clamp(22px,4.5vw,64px);text-align:center;background:var(--bg)}
.card h2{font-size:clamp(3rem,7vw,6rem);font-style:italic;font-weight:700}
.card .orn{display:flex;align-items:center;justify-content:center;gap:12px;margin:14px 0 30px;color:var(--gold)}
.card .orn::before,.card .orn::after{content:"";width:60px;height:1px;background:currentColor}
.card ul{list-style:none;margin:0;padding:0;text-align:left}
.card li{display:flex;align-items:baseline;gap:10px;padding:16px 0;border-bottom:1px dashed rgba(127,110,100,.45)}
.card li:last-child{border:0}
.card li .n{font:italic 500 .95rem var(--serif);color:var(--acc);width:2.2em;flex:none}
.card li b{font:700 clamp(1.35rem,2.4vw,1.8rem)/1.1 var(--serif);white-space:nowrap}
.card li i{flex:1;border-bottom:2px dotted currentColor;opacity:.45;transform:translateY(-5px);min-width:18px}
.card li span{font-style:italic;color:var(--mut);font-size:.96rem;text-align:right}
.card .later{margin-top:26px;padding-top:18px;border-top:3px double var(--ink);font:italic 400 1.05rem/1.4 var(--serif)}
.side{display:flex;flex-direction:column;gap:22px}
.side figure{margin:0;flex:1;min-height:300px;position:relative;background:#5a4a48}
.side figure img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
.ardoise{background:var(--ink);color:var(--bg);padding:26px 28px}
.ardoise p{font:italic 500 1.4rem/1.25 var(--serif);margin:10px 0 16px}
.ardoise a{color:var(--bg);font-weight:700}

.gal{display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:240px 240px;gap:16px}
.gal figure{margin:0;position:relative;background:#5a4a48;overflow:hidden}
.gal img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.gal figure:hover img{transform:scale(1.04)}
.gal figure:nth-child(1){grid-column:1/8;grid-row:1/3}
.gal figure:nth-child(2){grid-column:8/13;grid-row:1/2}
.gal figure:nth-child(3){grid-column:8/11;grid-row:2/3}
.gal .gt{grid-column:11/13;grid-row:2/3;display:flex;flex-direction:column;justify-content:flex-end;border-top:3px double var(--ink);padding-top:12px}
.gal .gt p{font:italic 500 1.25rem/1.25 var(--serif)}
.gal figcaption{position:absolute;left:12px;top:10px;font:italic 600 1rem var(--serif);color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.6)}

.res{background:var(--rbg);color:var(--rink)}
.res .grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,6vw,96px);align-items:center}
.res .kick{color:var(--rmut)}
.res h2{font-size:clamp(2.6rem,6vw,5.6rem)}
.res h2 em{font-weight:500}
.res .lead{color:var(--rmut);margin:18px 0 28px;max-width:46ch}
.big{display:block;font:800 clamp(2rem,4.4vw,3.6rem)/1 var(--serif);text-decoration:none;letter-spacing:-.01em}
.big:hover{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:8px}
.res .small{margin-top:10px;color:var(--rmut);font-size:.95rem}
.coupon{position:relative;background:var(--cbg);color:#1d1517;padding:34px clamp(20px,3vw,38px) 30px;border:2px dashed rgba(29,21,23,.55);outline:10px solid var(--cbg)}
.coupon .cut{position:absolute;top:-24px;left:24px;background:var(--rbg);color:var(--rink);padding:2px 10px;font-size:1.1rem}
.coupon h3{font-size:1.9rem;font-style:italic;font-weight:700}
.coupon .sc{color:#7b1730;display:block;margin-bottom:6px}
.f{display:grid;grid-template-columns:1fr 1fr;gap:14px 18px;margin-top:18px}
.f .full{grid-column:1/-1}
.f label{display:block;font:700 .74rem/1.2 var(--sans);letter-spacing:.12em;text-transform:uppercase;margin-bottom:6px;color:#3b2d2b}
.f input,.f select,.f textarea{width:100%%;font:400 1rem var(--sans);color:#1d1517;background:transparent;border:0;border-bottom:1.5px solid #1d1517;padding:10px 2px;border-radius:0}
.f select{appearance:none;background:linear-gradient(45deg,transparent 50%%,#1d1517 50%%) right 6px top 55%%/7px 7px no-repeat,linear-gradient(-45deg,transparent 50%%,#1d1517 50%%) right 0 top 55%%/7px 7px no-repeat}
.f textarea{min-height:76px;resize:vertical}
.f input:focus,.f select:focus,.f textarea:focus{outline:none;border-bottom-color:#7b1730;box-shadow:0 2px 0 #7b1730}
.f button{grid-column:1/-1;margin-top:8px;cursor:pointer;background:#7b1730;border-color:#7b1730;color:#fbf6ec}
.f button:hover{color:#7b1730}
.err{grid-column:1/-1;color:#a3122a;font-weight:700;min-height:1.2em;margin:0}
.hint{grid-column:1/-1;font-size:.85rem;color:#574843}

.infos .cols3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:3px double var(--ink)}
.infos .cols3>div{padding:26px 28px 6px;border-left:1px solid var(--ink)}
.infos .cols3>div:first-child{border-left:0;padding-left:0}
.infos h3{font-size:1.7rem;font-style:italic;font-weight:700;margin-bottom:12px}
.infos .hor{list-style:none;padding:0;margin:0;font-family:var(--serif);font-size:1.1rem}
.infos .hor li{padding:6px 0;border-bottom:1px dashed rgba(127,110,100,.45)}
.infos p{color:var(--mut)}
.infos p+p{margin-top:10px}
.infos .lk{font-weight:700;color:var(--acc)}
.villes{font-family:var(--serif);font-style:italic;font-size:1.08rem;line-height:1.7;color:var(--ink)!important}

footer{border-top:1px solid var(--ink);padding:44px 0 120px}
footer .w{display:grid;grid-template-columns:1fr auto;gap:24px;align-items:end}
footer .plate{--pf:clamp(2.2rem,5vw,4rem)}
footer .m{color:var(--mut);font-size:.88rem;max-width:62ch;margin-top:14px}
footer .r{text-align:right;font-size:.95rem}
footer .r a{font-weight:700;text-decoration:none}

.mbar{display:none}
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s,transform .8s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}

@media (max-width:980px){
 .h1{grid-template-columns:1fr}
 .h1 .ph{order:-1;min-height:46svh}
 .h2 .body{grid-template-columns:1fr}
 .une,.menu,.res .grid{grid-template-columns:1fr}
 .side figure{min-height:260px}
 .gal{grid-template-rows:200px 200px 200px}
 .gal figure:nth-child(1){grid-column:1/-1;grid-row:1/2}
 .gal figure:nth-child(2){grid-column:1/8;grid-row:2/4}
 .gal figure:nth-child(3){grid-column:8/13;grid-row:2/3}
 .gal .gt{grid-column:8/13;grid-row:3/4}
 .fil nav a:not(.btn){display:none}
}
@media (max-width:720px){
 body{font-size:16px}
 .meta{font-size:.66rem;letter-spacing:.12em}
 .meta .hide,.h0 .sub .hide{display:none}
 .h0 .ph{margin:0;min-height:300px}
 .h0 .sub{gap:10px}
 .h0 .cap .btn{display:none}
 .strip{grid-template-columns:1fr 1fr;margin:0 var(--pad)}
 .strip>div{padding:12px 0 12px 14px}
 .strip>div:nth-child(odd){border-left:0;padding-left:0}
 .strip>div:nth-child(n+3){border-top:1px solid var(--ink)}
 .strip p{font-size:1rem}
 .h1 .ph{min-height:30svh}
 .h1 .plate{padding:18px 0 12px}.plate small{margin-top:14px}
 .h1 .head{padding:14px 0 12px}
 .h1 .tab{order:3;margin-top:0;padding-top:4px}.h1 .lede{order:4;margin-top:20px}
 .h2 .plate{order:1;margin-top:18px;border-top:0;padding-top:0}.h2 .body{order:2;padding-top:0}
 .h2 .head{margin-top:4px}
 .h1 .tab dl>div{grid-template-columns:96px 1fr}
 .h1 .acts .btn{flex:1}
 .h1 .ph .stamp{width:92px;height:92px;font-size:.9rem;top:16px;right:16px}
 .h2 .bref{padding:18px 18px 20px}
 .h2 .bref .btn{display:none}
 .une .cols{columns:1}
 .card li span{display:none}
 .card li b{white-space:normal}
 .gal{grid-template-rows:220px 160px 160px;gap:10px}
 .gal .gt p{font-size:1rem}
 .infos .cols3{grid-template-columns:1fr}
 .infos .cols3>div{border-left:0;padding:22px 0 18px;border-bottom:1px solid var(--ink)}
 .f{grid-template-columns:1fr}
 footer .w{grid-template-columns:1fr}
 footer .r{text-align:left}
 .fil{display:none}
 .mbar{display:grid;grid-template-columns:1fr 1.4fr;position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--ink);
  padding:8px 8px calc(8px + env(safe-area-inset-bottom));gap:8px;border-top:1px solid var(--ink)}
 .mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:52px;text-decoration:none;font:700 .86rem/1 var(--sans);letter-spacing:.1em;text-transform:uppercase}
 .mbar .c{color:var(--bg);border:1.5px solid var(--bg)}
 .mbar .r{background:var(--acc);color:var(--on)}
 .mbar svg{width:18px;height:18px}
}
@media (prefers-reduced-motion:reduce){
 *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
 .rv{opacity:1;transform:none}
}
"""

TEL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
CAL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="16"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'


def _horaires(d):
    h = d.get("horaires") or ""
    if not h:
        return None
    import re
    return [x.strip() for x in re.split(r"[;\n|]+", h) if x.strip()]


def page(d):
    v = d.get("v", 0) % 3
    P = PAL[v]
    nom, ville, cp = d["nom"], d["ville"], d.get("cp", "")
    N, V = e(nom), e(ville)
    tel, ta = e(d["tel"]), e(d["tel_aff"])
    ph = d.get("photos") or [["", "Salle de restaurant"]]
    ph = (ph * 4)[:max(4, len(ph))]
    img = lambda i, w, cls="", eager=False: (
        f'<img src="{photo(ph[i][0], w)}" alt="{e(ph[i][1])}"{" class=" + chr(34) + cls + chr(34) if cls else ""}'
        f' {"fetchpriority=" + chr(34) + "high" + chr(34) if eager else "loading=" + chr(34) + "lazy" + chr(34)} decoding="async">')
    hor = _horaires(d)
    hor_court = ("<br>".join(e(x) for x in hor) if hor else "À confirmer — appelez-nous")
    adr = e(d["adresse"]) + "<br>" if d.get("adresse") else ""
    lieu = f'{adr}{V}{" " + e(cp) if cp else ""}'
    maps = e(d["maps"])
    note = d.get("note")
    avis = d.get("avis") or 0
    # taille du nom en manchette : pleine largeur sans déborder
    n = max(len(nom), 6)
    pf = f"clamp(2.3rem,{min(11.5, 88 / (0.5 * n)):.2f}vw,{'8.6rem' if v == 0 else 'min(6.6rem,13svh)'})"
    if v == 1:
        pf = f"clamp(2.4rem,{min(7.2, 44 / (0.5 * max(n * 0.62, 6))):.2f}vw,6.4rem)"
    l1, l2 = (x.replace("{ville}", ville) for x in H1[v])

    date = '<span id="jour">Le journal de la maison</span>'
    meta = (f'<div class="meta sc"><span>{V}{" · " + e(cp) if cp else ""}</span>'
            + (f'<span class="mid hide">{date}</span>' if v != 1 else '')
            + f'<a href="tel:{tel}">Réservations · {ta}</a></div>')

    cell_note = (f'<div><span class="sc">Les clients</span><p><span class="st">★</span> {e(note)}/5 · {avis} avis</p></div>'
                 if note else "")
    strip = (f'<div class="strip" style="--n:{4 if note else 3}">'
             f'<div><span class="sc">Horaires</span><p>{hor_court}</p></div>'
             f'<div><span class="sc">Adresse</span><p>{lieu} · <a href="{maps}" target="_blank" rel="noopener">Itinéraire</a></p></div>'
             f'<div><span class="sc">Réserver</span><p><a href="tel:{tel}">{ta}</a></p></div>{cell_note}</div>')

    dl = (f'<dl><div><dt class="sc">Horaires</dt><dd>{hor_court}</dd></div>'
          f'<div><dt class="sc">Adresse</dt><dd>{lieu} — <a href="{maps}" target="_blank" rel="noopener">itinéraire</a></dd></div>'
          f'<div><dt class="sc">Réserver</dt><dd><a href="tel:{tel}">{ta}</a></dd></div>'
          + (f'<div><dt class="sc">Avis</dt><dd>★ {e(note)}/5 · {avis} avis</dd></div>' if note else "") + '</dl>')

    if v == 0:
        hero = f'''<header class="h0" id="top">
<div class="w mast" style="width:100%">{meta}
<h1 class="plate" style="--pf:{pf}">{N}<span class="sr"> — restaurant à {V}</span></h1>
<div class="sub sc"><span>Restaurant</span><i></i><span>{V}</span><i class="hide"></i><span class="hide">Réservez en un appel</span></div></div>
<figure class="ph">{img(0, 1800, eager=True)}
<figcaption class="cap"><div><p class="sc k">À la une</p><h2>{e(l1)}<br><em>{e(l2)}</em></h2></div>
<a class="btn" href="#reserver">{CAL_SVG}Réserver une table</a></figcaption></figure>
{strip}</header>'''
    elif v == 1:
        hero = f'''<header class="h1" id="top">
<div class="col">{meta}
<h1 class="plate" style="--pf:{pf}">{N}<small>Restaurant · {V}</small></h1>
<p class="head">{e(l1)} <b>{e(l2)}</b></p>
<div class="lede"><p class="lettrine">Une table pour deux, un déjeuner entre collègues ou une grande tablée : {N} vous accueille à {V}. Dites-nous quand vous venez et combien vous serez, on s’occupe du reste.</p></div>
<div class="tab">{dl}<div class="acts"><a class="btn" href="#reserver">{CAL_SVG}Réserver</a><a class="btn o" href="tel:{tel}">{TEL_SVG}Appeler</a></div></div>
</div>
<figure class="ph">{img(0, 1600, eager=True)}<span class="stamp" aria-hidden="true">Réservez en un appel</span><figcaption>Photo d’illustration</figcaption></figure>
</header>'''
    else:
        hero = f'''<header class="h2" id="top">{img(0, 2000, eager=True)}
{meta}
<div class="body"><div><p class="sc k">Édition du soir · {V}</p><p class="head">{e(l1)} {e(l2)}</p></div>
<aside class="bref" aria-label="En bref"><h2>En bref</h2>{dl}<a class="btn" href="#reserver">{CAL_SVG}Réserver une table</a></aside></div>
<h1 class="plate" style="--pf:{pf}">{N}<span class="sr"> — restaurant à {V}</span></h1>
</header>'''

    note_bloc = (f'<p class="note"><b>{e(note)}</b><span>/5 — {avis} avis clients</span></p>' if note else "")

    une = f'''<section class="sec" id="maison"><div class="w une">
<div class="rv"><p class="kick sc">À la une</p><h2>Une adresse à {V}, <em>une table qui vous attend.</em></h2>{note_bloc}</div>
<div class="rv"><div class="cols"><p class="lettrine">{N} vous accueille à {V}. Un repas en tête-à-tête, un déjeuner entre collègues, une tablée en famille : dites-nous quand vous venez et combien vous serez, on s’occupe du reste.</p>
<p>Réserver prend une minute : un appel au <a href="tel:{tel}">{ta}</a>, ou un SMS préparé depuis le formulaire plus bas. Pour un groupe ou une occasion particulière, prévenez-nous un peu à l’avance.</p>
<p>Une question sur la carte, une allergie, une chaise pour un enfant ? Posez-la au téléphone, c’est le plus simple.</p></div>
<p class="quote">« Le plus simple pour réserver ? <span>Un coup de fil.</span> »</p></div>
</div></section>'''

    lis = "".join(f'<li><span class="n">{ROMAINS[i]}.</span><b>{a}</b><i></i><span>{b}</span></li>' for i, (a, b) in enumerate(CARTE))
    carte = f'''<section class="sec carte" id="carte"><div class="w menu">
<div class="card rv"><p class="sc" style="color:var(--acc)">{N}</p><h2>La Carte</h2><div class="orn" aria-hidden="true">✦</div>
<ul>{lis}</ul>
<p class="later">La carte complète sera ajoutée avec vos plats.</p></div>
<div class="side rv"><figure>{img(1, 1000)}</figure>
<div class="ardoise"><span class="sc">À demander</span><p>Allergies, régime, envie du jour ? On vous répond au téléphone.</p><a href="tel:{tel}">{ta} →</a></div></div>
</div></section>'''

    gal = f'''<section class="sec" style="padding-top:0" aria-label="En images"><div class="w"><p class="kick sc rv">En images</p><div class="gal rv">
<figure>{img(2, 1400)}<figcaption>I.</figcaption></figure><figure>{img(3, 1000)}<figcaption>II.</figcaption></figure><figure>{img(4, 700)}<figcaption>III.</figcaption></figure>
<div class="gt"><p>Côté salle, côté assiette.</p></div></div></div></section>'''

    opts = "".join(f"<option>{x}</option>" for x in ["2 personnes", "3 à 4 personnes", "5 à 8 personnes", "Groupe"])
    quand = "".join(f"<option>{x}</option>" for x in ["Ce midi", "Ce soir", "Un autre jour"])
    res = f'''<section class="sec res" id="reserver"><div class="w grid">
<div class="rv"><p class="kick sc">Réservations</p><h2>Une table ? <em>On vous la garde.</em></h2>
<p class="lead">Appelez pour réserver, c’est le plus rapide. Vous pouvez aussi nous envoyer votre demande par SMS avec le coupon ci-contre.</p>
<a class="big" href="tel:{tel}">{ta}</a><p class="small">Appel direct — {N}, {V}</p></div>
<div class="coupon rv"><span class="cut" aria-hidden="true">✂</span><span class="sc">Coupon de réservation</span><h3>Réserver une table</h3>
<form id="demande" class="f" novalidate>
<div><label for="f-nom">Nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>
<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div>
<div><label for="f-obj">Couverts</label><select id="f-obj" name="objet">{opts}</select></div>
<div><label for="f-date">Quand ?</label><select id="f-date" name="date">{quand}</select></div>
<div class="full"><label for="f-msg">Précisions</label><textarea id="f-msg" name="msg" placeholder="Ex. : samedi 20 h, une chaise bébé…"></textarea></div>
<p class="err" data-err role="alert"></p>
<button class="btn" type="submit">Envoyer par SMS</button>
<p class="hint">Votre application SMS s’ouvre avec le message prêt à envoyer.</p>
</form></div></div></section>'''

    hor_html = ("".join(f"<li>{e(x)}</li>" for x in hor) if hor else
                "<li>Horaires à confirmer — appelez-nous</li>")
    villes = " · ".join(e(x) for x in (d.get("villes") or [ville])[:12])
    infos = f'''<section class="sec infos" id="infos"><div class="w"><p class="kick sc rv">Infos pratiques</p>
<div class="cols3 rv"><div><h3>Horaires</h3><ul class="hor">{hor_html}</ul></div>
<div><h3>Adresse</h3><p>{N}<br>{lieu}</p><p><a class="lk" href="{maps}" target="_blank" rel="noopener">Ouvrir l’itinéraire →</a></p><p><a class="lk" href="tel:{tel}">{ta}</a></p></div>
<div><h3>On vient aussi de</h3><p class="villes">{villes}</p></div></div></div></section>'''

    foot = f'''<footer><div class="w"><div><p class="plate">{N}</p><p class="m">Restaurant à {V}. {e(MENTION)} © <span id="yr"></span></p></div>
<div class="r"><a href="tel:{tel}">{ta}</a><br><a href="#reserver">Réserver une table ↑</a></div></div></footer>'''

    fil = f'''<div class="fil" id="fil" aria-hidden="true"><div class="w"><b>{N}</b><nav><a href="#carte" tabindex="-1">La carte</a><a href="#infos" tabindex="-1">Infos</a><a href="tel:{tel}" tabindex="-1">{ta}</a><a class="btn" href="#reserver" tabindex="-1">Réserver</a></nav></div></div>'''
    mbar = f'''<nav class="mbar" aria-label="Actions rapides"><a class="c" href="tel:{tel}">{TEL_SVG}Appeler</a><a class="r" href="#reserver">{CAL_SVG}Réserver</a></nav>'''

    js = '''<script>(()=>{const j=document.getElementById('jour');if(j){const t=new Date().toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long'});j.textContent='Édition du '+t}
const f=document.getElementById('fil'),h=document.getElementById('top');if(f&&h&&'IntersectionObserver' in window)new IntersectionObserver(([x])=>f.classList.toggle('on',!x.isIntersecting),{rootMargin:'-80px 0px 0px'}).observe(h)})();</script>'''

    css = CSS % P
    titre = f"{nom} — Restaurant à {ville} · Réservation"
    desc = f"{nom}, restaurant à {ville}. Réservez votre table en un appel au {d['tel_aff']}."
    polices = "family=Playfair+Display:ital,wght@0,400..900;1,400..900&family=DM+Sans:opsz,wght@9..40,400..700"
    return (tete(titre, desc, polices, css)
            + f'\n<body class="v{v}"><a class="skip" href="#reserver">Aller à la réservation</a>{fil}\n{hero}\n<main>{une}{carte}{gal}{res}{infos}</main>\n{foot}\n{mbar}'
            + script_sms(d["tel"], nom) + REVEAL_JS + js + "\n</body>\n</html>\n")
