"""Pizzeria — « Napoli pop ».

Rouge tomate, crème, vert basilic. Bricolage Grotesque (titres généreux) + Shrikhand (accents).
Formes rondes : la pizza en disque central avec couronne de texte qui tourne, autocollants inclinés,
bandeau « À emporter · Sur place », carte en 4 parts (disque découpé), tickets de commande.

Variantes (d["v"]) :
  0 « Pomodoro » : héros rouge tomate, texte à gauche, disque à droite qui déborde du cadre.
  1 « Basilico » : héros crème, disque à gauche, texte à droite, accents vert basilic.
  2 « Forno »    : héros nuit de four (charbon + braise), titre pleine largeur, disque qui sort par le bas.
"""
import re
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

PAL = [
    # hbg/hink : héros ; acc : CTA ; acc2 : accent secondaire ; stk : autocollant
    dict(hbg="#c42a1f", hink="#fff4e0", hmut="#ffe1c9", bg="#fff4e0", ink="#2a120d", mut="#5c3a2f",
         acc="#c42a1f", on="#fff4e0", acc2="#1c6a39", stk="#ffcb47", cta_h="#fff4e0", cta_hink="#2a120d", band="#1c6a39", bandink="#fff4e0"),
    dict(hbg="#fff4e0", hink="#2a120d", hmut="#5c3a2f", bg="#fff4e0", ink="#2a120d", mut="#5c3a2f",
         acc="#1c6a39", on="#fff4e0", acc2="#c42a1f", stk="#ffcb47", cta_h="#c42a1f", cta_hink="#fff4e0", band="#c42a1f", bandink="#fff4e0"),
    dict(hbg="#1d1512", hink="#fff4e0", hmut="#e9d3bf", bg="#fff4e0", ink="#2a120d", mut="#5c3a2f",
         acc="#c42a1f", on="#fff4e0", acc2="#ff8a3d", stk="#ffcb47", cta_h="#ff8a3d", cta_hink="#1d1512", band="#ff8a3d", bandink="#1d1512"),
]

H1 = [("Une pizza", "chaude,", "tout de suite."), ("Croustillante.", "Généreuse.", "À {ville}."),
      ("La pizza", "qui fait", "revenir.")]

CARTE = [("Base tomate", "Les rouges, les classiques."), ("Base crème", "Les blanches, les gourmandes."),
         ("Desserts", "Pour finir sur une note sucrée."), ("Boissons", "De quoi accompagner.")]

CSS = r"""
:root{--hbg:%(hbg)s;--hink:%(hink)s;--hmut:%(hmut)s;--bg:%(bg)s;--ink:%(ink)s;--mut:%(mut)s;--acc:%(acc)s;--on:%(on)s;
--acc2:%(acc2)s;--stk:%(stk)s;--cta-h:%(cta_h)s;--cta-hink:%(cta_hink)s;--band:%(band)s;--bandink:%(bandink)s;
--tom:#c42a1f;--bas:#1c6a39;--crust:#e7b064;
--f:'Bricolage Grotesque',system-ui,-apple-system,'Segoe UI',sans-serif;--fun:'Shrikhand','Bricolage Grotesque',Georgia,serif;--pad:clamp(16px,4vw,56px);--max:1320px}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%%;scroll-behavior:smooth;overflow-x:clip}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.55 var(--f);overflow-x:clip}
img{display:block;max-width:100%%}
a{color:inherit}
h1,h2,h3,p{margin:0}
h1,h2,h3{font-family:var(--f);font-weight:800;letter-spacing:-.035em;line-height:.95;font-variation-settings:"wdth" 90}
:focus-visible{outline:3px solid var(--stk);outline-offset:3px;border-radius:6px}
.skip{position:absolute;left:-999px;top:8px;background:#000;color:#fff;padding:10px 14px;z-index:99}
.skip:focus{left:8px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.w{max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
.fun{font-family:var(--fun);font-weight:400;letter-spacing:0}
.pill{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:0 28px;border-radius:999px;
background:var(--cta-h);color:var(--cta-hink);font:800 1.05rem/1 var(--f);text-decoration:none;border:0;cursor:pointer;
box-shadow:0 5px 0 rgba(0,0,0,.28);transition:transform .2s,box-shadow .2s}
.pill:hover{transform:translateY(-2px);box-shadow:0 7px 0 rgba(0,0,0,.28)}
.pill:active{transform:translateY(3px);box-shadow:0 2px 0 rgba(0,0,0,.28)}
.pill svg{width:20px;height:20px}
.pill.ghost{background:transparent;color:var(--hink);box-shadow:inset 0 0 0 2px currentColor}
.pill.ghost:hover{transform:none;background:rgba(255,255,255,.08)}
.stk{display:inline-block;background:var(--stk);color:#2a120d;font:800 .95rem/1.15 var(--f);padding:10px 16px;border-radius:12px;
transform:rotate(-4deg);box-shadow:0 3px 0 rgba(0,0,0,.18)}

/* ---------- entête */
.top{background:var(--hbg);color:var(--hink)}
.top .w{display:flex;align-items:center;justify-content:space-between;gap:16px;height:78px}
.logo{font:400 clamp(1.3rem,2.2vw,1.8rem)/1 var(--fun);text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tags{display:flex;gap:8px;font:700 .82rem/1 var(--f);text-transform:uppercase;letter-spacing:.06em}
.tags span{border:2px solid currentColor;border-radius:999px;padding:8px 14px}
.top .pill{min-height:46px;padding:0 20px;font-size:.95rem}

/* ---------- héros */
.hero{background:var(--hbg);color:var(--hink);position:relative;overflow:hidden}
.hero .w{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:24px;align-items:center;min-height:calc(100svh - 78px - 64px);padding-top:24px;padding-bottom:40px}
.hero h1{font-size:clamp(3.2rem,7.6vw,7.4rem)}
.hero h1 .fun{display:inline-block;color:var(--stk);font-size:.9em;transform:rotate(-3deg);margin:.04em 0}
.v1 .hero h1 .fun{color:var(--tom)}
.v2 .hero h1 .fun{color:var(--acc2)}
.hero .sub{font-size:clamp(1.05rem,1.4vw,1.25rem);color:var(--hmut);max-width:40ch;margin:24px 0 30px}
.hero .acts{display:flex;gap:14px;flex-wrap:wrap}
.info{display:flex;gap:14px 28px;flex-wrap:wrap;margin-top:34px;padding-top:22px;border-top:2px dashed color-mix(in srgb,var(--hink) 40%%,transparent)}
.info div{min-width:0}
.info b{display:block;font:800 .78rem/1 var(--f);text-transform:uppercase;letter-spacing:.12em;color:var(--hmut);margin-bottom:6px}
.info p{font-weight:600;line-height:1.3}
.info a{text-underline-offset:3px}
.disc{position:relative;aspect-ratio:1;width:min(100%%,600px);justify-self:center}
.disc .ph{position:absolute;inset:11%%;border-radius:50%%;overflow:hidden;background:#8a8a8a;box-shadow:0 30px 60px -20px rgba(0,0,0,.5)}
.disc .ph img{width:100%%;height:100%%;object-fit:cover}
.ring{position:absolute;inset:0;width:100%%;height:100%%;animation:spin 40s linear infinite;color:var(--hink)}
.ring text{font:800 13px var(--f);letter-spacing:.14em;text-transform:uppercase;fill:currentColor}
.disc .stk{position:absolute;font-size:1.05rem}
.disc .s1{top:8%%;left:-2%%;transform:rotate(-10deg)}
.disc .s2{bottom:12%%;right:-3%%;transform:rotate(7deg);background:var(--bas);color:#fff4e0}
.disc .s3{bottom:2%%;left:10%%;transform:rotate(-5deg);background:#fff4e0;color:#2a120d}
@keyframes spin{to{transform:rotate(360deg)}}
.v0 .disc{width:min(118%%,680px);margin-right:-12%%}
.v1 .hero .w{grid-template-columns:minmax(0,1fr) minmax(0,1.05fr)}
.v1 .hero .disc{order:-1}
.v1 .hero::before{content:"";position:absolute;width:62vw;height:62vw;max-width:880px;max-height:880px;left:-16vw;top:50%%;transform:translateY(-50%%);border-radius:50%%;background:#f6dfb9}
.v1 .hero .w{position:relative}
.v1 .ring{color:var(--bas)}
.v2 .hero .w{grid-template-columns:1fr;min-height:auto;padding-bottom:0;gap:0}
.v2 .hero h1{font-size:clamp(3rem,8.4vw,8.6rem);max-width:none}
.v2 .hero .row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr) minmax(0,1fr);gap:24px;align-items:end}
.v2 .hero .row>.l{padding-bottom:48px}
.v2 .hero .row>.r{padding-bottom:48px}
.v2 .disc{width:100%%;max-width:560px;margin-bottom:-26%%;justify-self:center}
.v2 .disc .ph{box-shadow:0 0 0 10px rgba(255,138,61,.18),0 0 120px 30px rgba(255,120,40,.35)}
.v2 .hero .sub{margin:0 0 22px}
.v2 .hero h1{margin-bottom:28px}
.v2 .info{margin-top:0;border-top:0;padding-top:0;flex-direction:column}

/* ---------- bandeau */
.bandw{overflow:hidden;margin-top:-40px;padding:26px 0;position:relative;z-index:3}
.band{background:var(--band);color:var(--bandink);transform:rotate(-1.6deg);margin:0 -20px;overflow:hidden;
border-block:3px solid #2a120d}
.band div{display:flex;width:max-content;animation:defile 32s linear infinite}
.band span{font:800 clamp(1.3rem,2.4vw,2rem)/1 var(--f);text-transform:uppercase;letter-spacing:-.01em;padding:18px 0;white-space:nowrap}
.band i{font-style:normal;font-family:var(--fun);padding:0 .6em;color:var(--stk)}
.v2 .band i{color:#fff4e0}
@keyframes defile{to{transform:translateX(-50%%)}}

/* ---------- sections */
.sec{padding:clamp(56px,9vw,130px) 0}
.eyb{display:inline-block;font:800 .82rem/1 var(--f);text-transform:uppercase;letter-spacing:.14em;color:var(--acc);margin-bottom:18px}
.h{font-size:clamp(2.5rem,5.6vw,5rem)}
.h .fun{color:var(--tom);font-size:.92em}
.lead{color:var(--mut);font-size:1.12rem;max-width:46ch;margin-top:18px}

.parts{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(30px,6vw,90px);align-items:center}
.pz{width:100%%;max-width:520px;justify-self:center;overflow:visible}
.pz .sl{transition:transform .45s cubic-bezier(.3,1.4,.5,1);transform-origin:200px 200px}
.pz text{font:400 34px var(--fun);fill:#fff4e0}
.parts ol{list-style:none;margin:34px 0 0;padding:0;border-top:3px solid var(--ink)}
.parts li{display:grid;grid-template-columns:64px 1fr;gap:4px 18px;align-items:baseline;padding:20px 0;border-bottom:3px solid var(--ink);cursor:default}
.parts li .fun{grid-row:span 2;font-size:2.6rem;line-height:1;color:var(--tom)}
.parts li b{font:800 clamp(1.5rem,2.6vw,2.2rem)/1 var(--f);letter-spacing:-.03em}
.parts li span{color:var(--mut)}
.parts:has(li:nth-child(1):hover) .sl1{transform:translate(10px,-10px)}
.parts:has(li:nth-child(2):hover) .sl2{transform:translate(10px,10px)}
.parts:has(li:nth-child(3):hover) .sl3{transform:translate(-10px,10px)}
.parts:has(li:nth-child(4):hover) .sl4{transform:translate(-10px,-10px)}
.later{margin-top:22px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.later p{font-weight:700}

.how{background:var(--ink);color:#fff4e0}
.how .h .fun{color:var(--stk)}
.tix{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:48px}
.tik{position:relative;background:#fff4e0;color:#2a120d;padding:30px 28px 28px;border-radius:18px;
-webkit-mask:radial-gradient(circle 14px at 0 62%%,#0000 98%%,#000) left/51%% 100%% no-repeat,radial-gradient(circle 14px at 100%% 62%%,#0000 98%%,#000) right/51%% 100%% no-repeat;
mask:radial-gradient(circle 14px at 0 62%%,#0000 98%%,#000) left/51%% 100%% no-repeat,radial-gradient(circle 14px at 100%% 62%%,#0000 98%%,#000) right/51%% 100%% no-repeat}
.tik:nth-child(2){transform:rotate(1.5deg) translateY(14px)}
.tik:nth-child(3){transform:rotate(-1.2deg)}
.tik .n{font:400 4.2rem/1 var(--fun);color:var(--tom)}
.tik h3{font-size:1.7rem;margin:10px 0 18px}
.tik p{border-top:2px dashed rgba(42,18,13,.35);padding-top:16px;color:#5c3a2f}

.cmd{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,6vw,90px);align-items:center}
.cmd .tel{display:block;font:800 clamp(2.2rem,5vw,4.2rem)/1 var(--f);letter-spacing:-.04em;text-decoration:none;color:var(--tom);margin:26px 0 8px}
.cmd .tel:hover{text-decoration:underline;text-decoration-thickness:4px;text-underline-offset:8px}
.duo{position:relative;height:380px;margin-top:40px}
.duo figure{position:absolute;margin:0;border-radius:50%%;overflow:hidden;background:#8a8a8a;border:8px solid #fff4e0;box-shadow:0 20px 40px -18px rgba(0,0,0,.45)}
.duo figure img{width:100%%;height:100%%;object-fit:cover}
.duo .a{width:300px;height:300px;left:0;top:0}
.duo .b{width:210px;height:210px;left:240px;top:150px}
.duo .stk{position:absolute;left:250px;top:40px;transform:rotate(8deg);background:var(--tom);color:#fff4e0}
.bon{background:#fff;border-radius:22px;padding:32px clamp(20px,3vw,40px);box-shadow:0 0 0 3px var(--ink),10px 10px 0 var(--ink)}
.bon .hd{display:flex;justify-content:space-between;align-items:center;gap:12px;border-bottom:3px dashed var(--ink);padding-bottom:16px;margin-bottom:20px}
.bon .hd h3{font-size:2rem}
.bon .hd span{font:400 1.1rem var(--fun);color:var(--tom);white-space:nowrap}
.mode{display:flex;flex-wrap:wrap;gap:8px;border:0;padding:0;margin:0 0 16px}
.mode legend{font:800 .78rem/1 var(--f);text-transform:uppercase;letter-spacing:.1em;margin-bottom:10px;padding:0}
.mode label{position:relative}
.mode input{position:absolute;opacity:0;inset:0}
.mode span{display:inline-block;padding:10px 16px;border-radius:999px;border:2px solid var(--ink);font-weight:700;cursor:pointer}
.mode input:checked+span{background:var(--ink);color:#fff4e0}
.mode input:focus-visible+span{outline:3px solid var(--tom);outline-offset:2px}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.fg .full{grid-column:1/-1}
.fg label{display:block;font:800 .78rem/1 var(--f);text-transform:uppercase;letter-spacing:.1em;margin-bottom:8px}
.fg input,.fg select,.fg textarea{width:100%%;font:500 1rem var(--f);color:var(--ink);background:#fff4e0;border:2px solid var(--ink);border-radius:14px;padding:13px 14px}
.fg textarea{min-height:92px;resize:vertical}
.fg input:focus,.fg select:focus,.fg textarea:focus{outline:none;box-shadow:0 0 0 3px var(--stk)}
.fg .pill{grid-column:1/-1;background:var(--tom);color:#fff4e0;width:100%%;margin-top:6px}
.err{grid-column:1/-1;color:#a3170f;font-weight:800;min-height:1.2em}
.hint{grid-column:1/-1;font-size:.88rem;color:var(--mut)}

.prat{background:#f6dfb9}
.prat .g{display:grid;grid-template-columns:1fr 1fr 1.2fr;gap:24px;margin-top:40px;align-items:start}
.card{background:#fff4e0;border-radius:24px;padding:28px;border:3px solid var(--ink)}
.card h3{font-size:1.6rem;margin-bottom:14px;display:flex;align-items:center;gap:10px}
.card h3 i{width:14px;height:14px;border-radius:50%%;background:var(--tom);display:block}
.card.hor{background:var(--stk);transform:rotate(-1.5deg)}
.card ul{list-style:none;padding:0;margin:0;font-weight:700}
.card li{padding:8px 0;border-bottom:2px dashed rgba(42,18,13,.3)}
.card li:last-child{border:0}
.card p+p{margin-top:12px}
.card .lk{font-weight:800;color:var(--tom)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:#fff;border:2px solid var(--ink);border-radius:999px;padding:6px 12px;font-weight:700;font-size:.9rem}
.chips span:first-child{background:var(--ink);color:#fff4e0}

footer{background:var(--tom);color:#fff4e0;padding:60px 0 130px;overflow:hidden}
footer .big{font:400 var(--fb)/1.05 var(--fun);letter-spacing:0;white-space:nowrap}
footer .ln{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;margin-top:26px;padding-top:22px;border-top:3px solid #fff4e0}
footer .m{max-width:64ch;font-size:.9rem;color:#ffe1c9}
footer a{font-weight:800;text-decoration:none}

.mbar{display:none}
.rv{opacity:0;transform:translateY(26px) scale(.98);transition:opacity .7s,transform .7s cubic-bezier(.3,1.3,.5,1)}
.rv.in{opacity:1;transform:none}

@media (max-width:980px){
 .tags{display:none}
 .hero .w,.v1 .hero .w{grid-template-columns:1fr;min-height:auto}
 .v1 .hero .disc{order:0}
 .disc,.v0 .disc{width:min(86vw,440px);margin:0 auto}
 .v2 .hero .row{grid-template-columns:1fr}
 .v2 .disc{order:3;width:min(86vw,440px);margin-bottom:-30%%}
 .v2 .hero .row>.l,.v2 .hero .row>.r{padding-bottom:0}
 .parts,.cmd{grid-template-columns:1fr}
 .tix{grid-template-columns:1fr}
 .tik:nth-child(2){transform:rotate(1deg)}
 .prat .g{grid-template-columns:1fr}
}
@media (max-width:720px){
 body{font-size:16px}
 .top .w{height:64px}
 .top .pill{display:none}
 .hero .w{padding-top:18px;padding-bottom:26px;gap:18px}
 .hero h1{font-size:clamp(2.7rem,13.2vw,4rem)}
 .v2 .hero h1{font-size:clamp(2.6rem,12.6vw,4rem)}
 .hero .sub,.v2 .hero .sub{margin:16px 0 18px;font-size:1rem}
 .v2 .hero .row{gap:0}
 .v2 .hero h1{margin-bottom:0}
 .v2 .hero .row>.r{margin-top:22px;margin-bottom:8px}
 .hero .acts .pill{flex:1}
 .hero .acts .ghost{display:none}
 .info{margin-top:20px;padding-top:16px;gap:12px 22px}
 .info>div{flex:1 1 40%%}
 .v2 .info{flex-direction:row}
 .disc,.v0 .disc,.v2 .disc{width:min(80vw,330px)}
 .disc .stk{font-size:.85rem;padding:8px 12px}
 .ring text{font-size:14px}
 .pz{max-width:300px}
 .duo{height:280px;margin-top:30px}
 .duo .a{width:220px;height:220px}
 .duo .b{width:160px;height:160px;left:auto;right:0;top:110px}
 .duo .stk{left:auto;right:10px;top:10px}
 .bon{box-shadow:0 0 0 3px var(--ink),6px 6px 0 var(--ink)}
 .bon .hd{flex-direction:column;align-items:flex-start}
 .fg{grid-template-columns:1fr}
 .mbar{display:grid;grid-template-columns:1fr auto;gap:8px;position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom));z-index:50}
 .mbar a{display:flex;align-items:center;justify-content:center;gap:10px;min-height:58px;border-radius:999px;text-decoration:none;font:800 1.05rem/1 var(--f);box-shadow:0 8px 24px -6px rgba(0,0,0,.45)}
 .mbar .c{background:var(--tom);color:#fff4e0;border:3px solid #fff4e0}
 .mbar .i{background:#fff4e0;color:#2a120d;width:58px;border:3px solid #2a120d}
 .mbar svg{width:22px;height:22px}
}
@media (prefers-reduced-motion:reduce){
 *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
 .rv{opacity:1;transform:none}
}
"""

TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>'

# disque « carte en 4 parts » : croûte, sauce, garnitures décoratives
def _pizza():
    q = [("M200 200 L200 30 A170 170 0 0 1 370 200Z", 268, 150),
         ("M200 200 L370 200 A170 170 0 0 1 200 370Z", 268, 286),
         ("M200 200 L200 370 A170 170 0 0 1 30 200Z", 120, 286),
         ("M200 200 L30 200 A170 170 0 0 1 200 30Z", 120, 150)]
    out = ['<svg class="pz rv" viewBox="0 0 400 400" role="img" aria-label="La carte en quatre parts">']
    deco = [(250, 95, 1), (320, 250, 0), (150, 320, 1), (90, 160, 0), (300, 150, 1), (240, 320, 0), (110, 250, 1), (170, 90, 0)]
    for i, (dp, tx, ty) in enumerate(q):
        out.append(f'<g class="sl sl{i + 1}"><path d="{dp}" fill="#e7b064" stroke="#2a120d" stroke-width="4"/>'
                   f'<path d="{dp}" fill="#c42a1f" transform="translate(200 200) scale(.84) translate(-200 -200)"/>')
        for (x, y, t) in deco[i * 2:i * 2 + 2]:
            out.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#fff4e0"/>' if t else
                       f'<ellipse cx="{x}" cy="{y}" rx="16" ry="8" fill="#1c6a39" transform="rotate(-30 {x} {y})"/>')
        out.append(f'<text x="{tx}" y="{ty}" text-anchor="middle">{i + 1}</text></g>')
    out.append('</svg>')
    return "".join(out)


def _horaires(d):
    h = d.get("horaires") or ""
    return [x.strip() for x in re.split(r"[;\n|]+", h) if x.strip()] if h else None


def page(d):
    v = d.get("v", 0) % 3
    nom, ville, cp = d["nom"], d["ville"], d.get("cp", "")
    N, V = e(nom), e(ville)
    tel, ta, maps = e(d["tel"]), e(d["tel_aff"]), e(d["maps"])
    ph = d.get("photos") or [["", "Pizza"]]
    ph = (ph * 4)[:max(4, len(ph))]
    img = lambda i, w, eager=False: (f'<img src="{photo(ph[i][0], w)}" alt="{e(ph[i][1])}" '
                                     + ('fetchpriority="high"' if eager else 'loading="lazy"') + ' decoding="async">')
    hor = _horaires(d)
    hor_txt = "<br>".join(e(x) for x in hor) if hor else "À confirmer — appelez-nous"
    lieu = (e(d["adresse"]) + ", " if d.get("adresse") else "") + V + (" " + e(cp) if cp else "")
    note, avis = d.get("note"), d.get("avis") or 0
    a, b, c = (x.replace("{ville}", ville) for x in H1[v])

    ring_txt = f"Commandez par téléphone ✺ À emporter ✺ Sur place ✺ {ville} ✺ "
    ring = (f'<svg class="ring" viewBox="0 0 400 400" aria-hidden="true"><defs><path id="cr" d="M200 200m-186 0a186 186 0 1 1 372 0a186 186 0 1 1 -372 0"/></defs>'
            f'<text><textPath href="#cr" textLength="1160" lengthAdjust="spacing">{e((ring_txt * 2).upper())}</textPath></text></svg>')
    stk_note = f'<span class="stk s3">★ {e(note)}/5 · {avis} avis</span>' if note else ""
    disc = (f'<div class="disc">{ring}<div class="ph">{img(0, 1200, True)}</div>'
            f'<span class="stk s1">Sur place</span><span class="stk s2">À emporter</span>{stk_note}</div>')
    info = (f'<div class="info"><div><b>Horaires</b><p>{hor_txt}</p></div>'
            f'<div><b>Adresse</b><p>{lieu} · <a href="{maps}" target="_blank" rel="noopener">Itinéraire</a></p></div></div>')
    h1 = f'<h1>{e(a)} <span class="fun">{e(b)}</span><br>{e(c)}<span class="sr"> — {N}, pizzeria à {V}</span></h1>'
    sub = f'<p class="sub">{N}, pizzeria à {V}. Sur place ou à emporter : un appel suffit pour commander.</p>'
    acts = (f'<div class="acts"><a class="pill" href="tel:{tel}">{TEL}Commander · {ta}</a>'
            f'<a class="pill ghost" href="#commande">Commander par SMS</a></div>')

    if v == 2:
        hero_in = (f'<div class="w">{h1}<div class="row"><div class="l">{sub}{acts}</div>{disc}<div class="r">{info}</div></div></div>')
    else:
        hero_in = f'<div class="w"><div class="txt">{h1}{sub}{acts}{info}</div>{disc}</div>'

    top = (f'<header class="top"><div class="w"><a class="logo" href="#top">{N}</a>'
           f'<div class="tags" aria-hidden="true"><span>Sur place</span><span>À emporter</span></div>'
           f'<a class="pill" href="tel:{tel}">{TEL}{ta}</a></div></header>')
    hero = f'<section class="hero" id="top">{hero_in}</section>'
    bt = f'<span>À emporter<i>✺</i>Sur place<i>✺</i>Commandez par téléphone<i>✺</i>{V}<i>✺</i></span>'
    band = f'<div class="bandw"><div class="band" aria-hidden="true"><div>{bt}{bt}{bt}{bt}</div></div></div>'

    lis = "".join(f'<li><span class="fun">{i + 1}</span><b>{x}</b><span>{y}</span></li>' for i, (x, y) in enumerate(CARTE))
    carte = f'''<section class="sec" id="carte"><div class="w parts">{_pizza()}
<div class="rv"><span class="eyb">La carte</span><h2 class="h">La carte <span class="fun">en 4 parts.</span></h2>
<ol>{lis}</ol>
<div class="later"><span class="stk">La carte complète sera ajoutée avec vos pizzas.</span><p>Une envie, une question ? <a href="tel:{tel}">Appelez-nous.</a></p></div></div>
</div></section>'''

    tix = [("Vous appelez", "Au " + d["tel_aff"] + ", ou par SMS avec le bon de commande."),
           ("On prépare", "On note votre commande et l’heure qui vous arrange."),
           ("Vous passez", "Sur place ou à emporter. Livraison ? Demandez-nous.")]
    how = '<section class="sec how"><div class="w"><span class="eyb" style="color:var(--stk)">Commander</span><h2 class="h rv">Trois étapes, <span class="fun">zéro prise de tête.</span></h2><div class="tix">' + "".join(
        f'<div class="tik rv"><div class="n">{i + 1}</div><h3>{x}</h3><p>{e(y)}</p></div>' for i, (x, y) in enumerate(tix)) + '</div></div></section>'

    modes = "".join(f'<label><input type="radio" name="objet" value="{x}"{" checked" if i == 0 else ""}><span>{x}</span></label>'
                    for i, x in enumerate(["À emporter", "Sur place", "Livraison ?", "Grosse commande"]))
    quand = "".join(f"<option>{x}</option>" for x in ["Dès que possible", "Ce midi", "Ce soir", "Un autre jour"])
    cmd = f'''<section class="sec" id="commande"><div class="w cmd">
<div class="rv"><span class="eyb">Une petite faim ?</span><h2 class="h">Commandez, <span class="fun">on s’occupe du four.</span></h2>
<p class="lead">Le plus rapide, c’est le téléphone. Vous pouvez aussi préparer votre commande ici : elle part par SMS.</p>
<a class="tel" href="tel:{tel}">{ta}</a>
<div class="duo" aria-hidden="false"><figure class="a">{img(1, 700)}</figure><figure class="b">{img(2, 500)}</figure><span class="stk">Commande par téléphone</span></div></div>
<form id="demande" class="bon rv" novalidate><div class="hd"><h3>Bon de commande</h3><span>{N}</span></div>
<fieldset class="mode"><legend>Comment ?</legend>{modes}</fieldset>
<div class="fg"><div><label for="f-nom">Nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>
<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div>
<div class="full"><label for="f-date">Pour quand ?</label><select id="f-date" name="date">{quand}</select></div>
<div class="full"><label for="f-msg">Votre commande</label><textarea id="f-msg" name="msg" placeholder="Ex. : 2 pizzas base tomate, 1 base crème, vers 20 h…"></textarea></div>
<p class="err" data-err role="alert"></p>
<button class="pill" type="submit">{TEL}Envoyer par SMS</button>
<p class="hint">Votre application SMS s’ouvre avec la commande prête à envoyer.</p></div></form>
</div></section>'''

    hor_li = "".join(f"<li>{e(x)}</li>" for x in hor) if hor else "<li>Horaires à confirmer — appelez-nous</li>"
    chips = "".join(f"<span>{e(x)}</span>" for x in (d.get("villes") or [ville])[:12])
    prat = f'''<section class="sec prat" id="infos"><div class="w"><span class="eyb">Infos pratiques</span><h2 class="h rv">On vous attend <span class="fun">à {V}.</span></h2>
<div class="g"><div class="card hor rv"><h3><i></i>Horaires</h3><ul>{hor_li}</ul></div>
<div class="card rv"><h3><i></i>Adresse</h3><p>{N}<br>{lieu}</p><p><a class="lk" href="{maps}" target="_blank" rel="noopener">Itinéraire →</a></p><p><a class="lk" href="tel:{tel}">{ta}</a></p></div>
<div class="card rv"><h3><i></i>Dans le coin</h3><p style="margin-bottom:14px">Livraison ? Demandez-nous si on livre chez vous.</p><div class="chips">{chips}</div></div></div></div></section>'''

    fb = f"clamp(1.6rem,{min(10, 86 / (0.66 * max(len(nom), 6))):.2f}vw,8.4rem)"
    foot = f'''<footer><div class="w"><p class="big" style="--fb:{fb}">{N}</p><div class="ln"><p class="m">Pizzeria à {V} — sur place et à emporter. {e(MENTION)} © <span id="yr"></span></p>
<a href="tel:{tel}">{ta}</a></div></div></footer>'''
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a class="c" href="tel:{tel}">{TEL}Commander</a>'
            f'<a class="i" href="{maps}" target="_blank" rel="noopener" aria-label="Itinéraire">{PIN}</a></nav>')

    css = CSS % PAL[v]
    polices = "family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Shrikhand"
    titre = f"{nom} — Pizzeria à {ville} · Sur place et à emporter"
    desc = f"{nom}, pizzeria à {ville} : sur place et à emporter. Commandez au {d['tel_aff']}."
    return (tete(titre, desc, polices, css)
            + f'\n<body class="v{v}"><a class="skip" href="#commande">Aller à la commande</a>\n{top}\n<main>{hero}{band}{carte}{how}{cmd}{prat}</main>\n{foot}\n{mbar}'
            + script_sms(d["tel"], nom) + REVEAL_JS + "\n</body>\n</html>\n")
