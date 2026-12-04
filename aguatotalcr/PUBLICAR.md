# Guía: publicar y posicionar el sitio (todo gratis)

## 0. Personalizar
1. Edite `site.json` (marca, teléfono, WhatsApp con código de país sin "+", correo, zonas, redes).
2. (Opcional) Formulario por correo: cree una cuenta gratis en https://web3forms.com, pegue la clave en `formulario_web3forms_key`. Sin clave, el formulario abre WhatsApp con el mensaje armado.
3. Ejecute `python build.py` (regenera la carpeta `docs/`).

## 1. Publicar en GitHub Pages (gratis)
1. Cree un repositorio público en GitHub (ej. `sitio-fugas-agua`).
2. Suba el proyecto: `git add . && git commit -m "sitio" && git branch -M main && git remote add origin <URL> && git push -u origin main`
3. Settings → Pages → Source: *Deploy from a branch* → `main` / carpeta `/docs`.
4. Su URL será `https://USUARIO.github.io/sitio-fugas-agua`. Póngala en `site.json` → `url`, ejecute `python build.py` y suba de nuevo.
Alternativas gratis: Cloudflare Pages o Netlify (carpeta de publicación: `docs`).
Dominio propio (opcional, ~US$12/año): apúntelo en Settings → Pages → Custom domain.

## 2. Aparecer en Google
1. **Google Business Profile** (lo más importante para servicios locales): https://business.google.com → categoría "Fontanero"; área de servicio = sus cantones; agregue teléfono, sitio web, horario, fotos de trabajos. Pida reseñas a cada cliente.
2. **Search Console**: https://search.google.com/search-console → agregue la URL → verifique (pegue el código en `google_verificacion` y reconstruya) → envíe `sitemap.xml`.
3. Bing Webmaster Tools (importa desde Search Console): alimenta a Copilot/ChatGPT search.

## 3. Redes sociales
- Facebook: cree página de negocio, botón "Enviar mensaje por WhatsApp", enlace al sitio. Publique antes/después de trabajos, 2–3 veces por semana.
- Instagram: cuenta de empresa, enlace en biografía, Reels cortos de detección de fugas.
- Grupos de Facebook de su cantón y Marketplace: ofrezca servicios (respete reglas de cada grupo).
- Agregue los enlaces a `site.json` (facebook/instagram/tiktok): quedan en el sitio y en los datos estructurados.

## 4. Inteligencia artificial (ChatGPT, Gemini, Perplexity, Claude)
El sitio ya incluye `robots.txt` (permite bots de IA), `llms.txt`, datos estructurados Schema.org y FAQ. Para reforzar: perfil de Google completo, reseñas, mismo nombre/teléfono en todas partes (NAP), y contenido con preguntas reales de clientes.

## 5. Mantenimiento
Cada mes: 1 foto/caso nuevo, pedir reseñas, revisar Search Console. Cada cambio: editar `site.json` → `python build.py` → `git push`.
