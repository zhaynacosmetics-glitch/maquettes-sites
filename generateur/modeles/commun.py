"""Outils partagés par les modèles de page sectoriels (modeles/<secteur>.py).

Chaque modèle expose  page(d: dict) -> str  qui renvoie la page HTML complète.
Voir modeles/CONTRAT.md pour le contenu de d.
"""
import html
import json

e = lambda t: html.escape(str(t), quote=True)


def photo(pid, w=1600, h=None):
    """URL Unsplash (licence libre, pas d'attribution obligatoire)."""
    u = f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=72"
    return u + (f"&h={h}" if h else "")


def tete(titre, description, polices_google, css):
    """<head> commun : noindex, viewport, polices Google, CSS inline.
    polices_google : la partie après css2? (ex. 'family=Fraunces:opsz,wght@9..144,400..800&family=Inter:wght@400..700')."""
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow,noarchive">
<meta name="referrer" content="no-referrer">
<title>{e(titre)}</title>
<meta name="description" content="{e(description)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{polices_google}&display=swap">
<style>{css}</style>
</head>'''


MENTION = "Aperçu privé préparé par Miloud Mazari, visible uniquement avec ce lien. Photos d'illustration."


def script_sms(tel_e164, nom, form_id="demande"):
    """JS : le formulaire #<form_id> ouvre un SMS prérempli vers le commerce.
    Champs attendus dans le formulaire : input[name=nom], input[name=tel], textarea[name=msg],
    facultatif : select/input[name=objet], input[name=date]. Un élément [data-err] reçoit les erreurs."""
    return f'''<script>
(()=>{{const f=document.getElementById({json.dumps(form_id)});if(!f)return;
f.addEventListener('submit',ev=>{{ev.preventDefault();const g=n=>(f.elements[n]&&f.elements[n].value||'').trim(),err=f.querySelector('[data-err]');if(err)err.textContent='';
const nom=g('nom'),tel=g('tel').replace(/[\\s.\\-]/g,'');
if(!nom){{if(err)err.textContent='Indiquez votre nom.';return}}
if(!/^(\\+33|0)\\d{{9}}$/.test(tel)){{if(err)err.textContent='Indiquez un numéro valide.';return}}
const l=[{json.dumps("Demande pour " + nom)},'Nom : '+nom,'Tél : '+tel];['objet','date','msg'].forEach(k=>{{const v=g(k);if(v)l.push(v)}});
const sep=/iPhone|iPad|iPod|Mac/.test(navigator.userAgent)?'&':'?';location.href='sms:{tel_e164}'+sep+'body='+encodeURIComponent(l.join('\\n'))}});}})();
</script>'''


REVEAL_JS = '''<script>
(()=>{if(matchMedia('(prefers-reduced-motion: reduce)').matches){document.querySelectorAll('.rv').forEach(x=>x.classList.add('in'));return}
const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(x=>io.observe(x));const y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear()})();
</script>'''
