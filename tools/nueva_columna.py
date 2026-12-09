# -*- coding: utf-8 -*-
"""Publica una columna escrita en Markdown.

  python3 tools/nueva_columna.py columna.md              # la agrega al sitio
  python3 tools/nueva_columna.py columna.md --borrador   # solo muestra el resultado

El archivo empieza con una cabecera y sigue con el cuerpo:

  ---
  slug: tramite-sermig-mas-de-seis-meses
  tag: Trámites & Plazos
  date: 2026-12-06
  title: Tu trámite en el SERMIG lleva más de seis meses: qué puedes hacer
  seoTitle: (opcional, hasta 60 caracteres)
  seoDesc: (opcional, hasta 160 caracteres)
  dek: Bajada de dos o tres líneas.
  lede: Primer párrafo destacado.
  fuentes: [Ley N° 19.880 (BCN)](https://www.bcn.cl/leychile/navegar?idNorma=210676) · [Otra](https://...)
  ---
  Cuerpo en Markdown: párrafos, ### subtítulos, listas con - o 1.,
  **negrita**, *cursiva*, [enlaces](https://...) y > citas.
  Para enlazar otra columna: [texto](#slug-de-la-columna).

Qué hace, en orden:
  1. Revisa la cabecera, que el slug no exista y las reglas de contenido
     (nada de «abogado en Chile», RUT, folios, roles, voseo).
  2. Agrega la columna al principio de columnas.html y su fecha a
     tools/columnas_static.py.
  3. Corre i18n_pages.py (extract y build) y columnas_static.py.
  4. Agrega la página al sitemap y actualiza la fecha de columnas.html.
La versión en inglés queda en español hasta que se traduzca en
tools/i18n/columnas.en.json; el script dice cuántos textos faltan.
"""
import datetime, html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import check_site  # noqa: E402

REQUIRED = ['slug', 'tag', 'title', 'dek', 'lede']
OPTIONAL = ['date', 'seoTitle', 'seoDesc', 'fuentes']


def parse(path):
    raw = open(path, encoding='utf-8').read().lstrip('﻿')
    m = re.match(r'---\s*\n(.*?)\n---\s*\n(.*)$', raw, re.S)
    if not m:
        sys.exit('El archivo debe empezar con una cabecera entre líneas ---')
    meta = {}
    for line in m.group(1).splitlines():
        if line.strip() and ':' in line:
            k, v = line.split(':', 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2).strip()


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: link(m.group(1), m.group(2)), t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    return t


def link(text, url):
    url = html.unescape(url)
    if url.startswith('http'):
        return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{text}</a>'
    return f'<a href="{html.escape(url)}">{text}</a>'


def md_to_html(md):
    out, para, lst = [], [], None

    def flush_p():
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>')
            para.clear()

    def flush_l():
        nonlocal lst
        if lst:
            tag, items = lst
            out.append(f'<{tag}>\n' + '\n'.join(f'<li>{inline(i)}</li>' for i in items) + f'\n</{tag}>')
            lst = None

    for line in md.splitlines():
        s = line.strip()
        if not s:
            flush_p(); flush_l(); continue
        h = re.match(r'(#{2,4})\s+(.*)', s)
        ul = re.match(r'[-*]\s+(.*)', s)
        ol = re.match(r'\d+[.)]\s+(.*)', s)
        q = re.match(r'>\s?(.*)', s)
        if h:
            flush_p(); flush_l(); out.append(f'<h3>{inline(h.group(2))}</h3>')
        elif ul or ol:
            flush_p()
            tag = 'ul' if ul else 'ol'
            if not lst or lst[0] != tag:
                flush_l(); lst = (tag, [])
            lst[1].append((ul or ol).group(1))
        elif q:
            flush_p(); flush_l(); out.append(f'<blockquote><p>{inline(q.group(1))}</p></blockquote>')
        else:
            flush_l(); para.append(s)
    flush_p(); flush_l()
    return '\n'.join(out)


def js_str(s):
    return json.dumps(s, ensure_ascii=False)


def js_tpl(s):
    return '`' + s.replace('\\', '\\\\').replace('`', '\\`').replace('${', '\\${') + '`'


def run(*args):
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'Falló {" ".join(args)}:\n{r.stderr}')
    return r.stdout


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    borrador = '--borrador' in sys.argv
    meta, body_md = parse(sys.argv[1])

    faltan = [k for k in REQUIRED if not meta.get(k)]
    if faltan:
        sys.exit('Faltan en la cabecera: ' + ', '.join(faltan))
    raros = [k for k in meta if k not in REQUIRED + OPTIONAL]
    if raros:
        sys.exit('Campos que no reconozco: ' + ', '.join(raros))
    slug = meta['slug']
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug):
        sys.exit('El slug va en minúsculas, sin tildes, con guiones: ' + slug)
    date = meta.get('date') or datetime.date.today().isoformat()
    datetime.date.fromisoformat(date)
    if len(meta.get('seoTitle', meta['title'])) > 70:
        print('Aviso: el título SEO pasa de 70 caracteres; Google lo cortará. Usa seoTitle.')
    if meta.get('seoDesc') and len(meta['seoDesc']) > 165:
        print('Aviso: seoDesc pasa de 165 caracteres.')

    page = open(os.path.join(ROOT, 'columnas.html'), encoding='utf-8').read()
    if re.search(r'slug:\s*"' + re.escape(slug) + '"', page):
        sys.exit(f'Ya existe una columna con el slug {slug}')

    body = md_to_html(body_md)
    fields = [('slug', js_str(slug)), ('tag', js_str(meta['tag'])), ('date', js_str(date)),
              ('title', js_str(meta['title']))]
    for k in ('seoTitle', 'seoDesc'):
        if meta.get(k):
            fields.append((k, js_str(meta[k])))
    fields += [('dek', js_str(meta['dek'])), ('lede', js_str(meta['lede'])), ('body', js_tpl(body))]
    if meta.get('fuentes'):
        fields.append(('sourceNote', js_tpl('<strong>Fuentes.</strong> ' + inline(meta['fuentes']))))
    obj = '  {\n' + ',\n'.join(f'    {k}: {v}' for k, v in fields) + '\n  },\n'

    # reglas de contenido sobre lo que se va a publicar
    err, warn = [], []
    preview = f'<h1>{html.escape(meta["title"])}</h1><p>{html.escape(meta["dek"])}</p>' \
              f'<p>{html.escape(meta["lede"])}</p>{body}'
    check_site.check_text('columna nueva', preview, check_site.load_allow(), err, warn)
    for _, what, sn in err + warn:
        print(f'{what}: {sn}')
    if err:
        sys.exit('Corrige el texto antes de publicar.')
    for m in re.finditer(r'href="#([a-z0-9-]+)"', body):
        if not re.search(r'slug:\s*"' + m.group(1) + '"', page):
            sys.exit(f'El enlace #{m.group(1)} no corresponde a ninguna columna.')

    if borrador:
        print(obj)
        return

    page = page.replace('const columns = [\n', 'const columns = [\n' + obj, 1)
    open(os.path.join(ROOT, 'columnas.html'), 'w', encoding='utf-8').write(page)

    cs = os.path.join(ROOT, 'tools', 'columnas_static.py')
    s = open(cs, encoding='utf-8').read()
    s = s.replace('DATES = {\n', f"DATES = {{\n    '{slug}': '{date}',\n", 1)
    open(cs, 'w', encoding='utf-8').write(s)

    out = run('tools/i18n_pages.py', 'extract')
    run('tools/i18n_pages.py', 'build')
    run('tools/columnas_static.py')

    sm_path = os.path.join(ROOT, 'sitemap.xml')
    sm = open(sm_path, encoding='utf-8').read()
    today = datetime.date.today().isoformat()
    for loc in (f'https://anteroslegal.cl/columnas/{slug}/', f'https://anteroslegal.cl/en/columnas/{slug}/'):
        if loc not in sm:
            sm = sm.replace('</urlset>', f'  <url><loc>{loc}</loc><lastmod>{date}</lastmod></url>\n</urlset>')
    for loc in ('https://anteroslegal.cl/columnas.html', 'https://anteroslegal.cl/en/columnas.html'):
        sm = re.sub(r'(<loc>' + re.escape(loc) + r'</loc><lastmod>)[^<]+', r'\g<1>' + today, sm)
    open(sm_path, 'w', encoding='utf-8').write(sm)

    pend = re.search(r'^columnas: .*$', out, re.M)
    print(f'Columna agregada: columnas/{slug}/')
    if pend:
        print('Traducciones ·', pend.group(0))
        print('Lo pendiente queda en español en /en/ hasta completar tools/i18n/columnas.en.json '
              'y volver a correr i18n_pages.py build y columnas_static.py.')
    print('Antes del PR: python3 tools/check_site.py')


if __name__ == '__main__':
    main()
