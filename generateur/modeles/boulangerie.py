"""Boulangerie — « Fournil ».

Blanc farine, blé doré, brun croûte. Young Serif (titres) + Karla (texte).
Composition douce : fenêtres en arc, photos rondes, horaires présentés comme une ardoise
de comptoir, rubriques Pains / Viennoiseries / Pâtisseries sans produits ni prix inventés,
commande à l'avance par téléphone.

Variantes (d["v"]) :
  0 « Farine » : fond farine, composition centrée, grande arche au centre et ardoise posée dessus.
  1 « Croûte » : héros brun croûte (soir de fournil), texte à gauche, deux arches décalées à droite.
  2 « Blé »    : héros blé doré, grande miche ronde coupée par le bord gauche, ardoise suspendue.
"""
import re
from commun import e, photo, tete, MENTION, script_sms, REVEAL_JS

PAL = [
    dict(hbg="#faf6ee", hink="#2d1d12", hmut="#5e4632", acc="#6b3f1d", on="#faf6ee", gold="#8a5a12", wheat="#d9a441",
         bg="#faf6ee", alt="#f2e8d6", soft="#efe2c9"),
    dict(hbg="#3b2315", hink="#fbf3e4", hmut="#e8d5b9", acc="#e8b75c", on="#2d1d12", gold="#8a5a12", wheat="#e8b75c",
         bg="#fbf6ec", alt="#f3e7d2", soft="#5a3822"),
    dict(hbg="#ecc979", hink="#2d1d12", hmut="#4a3220", acc="#2d1d12", on="#fbf3e4", gold="#7a4e0f", wheat="#a8741c",
         bg="#fbf6ec", alt="#f4e8cf", soft="#f6dc9f"),
]

H1 = [("Du bon pain,", "tous les matins."), ("Croustillant dehors,", "moelleux dedans."), ("Votre boulangerie", "à {ville}.")]

RUBRIQUES = [("Pains", "Le pain du quotidien et les pains spéciaux."),
             ("Viennoiseries", "Pour le petit-déjeuner et le goûter."),
             ("Pâtisseries", "Pour le dessert et les grandes occasions.")]

CSS = r"""
:root{--hbg:%(hbg)s;--hink:%(hink)s;--hmut:%(hmut)s;--acc:%(acc)s;--on:%(on)s;--gold:%(gold)s;--wheat:%(wheat)s;
--bg:%(bg)s;--alt:%(alt)s;--soft:%(soft)s;--ink:#2d1d12;--mut:#5e4632;--crust:#6b3f1d;--slate:#262523;--chalk:#f4efe4;
--serif:'Young Serif',Georgia,'Times New Roman',serif;--sans:'Karla',system-ui,-apple-system,'Segoe UI',sans-serif;--pad:clamp(18px,4vw,56px);--max:1200px}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%%;scroll-behavior:smooth;overflow-x:clip}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17.5px/1.65 var(--sans);overflow-x:clip}
img{display:block;max-width:100%%}
a{color:inherit}
h1,h2,h3,p{margin:0}
h1,h2,h3{font-family:var(--serif);font-weight:400;line-height:1.08;letter-spacing:-.01em}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:8px;background:#000;color:#fff;padding:10px 14px;z-index:99}
.skip:focus{left:8px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.w{max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
.eyb{display:inline-flex;align-items:center;gap:10px;font:700 .8rem/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--gold)}
.eyb svg{width:18px;height:18px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 30px;border-radius:999px;
background:var(--acc);color:var(--on);font:700 1rem/1 var(--sans);text-decoration:none;border:2px solid var(--acc);cursor:pointer;transition:background .25s,color .25s}
.btn:hover{background:transparent;color:var(--acc)}
.btn.o{background:transparent;color:var(--hink);border-color:currentColor}
.btn.o:hover{background:var(--hink);color:var(--hbg)}
.btn svg{width:19px;height:19px}
.wh{color:var(--wheat)}

/* ---------- entête */
.top{background:var(--hbg);color:var(--hink)}
.top .w{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:80px;gap:16px}
.top nav{display:flex;gap:26px;font-weight:600}
.top nav a{text-decoration:none}
.top nav a:hover{text-decoration:underline;text-underline-offset:4px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font:400 1.4rem/1 var(--serif);white-space:nowrap;justify-self:center}
.logo svg{width:24px;height:24px;color:var(--wheat)}
.top .tl{justify-self:end;font-weight:700;text-decoration:none;display:flex;gap:8px;align-items:center}
.top .tl svg{width:18px;height:18px}

/* ---------- ardoise */
.ardoise{background:var(--slate);color:var(--chalk);padding:22px 26px;border:9px solid #8a6a4a;border-radius:6px;
box-shadow:inset 0 0 0 1px rgba(0,0,0,.4),0 18px 36px -14px rgba(45,29,18,.55);font-family:var(--sans)}
.ardoise .t{font:400 1.45rem/1.1 var(--serif);color:var(--chalk);display:flex;justify-content:space-between;gap:10px;align-items:baseline;
border-bottom:1.5px dashed rgba(244,239,228,.45);padding-bottom:10px;margin-bottom:10px}
.ardoise .t small{font:700 .72rem/1 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:#f0cf8a}
.ardoise ul{list-style:none;margin:0;padding:0}
.ardoise li{padding:4px 0;font-size:1.02rem}
.ardoise .ad{margin-top:10px;padding-top:10px;border-top:1.5px dashed rgba(244,239,228,.45);font-size:.98rem}
.ardoise a{color:#f0cf8a;font-weight:700}

/* ---------- héros 0 : Farine (centré, arche) */
.hero{background:var(--hbg);color:var(--hink);position:relative;overflow:hidden}
.h0 .w{text-align:center;padding-top:clamp(18px,4vh,40px);padding-bottom:70px}
.h0 h1{font-size:clamp(2.4rem,4.8vw,4.5rem);margin:14px auto 0;max-width:22ch}
.h0 h1 span{color:var(--gold);display:block}
.h0 .sub{color:var(--hmut);max-width:48ch;margin:16px auto 24px}
.h0 .acts{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.h0 .stage{position:relative;display:grid;grid-template-columns:1fr minmax(0,440px) 1fr;align-items:end;gap:clamp(16px,3vw,40px);margin-top:34px}
.arch{border-radius:999px 999px 0 0;overflow:hidden;background:#8a8a8a;position:relative}
.arch img,.round img{width:100%%;height:100%%;object-fit:cover}
.h0 .main{height:clamp(380px,52vh,520px)}
.round{border-radius:50%%;overflow:hidden;background:#8a8a8a;aspect-ratio:1}
.h0 .l{justify-self:end;width:min(100%%,240px);margin-bottom:40px}
.h0 .r{justify-self:start;align-self:start;margin-top:30px;width:min(100%%,300px);text-align:left}
.h0 .note,.note{display:inline-flex;align-items:center;gap:8px;margin-top:18px;font-weight:700;color:var(--hink)}
.note b{font:400 1.5rem/1 var(--serif);color:var(--gold)}
.h0 .stage::before{content:"";position:absolute;left:50%%;bottom:-70px;width:120vw;height:90px;transform:translateX(-50%%);background:var(--alt);z-index:0}
.h0 .stage>*{position:relative;z-index:1}

/* ---------- héros 1 : Croûte (deux arches) */
.h1 .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,5vw,80px);align-items:center;min-height:calc(100svh - 80px);padding-top:30px;padding-bottom:60px}
.h1 h1{font-size:clamp(2.4rem,4.3vw,4.1rem);margin:16px 0 0}
.h1 h1 span{color:var(--wheat);display:block}
.h1 .sub{color:var(--hmut);max-width:44ch;margin:20px 0 28px}
.h1 .acts{display:flex;gap:12px;flex-wrap:wrap}
.h1 .ardoise{margin-top:34px;max-width:440px;border-color:#a07a52}
.h1 .pair{position:relative;height:min(640px,78svh)}
.h1 .pair .a{position:absolute;left:0;top:0;width:60%%;height:86%%;border:10px solid var(--soft)}
.h1 .pair .b{position:absolute;right:0;bottom:0;width:48%%;height:62%%;border:10px solid var(--soft)}
.h1 .pair .sun{position:absolute;right:6%%;top:8%%;width:120px;height:120px;border-radius:50%%;border:1.5px solid var(--wheat);display:grid;place-items:center;text-align:center;
font:400 1rem/1.15 var(--serif);color:var(--wheat);padding:14px;animation:spin 50s linear infinite}
.h1 .note{color:var(--hink)}
.v1 .hero .eyb,.v1 .hero .note b,.v1 .hor .note b{color:#e8b75c}
@keyframes spin{to{transform:rotate(360deg)}}

/* ---------- héros 2 : Blé (miche ronde + ardoise suspendue) */
.h2 .w{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(20px,4vw,60px);align-items:center;min-height:calc(100svh - 80px);padding-top:20px;padding-bottom:60px}
.h2 .loaf{position:relative;width:min(56vw,760px);aspect-ratio:1;margin-left:calc(-1 * min(14vw,200px));border-radius:50%%;overflow:hidden;background:#8a8a8a;
box-shadow:0 0 0 14px rgba(255,255,255,.35),0 0 0 15px rgba(45,29,18,.25)}
.h2 .loaf img{width:100%%;height:100%%;object-fit:cover}
.h2 h1{font-size:clamp(2.6rem,5.4vw,5rem);margin:16px 0 0}
.h2 h1 span{color:var(--crust);display:block}
.h2 .sub{color:var(--hmut);max-width:42ch;margin:18px 0 26px}
.h2 .acts{display:flex;gap:12px;flex-wrap:wrap}
.h2 .acts .btn.o{color:var(--hink)}
.hang{position:relative;margin-top:56px;max-width:400px;transform:rotate(-1.5deg);transform-origin:50%% -50px;animation:swing 6s ease-in-out infinite alternate}
@keyframes swing{from{transform:rotate(-1.5deg)}to{transform:rotate(1deg)}}
.hang::before,.hang::after{content:"";position:absolute;top:-50px;width:2px;height:50px;background:#5e4632}
.hang::before{left:18%%}
.hang::after{right:18%%}

/* ---------- sections */
.sec{padding:clamp(70px,10vw,140px) 0}
.ttl{text-align:center;max-width:780px;margin:0 auto}
.ttl h2{font-size:clamp(2.2rem,4.6vw,3.8rem);margin-top:14px}
.ttl h2 em{font-style:normal;color:var(--gold)}
.ttl p{color:var(--mut);margin-top:16px}
.orn{display:block;width:120px;height:20px;margin:22px auto 0;color:var(--wheat)}

.cpt{background:var(--alt)}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(18px,3vw,40px);margin-top:56px}
.trio article{text-align:center}
.trio .arch{height:clamp(300px,34vw,420px);border:8px solid var(--bg);box-shadow:0 0 0 1px rgba(45,29,18,.15)}
.trio article:nth-child(2){transform:translateY(40px)}
.trio .arch img{transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.trio article:hover .arch img{transform:scale(1.05)}
.trio h3{font-size:2rem;margin-top:22px}
.trio p{color:var(--mut);margin-top:6px}
.trio .num{display:inline-block;font:700 .8rem/1 var(--sans);letter-spacing:.2em;color:var(--gold);margin-top:18px}
.trio-note{text-align:center;margin-top:80px;font:400 1.2rem/1.4 var(--serif);color:var(--crust)}

.cmd .grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,6vw,90px);align-items:center}
.steps{list-style:none;margin:34px 0 0;padding:0;counter-reset:s}
.steps li{display:grid;grid-template-columns:62px 1fr;gap:18px;align-items:start;padding:18px 0;border-top:1px solid rgba(45,29,18,.2)}
.steps li::before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:62px;height:74px;border-radius:999px 999px 8px 8px;background:var(--soft);
font:400 1.7rem/1 var(--serif);color:var(--crust)}
.v1 .steps li::before{background:#ead9bd}
.steps b{display:block;font:400 1.35rem/1.2 var(--serif);margin-top:6px}
.steps span{color:var(--mut)}
.cmd .tel{display:inline-block;margin-top:26px;font:400 clamp(1.9rem,3.6vw,2.8rem)/1 var(--serif);color:var(--crust);text-decoration:none;border-bottom:2px solid var(--wheat);padding-bottom:6px}
.cmd .tel:hover{border-color:var(--crust)}
.form{background:#fff;border-radius:999px 999px 18px 18px;padding:clamp(70px,9vw,110px) clamp(22px,4vw,50px) 36px;text-align:center;box-shadow:0 0 0 1px rgba(45,29,18,.12),0 30px 60px -30px rgba(45,29,18,.4)}
.form h3{font-size:2rem;margin-top:10px}
.form .fg{display:grid;gap:14px;margin-top:24px;text-align:left}
.form .two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.form label{display:block;font:700 .78rem/1 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--mut);margin-bottom:7px}
.form input,.form select,.form textarea{width:100%%;font:400 1rem var(--sans);color:var(--ink);background:var(--bg);border:1.5px solid rgba(45,29,18,.35);border-radius:12px;padding:13px 14px}
.form textarea{min-height:90px;resize:vertical}
.form input:focus,.form select:focus,.form textarea:focus{outline:none;border-color:var(--crust);box-shadow:0 0 0 3px rgba(217,164,65,.45)}
.form .btn{width:100%%;background:var(--crust);border-color:var(--crust);color:#faf6ee}
.form .btn:hover{background:transparent;color:var(--crust)}
.err{color:#a3240f;font-weight:700;min-height:1.2em;text-align:center}
.hint{font-size:.88rem;color:var(--mut);text-align:center}

.hor{background:var(--soft);color:var(--ink)}
.v1 .hor{color:#fbf3e4}
.v1 .hor .ttl p,.v1 .hor .lieu p{color:#e8d5b9}
.v1 .hor .eyb{color:#e8b75c}
.hor .grid{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(30px,6vw,80px);align-items:center;margin-top:50px}
.hor .ardoise{padding:34px 38px;border-width:14px}
.hor .ardoise .t{font-size:2rem}
.hor .ardoise li{font-size:1.2rem;padding:8px 0;border-bottom:1px dotted rgba(244,239,228,.3)}
.lieu h3{font-size:1.8rem}
.lieu p{color:var(--mut);margin-top:10px}
.lieu .lk{font-weight:700;color:inherit}
.lieu .villes{margin-top:22px;padding-top:18px;border-top:1px solid rgba(127,100,70,.35);font-size:.98rem}

footer{padding:70px 0 130px;text-align:center;background:var(--bg)}
footer .nm{font:400 clamp(2rem,4vw,3rem)/1.1 var(--serif)}
footer svg{width:40px;height:40px;color:var(--wheat);margin:0 auto 12px;display:block}
footer .m{color:var(--mut);font-size:.9rem;max-width:60ch;margin:18px auto 0}
footer a{font-weight:700}

.mbar{display:none}
.rv{opacity:0;transform:translateY(24px);transition:opacity .9s,transform .9s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
.trio article.rv.in:nth-child(2){transform:translateY(40px)}

@media (max-width:980px){
 .top nav{display:none}
 .top .w{grid-template-columns:1fr auto}
 .logo{justify-self:start}
 .h1 .w,.h2 .w{grid-template-columns:1fr;min-height:auto}
 .h1 .pair{height:420px;order:-1}
 .h2 .loaf{width:min(92vw,520px);margin:0 auto 0 -20vw}
 .cmd .grid,.hor .grid{grid-template-columns:1fr}
}
@media (max-width:720px){
 body{font-size:16.5px}
 .top .w{height:62px}
 .top .tl span{display:none}
 .logo{font-size:1.15rem}
 .h0 .w{padding-bottom:40px}
 .h0 .sub,.h1 .sub,.h2 .sub{margin:12px auto 18px}
 .h1 .sub,.h2 .sub{margin-left:0}
 .h0 .acts .o,.h1 .acts .o,.h2 .acts .o{display:none}
 .h0 .acts .btn,.h1 .acts .btn,.h2 .acts .btn{flex:1}
 .h0 .stage{grid-template-columns:1fr;margin-top:26px;gap:0}
 .h0 .l{display:none}
 .h0 .main{height:190px;width:70%%;margin:0 auto}
 .h0 .note{margin-top:12px}
 .h0 .r{justify-self:stretch;width:auto;margin-top:-50px}
 .h0 .stage::before{display:none}
 .h1 .w{padding-top:14px;gap:22px;padding-bottom:40px}
 .h1 .pair{height:190px}
 .h1 h1,.h2 h1{font-size:2.3rem}
 .h1 .sub,.h2 .sub{display:none}
 .h1 .acts,.h2 .acts{margin-top:18px}
 .h1 .note,.h2 .note{margin-top:12px}
 .h1 .pair .sun{width:88px;height:88px;font-size:.78rem}
 .h1 .ardoise{margin-top:24px}
 .h2 .w{padding-top:0;gap:14px;padding-bottom:40px}
 .h2 .loaf{width:300px;margin:-60px 0 0 -70px}
 .hang{margin-top:30px}
 .hang::before,.hang::after{top:-30px;height:30px}
 .ardoise{padding:16px 18px}
 .trio{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:16px;margin:36px calc(-1 * var(--pad)) 0;padding:0 var(--pad) 8px;scrollbar-width:none}
 .trio article{flex:0 0 72%%;scroll-snap-align:center}
 .trio article:nth-child(2),.trio article.rv.in:nth-child(2){transform:none}
 .trio .arch{height:280px}
 .trio h3{font-size:1.6rem}
 .trio-note{margin-top:40px}
 .form{border-radius:200px 200px 16px 16px}
 .form .two{grid-template-columns:1fr}
 .hor .ardoise{padding:22px 22px;border-width:10px}
 .mbar{display:grid;grid-template-columns:1.5fr 1fr;position:fixed;left:0;right:0;bottom:0;z-index:50;background:#faf6ee;
  border-top:1px solid rgba(45,29,18,.2);padding:9px 10px calc(9px + env(safe-area-inset-bottom));gap:8px}
 .mbar a{display:flex;align-items:center;justify-content:center;gap:8px;min-height:52px;border-radius:999px;text-decoration:none;font:700 1rem/1 var(--sans)}
 .mbar .c{background:#6b3f1d;color:#faf6ee}
 .mbar .h{border:1.5px solid #2d1d12;color:#2d1d12}
 .mbar svg{width:19px;height:19px}
}
@media (prefers-reduced-motion:reduce){
 *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
 .rv{opacity:1;transform:none}
}
"""

TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'
CLK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
EPI = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'
       '<path d="M12 22V6"/><path d="M12 9c-2.5 0-4-1.5-4-4 2.5 0 4 1.5 4 4zm0 0c2.5 0 4-1.5 4-4-2.5 0-4 1.5-4 4z"/>'
       '<path d="M12 14c-2.5 0-4-1.5-4-4 2.5 0 4 1.5 4 4zm0 0c2.5 0 4-1.5 4-4-2.5 0-4 1.5-4 4z"/>'
       '<path d="M12 19c-2.5 0-4-1.5-4-4 2.5 0 4 1.5 4 4zm0 0c2.5 0 4-1.5 4-4-2.5 0-4 1.5-4 4z"/><path d="M12 6V2"/></svg>')
ORN = ('<svg class="orn" viewBox="0 0 120 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">'
       '<path d="M0 10h44M76 10h44"/><path d="M60 3c-4 0-7 3-7 7s3 7 7 7 7-3 7-7-3-7-7-7z"/><path d="M56 10h8"/></svg>')


def _horaires(d):
    h = d.get("horaires") or ""
    return [x.strip() for x in re.split(r"[;\n|]+", h) if x.strip()] if h else None


def page(d):
    v = d.get("v", 0) % 3
    nom, ville, cp = d["nom"], d["ville"], d.get("cp", "")
    N, V = e(nom), e(ville)
    tel, ta, maps = e(d["tel"]), e(d["tel_aff"]), e(d["maps"])
    ph = d.get("photos") or [["", "Pains"]]
    ph = (ph * 6)[:max(6, len(ph))]
    img = lambda i, w, eager=False: (f'<img src="{photo(ph[i][0], w)}" alt="{e(ph[i][1])}" '
                                     + ('fetchpriority="high"' if eager else 'loading="lazy"') + ' decoding="async">')
    hor = _horaires(d)
    hor_li = "".join(f"<li>{e(x)}</li>" for x in hor) if hor else "<li>Horaires à confirmer</li><li>Appelez-nous</li>"
    lieu = (e(d["adresse"]) + ", " if d.get("adresse") else "") + V + (" " + e(cp) if cp else "")
    note, avis = d.get("note"), d.get("avis") or 0
    a, b = (x.replace("{ville}", ville) for x in H1[v])
    note_html = f'<p class="note"><b>★ {e(note)}</b>/5 · {avis} avis</p>' if note else ""

    ardoise = (f'<div class="ardoise"><p class="t">Horaires <small>{V}</small></p><ul>{hor_li}</ul>'
               f'<p class="ad">{lieu} · <a href="{maps}" target="_blank" rel="noopener">Itinéraire</a></p></div>')
    h1 = f'<h1>{e(a)} <span>{e(b)}</span><span class="sr"> — {N}, boulangerie à {V}</span></h1>'
    sub = f'<p class="sub">{N}, boulangerie à {V}. Un gâteau, une grosse quantité de pain, un plateau ? Commandez à l’avance par téléphone.</p>'
    acts = (f'<div class="acts"><a class="btn" href="tel:{tel}">{TEL}Commander · {ta}</a>'
            f'<a class="btn o" href="#horaires">{CLK}Horaires</a></div>')
    eyb = f'<span class="eyb">{EPI}Boulangerie · {V}</span>'

    if v == 0:
        hero = f'''<section class="hero h0" id="top"><div class="w">{eyb}{h1}{sub}{acts}{note_html}
<div class="stage"><div class="round l">{img(1, 600)}</div><div class="arch main">{img(0, 1000, True)}</div><div class="r">{ardoise}</div></div></div></section>'''
    elif v == 1:
        hero = f'''<section class="hero h1" id="top"><div class="w"><div>{eyb}{h1}{sub}{acts}{note_html}{ardoise}</div>
<div class="pair"><div class="arch a">{img(0, 900, True)}</div><div class="arch b">{img(1, 700)}</div><span class="sun" aria-hidden="true">Commandez la veille</span></div></div></section>'''
    else:
        hero = f'''<section class="hero h2" id="top"><div class="w"><div class="loaf">{img(0, 1400, True)}</div>
<div>{eyb}{h1}{sub}{acts}{note_html}<div class="hang">{ardoise}</div></div></div></section>'''

    top = (f'<header class="top"><div class="w"><nav aria-label="Sections"><a href="#comptoir">Le comptoir</a><a href="#commande">Commander</a><a href="#horaires">Horaires</a></nav>'
           f'<a class="logo" href="#top">{EPI}{N}</a><a class="tl" href="tel:{tel}">{TEL}<span>{ta}</span><span class="sr">Appeler</span></a></div></header>')

    arts = "".join(f'<article class="rv"><div class="arch">{img(2 + i, 700)}</div><span class="num">0{i + 1}</span><h3>{x}</h3><p>{y}</p></article>'
                   for i, (x, y) in enumerate(RUBRIQUES))
    comptoir = f'''<section class="sec cpt" id="comptoir"><div class="w"><div class="ttl rv"><span class="eyb">Au comptoir</span>
<h2>Du fournil <em>à votre table.</em></h2>{ORN}</div><div class="trio">{arts}</div>
<p class="trio-note rv">La liste des produits sera ajoutée avec les vôtres.</p></div></section>'''

    objets = "".join(f"<option>{x}</option>" for x in ["Gâteau", "Pain", "Viennoiseries", "Plateau", "Autre"])
    quand = "".join(f"<option>{x}</option>" for x in ["Demain", "Cette semaine", "Plus tard"])
    cmd = f'''<section class="sec cmd" id="commande"><div class="w grid">
<div class="rv"><span class="eyb">Commander à l’avance</span><h2 style="font-size:clamp(2.2rem,4.4vw,3.6rem);margin-top:14px">Un gâteau, du pain pour vingt ? <span style="color:var(--gold)">Prévenez-nous.</span></h2>
<ol class="steps"><li><div><b>Vous appelez</b><span>Ou envoyez votre commande par SMS avec le formulaire.</span></div></li>
<li><div><b>On note</b><span>Le produit, la quantité, le jour et l’heure.</span></div></li>
<li><div><b>Vous passez la chercher</b><span>Au comptoir, à l’heure convenue.</span></div></li></ol>
<a class="tel" href="tel:{tel}">{ta}</a></div>
<form id="demande" class="form rv" novalidate><span class="eyb">{EPI}Bon de commande</span><h3>Passer commande</h3>
<div class="fg"><div class="two"><div><label for="f-nom">Nom</label><input id="f-nom" name="nom" autocomplete="name" required></div>
<div><label for="f-tel">Téléphone</label><input id="f-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required></div></div>
<div class="two"><div><label for="f-obj">Quoi ?</label><select id="f-obj" name="objet">{objets}</select></div>
<div><label for="f-date">Pour quand ?</label><select id="f-date" name="date">{quand}</select></div></div>
<div><label for="f-msg">Votre commande</label><textarea id="f-msg" name="msg" placeholder="Ex. : un gâteau pour 8 personnes, samedi 11 h…"></textarea></div>
<p class="err" data-err role="alert"></p><button class="btn" type="submit">{TEL}Envoyer par SMS</button>
<p class="hint">Votre application SMS s’ouvre avec la commande prête à envoyer.</p></div></form>
</div></section>'''

    villes = " · ".join(e(x) for x in (d.get("villes") or [ville])[:12])
    hor_sec = f'''<section class="sec hor" id="horaires"><div class="w"><div class="ttl rv"><span class="eyb">Horaires &amp; accès</span>
<h2>On vous attend au comptoir.</h2></div><div class="grid">
<div class="ardoise rv"><p class="t">Horaires <small>{V}</small></p><ul>{hor_li}</ul></div>
<div class="lieu rv"><h3>{N}</h3><p>{lieu}</p><p><a class="lk" href="{maps}" target="_blank" rel="noopener">Ouvrir l’itinéraire →</a></p>
<p><a class="lk" href="tel:{tel}">{ta}</a></p>{note_html}<p class="villes">Pas loin de : {villes}</p></div></div></div></section>'''

    foot = f'''<footer><div class="w">{EPI}<p class="nm">{N}</p><p style="margin-top:8px">Boulangerie à {V} · <a href="tel:{tel}">{ta}</a></p>
<p class="m">{e(MENTION)} © <span id="yr"></span></p></div></footer>'''
    mbar = (f'<nav class="mbar" aria-label="Actions rapides"><a class="c" href="tel:{tel}">{TEL}Commander</a>'
            f'<a class="h" href="#horaires">{CLK}Horaires</a></nav>')

    css = CSS % PAL[v]
    polices = "family=Young+Serif&family=Karla:wght@400;600;700"
    titre = f"{nom} — Boulangerie à {ville}"
    desc = f"{nom}, boulangerie à {ville} : pains, viennoiseries, pâtisseries. Commandez au {d['tel_aff']}."
    return (tete(titre, desc, polices, css)
            + f'\n<body class="v{v}"><a class="skip" href="#commande">Aller à la commande</a>\n{top}\n<main>{hero}{comptoir}{cmd}{hor_sec}</main>\n{foot}\n{mbar}'
            + script_sms(d["tel"], nom) + REVEAL_JS + "\n</body>\n</html>\n")
