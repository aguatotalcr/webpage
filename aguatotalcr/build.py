#!/usr/bin/env python3
"""Generador del sitio estático. Uso: python build.py  (lee site.json, escribe en ./docs)"""
import json, html, shutil, datetime
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs"          # GitHub Pages puede publicar la carpeta /docs
S = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
E = html.escape
import sys
URL = "" if "--local" in sys.argv else S["url"].rstrip("/")
WA = f"https://wa.me/{S['whatsapp']}"
def wa(msg):
    from urllib.parse import quote
    return f"{WA}?text={quote(msg)}"

CSS = """
:root{--azul:#0b5ea8;--azul2:#0a3d73;--agua:#14b8c4;--claro:#eef7fc;--txt:#12263a;--gris:#5b6b7b;--wa:#1faa59;--r:16px}
*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth}
body{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--txt);line-height:1.6;background:#fff}
a{color:var(--azul)}img{max-width:100%}
.wrap{max-width:1100px;margin:auto;padding:0 20px}
header{position:sticky;top:0;z-index:20;background:#fff;box-shadow:0 1px 8px #0001}
.nav{display:flex;align-items:center;justify-content:space-between;height:64px}
.logo{font-weight:800;font-size:1.2rem;color:var(--azul2);text-decoration:none}.logo span{color:var(--agua)}
nav a{margin-left:18px;text-decoration:none;color:var(--txt);font-weight:500}
.btn{display:inline-flex;align-items:center;gap:8px;padding:13px 22px;border-radius:999px;font-weight:700;text-decoration:none;border:0;cursor:pointer;font-size:1rem}
.btn-wa{background:var(--wa);color:#fff}.btn-call{background:#fff;color:var(--azul2)}
.btn-mail{background:transparent;color:#fff;border:2px solid #fff8}.btn-azul{background:var(--azul);color:#fff}
.hero{background:linear-gradient(135deg,var(--azul2),var(--azul) 55%,var(--agua));color:#fff;padding:72px 0 64px}
.hero h1{font-size:clamp(1.9rem,5vw,3.1rem);line-height:1.15;max-width:760px}
.hero p{margin:18px 0 28px;font-size:1.15rem;max-width:620px;opacity:.95}
.cta{display:flex;gap:12px;flex-wrap:wrap}
.badges{display:flex;gap:22px;flex-wrap:wrap;margin-top:34px;font-size:.95rem;opacity:.95}
section{padding:64px 0}section.alt{background:var(--claro)}
h2{font-size:clamp(1.5rem,3.5vw,2.1rem);color:var(--azul2);margin-bottom:10px}
.sub{color:var(--gris);margin-bottom:34px;max-width:680px}
.grid{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.card{background:#fff;border-radius:var(--r);padding:26px;box-shadow:0 2px 14px #0b3d731a;text-decoration:none;color:inherit;display:block;transition:.2s}
a.card:hover{transform:translateY(-4px);box-shadow:0 8px 22px #0b3d7326}
.card .ic{font-size:2rem}.card h3{margin:10px 0 6px;color:var(--azul2);font-size:1.15rem}.card p{color:var(--gris);font-size:.96rem}
.more{display:inline-block;margin-top:10px;font-weight:700;color:var(--azul)}
.steps{counter-reset:s}.step{position:relative;padding-left:56px}
.step:before{counter-increment:s;content:counter(s);position:absolute;left:0;top:0;width:40px;height:40px;border-radius:50%;background:var(--azul);color:#fff;display:grid;place-items:center;font-weight:800}
.chips{display:flex;flex-wrap:wrap;gap:10px}.chip{background:#fff;border:1px solid #cfe3f1;padding:8px 16px;border-radius:999px}
details{background:#fff;border-radius:12px;padding:16px 20px;margin-bottom:12px;box-shadow:0 1px 8px #0b3d7314}
summary{cursor:pointer;font-weight:700;color:var(--azul2)}details p{margin-top:10px;color:var(--gris)}
.two{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));align-items:start}
form{display:grid;gap:12px}
input,textarea,select{width:100%;padding:13px 14px;border:1px solid #bcd3e4;border-radius:10px;font:inherit}
textarea{min-height:110px}label{font-weight:600;font-size:.92rem}
.ok{background:#e3f7ea;border-radius:10px;padding:12px;display:none;font-weight:600}
ul.check{list-style:none;padding:0}ul.check li{padding:6px 0 6px 30px;position:relative}
ul.check li:before{content:"✓";position:absolute;left:0;color:var(--wa);font-weight:800}
footer{background:var(--azul2);color:#cfe0f0;padding:40px 0 90px;font-size:.95rem}
footer a{color:#fff}footer .cols{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.crumbs{font-size:.9rem;margin-bottom:12px}.crumbs a{color:#dff}
.fab{position:fixed;right:18px;bottom:18px;z-index:30;display:flex;flex-direction:column;gap:10px}
.fab a{width:58px;height:58px;border-radius:50%;display:grid;place-items:center;font-size:1.7rem;text-decoration:none;box-shadow:0 4px 16px #0004}
.fab .w{background:var(--wa)}.fab .c{background:var(--azul)}
@media(max-width:700px){nav{display:none}.hero{padding:48px 0}}
"""

JS = """
const f=document.getElementById('cform');
if(f){f.addEventListener('submit',async e=>{
 const key=f.dataset.key, ok=document.getElementById('ok');
 const d=Object.fromEntries(new FormData(f));
 const msg=`Hola, soy ${d.nombre}. Servicio: ${d.servicio}. Zona: ${d.zona}. ${d.mensaje} (Tel: ${d.telefono})`;
 if(!key){e.preventDefault();
   location.href='https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(msg);return;}
 e.preventDefault();
 try{const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify({access_key:key,subject:'Nueva solicitud web: '+d.servicio,...d})});
  if((await r.json()).success){f.reset();ok.style.display='block';ok.textContent='¡Gracias! Le contactaremos muy pronto.';}
  else throw 0;}catch(_){location.href='https://wa.me/'+f.dataset.wa+'?text='+encodeURIComponent(msg);}
});}
"""

def head(title, desc, path, extra_ld=""):
    canon = f"{URL}{path}"
    gv = f'<meta name="google-site-verification" content="{E(S["google_verificacion"])}">' if S["google_verificacion"] else ""
    return f"""<!DOCTYPE html>
<html lang="es-CR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:locale" content="es_CR">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{URL}/img/og.svg"><meta property="og:site_name" content="{E(S['marca'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b5ea8">{gv}
<link rel="icon" href="{URL}/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{URL}/style.css">
<script type="application/ld+json">{json.dumps(business_ld(), ensure_ascii=False)}</script>
{extra_ld}
</head><body>"""

def business_ld():
    same = [S[k] for k in ("facebook", "instagram", "tiktok") if S[k]]
    return {
        "@context": "https://schema.org", "@type": ["Plumber", "HomeAndConstructionBusiness"],
        "@id": f"{URL}/#negocio", "name": S["marca"], "description": S["eslogan"],
        "url": URL + "/", "telephone": S["telefono"], "email": S["correo"],
        "image": f"{URL}/img/og.svg", "priceRange": "$$",
        "address": {"@type": "PostalAddress", "addressLocality": S["provincia"], "addressCountry": S["pais"]},
        "areaServed": [{"@type": "City", "name": z} for z in S["zonas"]],
        "openingHours": "Mo-Sa 07:00-18:00", "sameAs": same,
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servicios", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["nombre"], "url": f"{URL}/servicios/{s['slug']}/"}}
            for s in S["servicios"]]}}

def faq_ld(pairs):
    return '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]},
        ensure_ascii=False) + "</script>"

def header(prefix=URL):
    return f"""<header><div class="wrap nav"><a class="logo" href="{URL}/">💧 {E(S['marca'])}</a>
<nav><a href="{URL}/#servicios">Servicios</a><a href="{URL}/#proceso">Cómo trabajamos</a><a href="{URL}/#faq">Preguntas</a><a href="{URL}/#contacto">Contacto</a></nav>
<a class="btn btn-wa" href="{wa('Hola, quisiera cotizar un servicio.')}" rel="noopener">WhatsApp</a></div></header>"""

def footer():
    redes = " · ".join(f'<a href="{S[k]}" rel="noopener me">{n}</a>' for k, n in (("facebook", "Facebook"), ("instagram", "Instagram"), ("tiktok", "TikTok")) if S[k])
    srv = "".join(f'<a href="{URL}/servicios/{s["slug"]}/">{E(s["nombre"])}</a><br>' for s in S["servicios"])
    return f"""<footer><div class="wrap cols">
<div><strong style="color:#fff">{E(S['marca'])}</strong><br>{E(S['eslogan'])}<br>{E(S['direccion_zona'])}<br>{E(S['horario'])}</div>
<div><strong style="color:#fff">Contacto</strong><br>📞 <a href="tel:{S['telefono']}">{E(S['telefono_visible'])}</a><br>💬 <a href="{WA}">WhatsApp</a><br>✉️ <a href="mailto:{E(S['correo'])}">{E(S['correo'])}</a><br>{redes}</div>
<div><strong style="color:#fff">Servicios</strong><br>{srv}</div>
</div><div class="wrap" style="margin-top:24px;opacity:.7">© {datetime.date.today().year} {E(S['marca'])}. Todos los derechos reservados.</div></footer>
<div class="fab"><a class="w" href="{wa('Hola, quisiera cotizar un servicio.')}" aria-label="WhatsApp" rel="noopener">💬</a><a class="c" href="tel:{S['telefono']}" aria-label="Llamar">📞</a></div>
<script src="{URL}/main.js" defer></script></body></html>"""

def ctas(msg="Hola, quisiera cotizar un servicio."):
    return f"""<div class="cta"><a class="btn btn-wa" href="{wa(msg)}" rel="noopener">💬 Escribir por WhatsApp</a>
<a class="btn btn-call" href="tel:{S['telefono']}">📞 Llamar {E(S['telefono_visible'])}</a>
<a class="btn btn-mail" href="mailto:{E(S['correo'])}?subject=Solicitud%20de%20cotizaci%C3%B3n">✉️ Correo</a></div>"""

def form(default=""):
    opts = "".join(f'<option{" selected" if s["nombre"]==default else ""}>{E(s["nombre"])}</option>' for s in S["servicios"])
    return f"""<form id="cform" data-key="{E(S['formulario_web3forms_key'])}" data-wa="{S['whatsapp']}">
<label>Nombre<input name="nombre" required autocomplete="name"></label>
<label>Teléfono / WhatsApp<input name="telefono" type="tel" required autocomplete="tel"></label>
<label>Servicio<select name="servicio">{opts}</select></label>
<label>Zona o cantón<input name="zona" required placeholder="Ej: Escazú"></label>
<label>Cuéntenos qué necesita<textarea name="mensaje"></textarea></label>
<button class="btn btn-azul" type="submit">Solicitar cotización gratis</button>
<div class="ok" id="ok"></div></form>"""

def home():
    cards = "".join(f'<a class="card" href="{URL}/servicios/{s["slug"]}/"><div class="ic">{s["icono"]}</div><h3>{E(s["nombre"])}</h3><p>{E(s["resumen"])}</p><span class="more">Ver más →</span></a>' for s in S["servicios"])
    faqs = [tuple(q) for s in S["servicios"] for q in s["faq"][:1]] + [
        ("¿En qué zonas trabajan?", "Atendemos " + ", ".join(S["zonas"]) + " y alrededores. Escríbanos para confirmar su zona."),
        ("¿La cotización tiene costo?", "No. Puede solicitar su cotización sin compromiso por WhatsApp, teléfono, correo o el formulario.")]
    fq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faqs)
    zonas = "".join(f'<span class="chip">📍 {E(z)}</span>' for z in S["zonas"])
    title = f"{S['marca']} | Detección de fugas de agua y fontanería en {S['provincia']}"
    desc = f"Detección de fugas de agua, fontanería, destaqueos, tanques de agua potable y caliente, mantenimiento de aceras y limpieza de hongos en {', '.join(S['zonas'][:4])} y más. Cotice por WhatsApp."
    return head(title, desc, "/", faq_ld(faqs)) + header() + f"""
<main><div class="hero"><div class="wrap"><h1>Detección de fugas de agua y fontanería en {E(S['provincia'])}</h1>
<p>Encontramos la fuga sin romper de más y resolvemos fontanería, tanques de agua, destaqueos, aceras y limpieza de hongos. Cotización gratis.</p>
{ctas()}
<div class="badges"><span>✔ +{S['anios_experiencia']} años de experiencia</span><span>✔ Trabajo garantizado</span><span>✔ Atención de emergencias</span><span>✔ Respuesta rápida por WhatsApp</span></div></div></div>
<section id="servicios"><div class="wrap"><h2>Nuestros servicios</h2><p class="sub">Todo lo que su casa, condominio o negocio necesita para el agua, en un solo lugar.</p><div class="grid">{cards}</div></div></section>
<section class="alt" id="proceso"><div class="wrap"><h2>Cómo trabajamos</h2><p class="sub">Un proceso simple y transparente.</p>
<div class="grid steps"><div class="step"><h3>Nos contacta</h3><p>Por WhatsApp, llamada, correo o formulario.</p></div>
<div class="step"><h3>Visita y diagnóstico</h3><p>Evaluamos y le damos una cotización clara.</p></div>
<div class="step"><h3>Ejecutamos</h3><p>Trabajo limpio, ordenado y con materiales de calidad.</p></div>
<div class="step"><h3>Garantía</h3><p>Probamos todo y le damos respaldo por escrito.</p></div></div></div></section>
<section><div class="wrap"><h2>Zonas de cobertura</h2><p class="sub">{E(S['direccion_zona'])} y alrededores.</p><div class="chips">{zonas}</div></div></section>
<section class="alt" id="faq"><div class="wrap"><h2>Preguntas frecuentes</h2><p class="sub">&nbsp;</p>{fq}</div></section>
<section id="contacto"><div class="wrap two"><div><h2>Solicite su cotización</h2><p class="sub">Respondemos el mismo día.</p>
<ul class="check"><li>📞 <a href="tel:{S['telefono']}">{E(S['telefono_visible'])}</a></li><li>💬 <a href="{WA}">WhatsApp</a></li><li>✉️ <a href="mailto:{E(S['correo'])}">{E(S['correo'])}</a></li><li>🕒 {E(S['horario'])}</li></ul></div>
<div>{form()}</div></div></section></main>""" + footer()

def service_page(s):
    path = f"/servicios/{s['slug']}/"
    zonas = ", ".join(S["zonas"][:5])
    title = f"{s['nombre']} en {S['provincia']} | {S['marca']}"
    desc = f"{s['resumen']} Servicio en {zonas} y alrededores. Cotice gratis por WhatsApp."
    ld = faq_ld([tuple(q) for q in s["faq"]]) + '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Service", "name": s["nombre"], "description": s["descripcion"],
        "provider": {"@id": f"{URL}/#negocio"}, "areaServed": [{"@type": "City", "name": z} for z in S["zonas"]],
        "url": URL + path}, ensure_ascii=False) + "</script>"
    pts = "".join(f"<li>{E(p)}</li>" for p in s["puntos"])
    fq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in s["faq"])
    otros = "".join(f'<a class="card" href="{URL}/servicios/{o["slug"]}/"><div class="ic">{o["icono"]}</div><h3>{E(o["nombre"])}</h3></a>' for o in S["servicios"] if o["slug"] != s["slug"])
    msg = f"Hola, necesito el servicio de {s['nombre']}."
    return head(title, desc, path, ld) + header() + f"""
<main><div class="hero"><div class="wrap"><div class="crumbs"><a href="{URL}/">Inicio</a> › Servicios › {E(s['nombre'])}</div>
<h1>{s['icono']} {E(s['nombre'])} en {E(S['provincia'])}</h1><p>{E(s['resumen'])}</p>{ctas(msg)}</div></div>
<section><div class="wrap two"><div><h2>¿Qué incluye?</h2><p style="margin:10px 0 18px">{E(s['descripcion'])}</p><ul class="check">{pts}</ul>
<p style="margin-top:18px"><strong>Cobertura:</strong> {E(', '.join(S['zonas']))}.</p></div><div><h2>Cotización gratis</h2><br>{form(s['nombre'])}</div></div></section>
<section class="alt"><div class="wrap"><h2>Preguntas frecuentes</h2><p class="sub">&nbsp;</p>{fq}</div></section>
<section><div class="wrap"><h2>Otros servicios</h2><p class="sub">&nbsp;</p><div class="grid">{otros}</div></div></section></main>""" + footer()

def write(p, t):
    p = OUT / p; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding="utf-8")

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    write("index.html", home())
    write("style.css", CSS); write("main.js", JS); write(".nojekyll", "")
    for s in S["servicios"]: write(f"servicios/{s['slug']}/index.html", service_page(s))
    write("img/favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b5ea8"/><path d="M32 10C24 22 18 30 18 38a14 14 0 0028 0c0-8-6-16-14-28z" fill="#14b8c4"/></svg>')
    write("img/og.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"><rect width="1200" height="630" fill="#0b5ea8"/><text x="60" y="290" font-size="74" font-family="Arial" font-weight="700" fill="#fff">{E(S["marca"])}</text><text x="60" y="370" font-size="38" font-family="Arial" fill="#bfe9ee">{E(S["eslogan"])}</text></svg>')
    d = datetime.date.today().isoformat()
    urls = [""] + [f"servicios/{s['slug']}/" for s in S["servicios"]]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
          "".join(f"<url><loc>{URL}/{u}</loc><lastmod>{d}</lastmod><priority>{'1.0' if not u else '0.8'}</priority></url>" for u in urls) + "</urlset>")
    write("robots.txt", f"User-agent: *\nAllow: /\n\n# Rastreadores de IA permitidos\nUser-agent: GPTBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")
    llms = f"# {S['marca']}\n\n> {S['eslogan']}. Zonas: {', '.join(S['zonas'])}.\n\nContacto: tel {S['telefono_visible']}, WhatsApp {WA}, correo {S['correo']}. Horario: {S['horario']}\n\n## Servicios\n" + \
        "".join(f"- [{s['nombre']}]({URL}/servicios/{s['slug']}/): {s['resumen']}\n" for s in S["servicios"])
    write("llms.txt", llms)
    write("404.html", head("Página no encontrada", "No encontrada", "/404.html") + header() + f'<main class="wrap" style="padding:80px 20px"><h1>Página no encontrada</h1><p><a href="{URL}/">Volver al inicio</a></p></main>' + footer())
    print(f"Listo: {len(urls)} páginas en {OUT}")

main()
