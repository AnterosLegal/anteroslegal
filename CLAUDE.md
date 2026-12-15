# anteroslegal.cl

Sitio estático de Anteros Legal (Punta Arenas), publicado con GitHub Pages desde `main`.
Lo mantiene José Manuel Simons. Este archivo lo lee cualquier sesión de Claude que trabaje
en el repo: son reglas, no sugerencias.

## Reglas de contenido (no se negocian)

1. **José Manuel no es abogado en Chile.** En Chile se presenta como *fundador* y
   *consultor en materias migratorias*. «Abogado» solo con «en Venezuela» o «venezolano»
   (en inglés, *lawyer in Venezuela* / *Venezuelan lawyer*; lo mismo en pt, fr y ht).
   Nunca «abogado en Chile», «abogado migratorio», «abogado de extranjería» ni
   *immigration lawyer*. Esto también vale para textos alternativos, JSON-LD, títulos y
   descripciones. Las imágenes con texto («Abogado» escrito en la foto) no las detecta la
   revisión automática: revísalas a ojo.
2. **Nada que identifique a un cliente.** Sin nombres de clientes, RUT, pasaportes,
   folios del Portal de Transparencia, roles de causas (recursos de protección o amparo)
   ni datos bancarios. Los testimonios del sitio son reales y van como están.
3. **Expediente Migratorio:** en la web solo se nombra el organismo, nunca el código de la
   solicitud. Los hechos de cada oficio sí; el análisis jurídico, las oportunidades y los
   próximos pasos se quedan en el registro interno. No se publica análisis que puedan
   aprovechar colegas o la competencia.
4. **No publicar la dirección de Santiago.**
5. **Español de Chile con tuteo, nunca voseo** («tienes», «puedes», «escríbenos»;
   nunca «tenés», «podés», «escribinos»).
6. Sitio simple y profesional, con poco texto. Cinco idiomas: es, en, pt, fr y ht
   (criollo haitiano). Algunas páginas solo existen en es y en.

## Antes de abrir un PR

```bash
python3 tools/check_site.py
```

Debe terminar con `0 errores`. Revisa reglas 1, 2 y 5, enlaces e imágenes rotas,
canonical https, sitemap y traducciones pendientes. La misma revisión corre en GitHub en
cada PR (`.github/workflows/revision-sitio.yml`) y bloquea si falla. Una excepción
justificada va en `tools/check_allow.txt`, con un comentario que la explique.

Cada lunes, `https-en-vivo.yml` comprueba que http redirija a https en el sitio publicado.
Si falla, falta activar «Enforce HTTPS» en Settings › Pages.

## Cómo se hacen las cosas

- **Traducciones.** Las páginas en español son la fuente. `python3 tools/i18n_pages.py extract`
  lista lo pendiente; las traducciones viven en `tools/i18n/<página>.<idioma>.json`
  (`{"texto en español": "traducción"}`); `python3 tools/i18n_pages.py build` genera
  `/<idioma>/...`. No edites a mano las páginas generadas en `/en/`, `/pt/`, `/fr/` y `/ht/`:
  se sobrescriben.
- **Servicios en la portada.** El bloque de pestañas de la portada es copia de `servicios/index.html`
  (entre `<!-- TABS -->` y `<!-- PROCESO -->`). Se edita solo en servicios/; después:
  `python3 tools/i18n_pages.py build`, `python3 tools/servicios_portada.py` y `python3 tools/build_i18n.py`.
- **Columnas nuevas.** Escríbelas en Markdown con la cabecera que explica
  `tools/nueva_columna.py` y corre `python3 tools/nueva_columna.py archivo.md`. El script
  agrega la columna a `columnas.html`, genera su página propia en es y en, y actualiza el
  sitemap. Para corregir una columna existente, edita su objeto en `columnas.html` y corre
  `i18n_pages.py build` y `tools/columnas_static.py`.
- **Expediente: cifras vivas.** El registro de solicitudes (con folios y análisis) vive
  fuera de este repo, en la carpeta interna del Expediente. Su comando `expediente.py publico`
  genera un `publico.json` sin folios; aquí, `python3 tools/expediente_sync.py publico.json`
  actualiza los totales de respuestas y organismos, los días de espera y sus traducciones al
  inglés. El relato (hallazgos, tablas, metodología) se edita a mano.
- **Canonical:** siempre `https://anteroslegal.cl/` más la ruta del archivo. Las páginas
  nuevas van al `sitemap.xml`.
- **PRs:** una rama por cambio, descripción breve en español. José Manuel revisa y hace el
  merge; no se hace push directo a `main`.
