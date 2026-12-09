# -*- coding: utf-8 -*-
"""Revisión del sitio antes de publicar.

  python3 tools/check_site.py            # todo; sale con error si hay fallas
  python3 tools/check_site.py --solo-texto   # solo reglas de contenido

Errores (bloquean el PR):
  · José Manuel presentado como abogado fuera de Venezuela, o «abogado en Chile».
  · RUT, folios del Portal de Transparencia o roles de causas en el texto.
  · Voseo en las páginas en español.
  · Enlaces internos o imágenes que no existen.
  · Canonical ausente, sin https o que no coincide con la ruta del archivo.
  · URLs del sitemap que no existen.

Avisos (no bloquean):
  · Páginas indexables que faltan en el sitemap.
  · Textos sin traducir (i18n_pages.py extract).
  · Enlaces http:// al propio sitio.
  · Roles del Consejo para la Transparencia (C1234-26).

Una excepción puntual se agrega en tools/check_allow.txt (una línea por
caso: «ruta | texto exacto que se permite»).
"""
import html, os, re, subprocess, sys
from urllib.parse import urlsplit, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://anteroslegal.cl'
LANG_DIRS = ('en', 'pt', 'fr', 'ht')
SKIP_DIRS = {'.git', 'tools', 'node_modules', '.github'}

# ── Reglas de contenido ────────────────────────────────────────────────
LAWYER = r'\b(abogad[oa]|lawyer|attorney|advogad[oa]|avocate?|avoka)\b'
# nombre o cargo de José Manuel inmediatamente antes o después de la palabra
JM_BEFORE = r'(jos[ée] manuel( simons)?( dom[ií]nguez)?|simons|fundador|founder|fondateur|fondatè)[^.;:]{0,25}$'
JM_AFTER = r'^[^.;:]{0,6}(jos[ée] manuel|simons)'
VENEZUELA = r'(v[eé]n[eé]z|caracas)'
# frases que nunca van, con o sin nombre cerca
NEVER = [
    r'abogad[oa]s? (en|de) chile', r'abogad[oa]s? chilen[oa]', r'abogad[oa]s? migratori[oa]',
    r'abogad[oa]s? (de|en) (extranjer[ií]a|inmigraci[oó]n|migraci[oó]n)',
    r'lawyers? in chile', r'chilean lawyers?', r'immigration (lawyer|attorney)s?',
    r'advogad[oa]s? no chile', r'avocats? au chili', r'avoka (nan|an) chili',
]
RUT = r'\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b|\b\d{7,8}-[\dkK]\b'
FOLIO = r'\b[A-Z]{2}\d{3}T\d{7}\b'
ROL = (r'\bRol\s*(N[°º]\s*)?\d{1,3}(\.\d{3})?-20\d{2}\b'
       r'|\b(Protecci[oó]n|Amparo|Reclamaci[oó]n)-\d+-20\d{2}\b'
       r'|\bIngreso Corte N[°º]\s*\d+')
CPLT = r'\bC\d{3,5}-2\d\b'
# formas voseantes: siempre llevan tilde en la última sílaba
VOSEO = (r'\b(tenés|podés|querés|sabés|hacés|venís|decís|sentís|pedís|escribís|necesitás|buscás|'
         r'estás vos|escribinos|contanos|consultanos|avisanos|mirá|andá|vení|decime|fijate|'
         r'vos (sabés|tenés|podés|querés|necesitás))\b')


def files():
    for d, ds, fs in os.walk(ROOT):
        ds[:] = [x for x in ds if x not in SKIP_DIRS]
        for f in fs:
            yield os.path.relpath(os.path.join(d, f), ROOT)


def html_files():
    return sorted(f for f in files() if f.endswith('.html'))


def lang_of(path):
    top = path.split(os.sep)[0]
    return top if top in LANG_DIRS else 'es'


def visible_text(raw):
    """Texto que ve la persona: sin etiquetas ni CSS; conserva JSON-LD y los
    textos de los scripts de datos (columnas, regiones), que también se leen."""
    t = re.sub(r'<style\b.*?</style>', ' ', raw, flags=re.S | re.I)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t))


def load_allow():
    p = os.path.join(ROOT, 'tools', 'check_allow.txt')
    out = []
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            line = line.strip()
            if line and not line.startswith('#') and '|' in line:
                a, b = line.split('|', 1)
                out.append((a.strip(), b.strip().lower()))
    return out


def allowed(allow, path, snippet):
    s = snippet.lower()
    return any((a == '*' or a == path) and b in s for a, b in allow)


def ctx(text, m, n=70):
    return text[max(0, m.start() - n):m.end() + n].strip()


def check_text(path, raw, allow, err, warn):
    text = visible_text(raw)
    low = text.lower()

    for m in re.finditer(LAWYER, low):
        before = low[max(0, m.start() - 60):m.start()]
        after = low[m.end():m.end() + 60]
        if not (re.search(JM_BEFORE, before) or re.search(JM_AFTER, after)):
            continue
        # «abogado venezolano», «Venezuelan lawyer», «abogado en Venezuela»
        if re.search(VENEZUELA, low[max(0, m.start() - 15):m.start()]) or re.search(VENEZUELA, after[:40]):
            continue
        if True:
            sn = ctx(text, m)
            if not allowed(allow, path, sn):
                err.append((path, 'José Manuel presentado como abogado sin «en Venezuela»', sn))
    for pat in NEVER:
        for m in re.finditer(pat, low):
            sn = ctx(text, m)
            if not allowed(allow, path, sn):
                err.append((path, 'Frase prohibida: abogado en/de Chile o similar', sn))

    for name, pat in (('RUT o número de identidad', RUT), ('Folio del Portal de Transparencia', FOLIO),
                      ('Rol de causa', ROL)):
        for m in re.finditer(pat, text):
            sn = ctx(text, m, 50)
            if not allowed(allow, path, sn):
                err.append((path, name, sn))
    for m in re.finditer(CPLT, text):
        sn = ctx(text, m, 50)
        if not allowed(allow, path, sn):
            warn.append((path, 'Rol del Consejo para la Transparencia (¿debe ir?)', sn))

    if lang_of(path) == 'es':
        for m in re.finditer(VOSEO, low):
            sn = ctx(text, m, 40)
            if not allowed(allow, path, sn):
                err.append((path, f'Posible voseo: «{m.group(0)}»', sn))


# ── Reglas de estructura ───────────────────────────────────────────────
def public_url(path):
    p = path.replace(os.sep, '/')
    if p.endswith('index.html'):
        return SITE + '/' + p[:-len('index.html')]
    return SITE + '/' + p


def is_noindex(raw):
    return re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', raw, re.I) is not None


def target_exists(path, url):
    u = urlsplit(url)
    if u.scheme in ('mailto', 'tel', 'javascript', 'data', 'whatsapp'):
        return True
    if u.scheme in ('http', 'https'):
        if u.netloc not in ('anteroslegal.cl', 'www.anteroslegal.cl'):
            return True
        rel = unquote(u.path).lstrip('/')
    else:
        if not u.path:
            return True
        base = os.path.dirname(path)
        rel = os.path.normpath(os.path.join(base, unquote(u.path))) if not u.path.startswith('/') \
            else unquote(u.path).lstrip('/')
    full = os.path.join(ROOT, rel)
    if rel in ('', '.') or os.path.isdir(full):
        return os.path.exists(os.path.join(full, 'index.html'))
    return os.path.exists(full)


def check_structure(path, raw, err, warn, canon_seen):
    # enlaces e imágenes (fuera de scripts: ahí hay plantillas con ${...})
    body = re.sub(r'<script\b.*?</script>', ' ', raw, flags=re.S | re.I)
    for m in re.finditer(r'\b(href|src)=["\']([^"\'#][^"\']*)["\']', body):
        url = html.unescape(m.group(2)).split('#')[0]
        if not url or '${' in url or '{{' in url:
            continue
        if url.startswith('http://anteroslegal.cl') or url.startswith('http://www.anteroslegal.cl'):
            warn.append((path, 'Enlace http:// al propio sitio', url))
        if not target_exists(path, url):
            err.append((path, f'{m.group(1)} apunta a algo que no existe', url))

    if is_noindex(raw) or path.endswith('404.html'):
        return
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', raw, re.I) or \
        re.search(r'<link[^>]+href=["\']([^"\']+)["\'][^>]+rel=["\']canonical', raw, re.I)
    if not m:
        err.append((path, 'Falta el canonical', ''))
        return
    c = m.group(1)
    if not c.startswith('https://anteroslegal.cl/'):
        err.append((path, 'Canonical sin https o con otro dominio', c))
    elif c != public_url(path):
        err.append((path, 'Canonical no coincide con la ruta del archivo', f'{c} ≠ {public_url(path)}'))
    canon_seen.add(c)


def check_sitemap(err, warn, canon_seen):
    sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    locs = re.findall(r'<loc>([^<]+)</loc>', sm)
    for loc in locs:
        rel = loc.replace(SITE + '/', '', 1)
        full = os.path.join(ROOT, rel)
        ok = os.path.exists(os.path.join(full, 'index.html')) if (rel == '' or rel.endswith('/')) else os.path.exists(full)
        if not ok:
            err.append(('sitemap.xml', 'URL del sitemap sin página', loc))
    for c in sorted(canon_seen - set(locs)):
        warn.append(('sitemap.xml', 'Página indexable que no está en el sitemap', c))
    dup = {l for l in locs if locs.count(l) > 1}
    for d in sorted(dup):
        err.append(('sitemap.xml', 'URL repetida en el sitemap', d))


def check_i18n(warn):
    # extract reescribe los .es.json: se guardan antes y se restauran después,
    # sin tocar nada más de tools/i18n (puede haber traducciones sin confirmar)
    i18n = os.path.join(ROOT, 'tools', 'i18n')
    guardados = {f: open(os.path.join(i18n, f), 'rb').read()
                 for f in os.listdir(i18n) if f.endswith('.es.json')}
    try:
        out = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'i18n_pages.py'), 'extract'],
                             capture_output=True, text=True, cwd=ROOT, timeout=120).stdout
    except Exception as e:  # noqa
        warn.append(('tools/i18n', 'No se pudo revisar traducciones', str(e)))
        out = ''
    finally:
        for f in os.listdir(i18n):
            if f.endswith('.es.json'):
                if f in guardados:
                    open(os.path.join(i18n, f), 'wb').write(guardados[f])
                else:
                    os.remove(os.path.join(i18n, f))
    for line in out.splitlines():
        m = re.match(r'(\S+): \d+ textos · pendientes (\{.*\})', line)
        if m:
            pend = {k: v for k, v in eval(m.group(2)).items() if v}
            if pend:
                warn.append((m.group(1), 'Textos sin traducir', ', '.join(f'{k}: {v}' for k, v in pend.items())))


def main():
    solo_texto = '--solo-texto' in sys.argv
    allow = load_allow()
    err, warn, canon = [], [], set()
    for f in html_files():
        raw = open(os.path.join(ROOT, f), encoding='utf-8').read()
        check_text(f, raw, allow, err, warn)
        if not solo_texto:
            check_structure(f, raw, err, warn, canon)
    if not solo_texto:
        check_sitemap(err, warn, canon)
        check_i18n(warn)

    gh = os.environ.get('GITHUB_ACTIONS') == 'true'
    for kind, items in (('ERROR', err), ('AVISO', warn)):
        for path, what, sn in items:
            if gh:
                print(f'::{"error" if kind == "ERROR" else "warning"} file={path}::{what}: {sn}')
            else:
                print(f'{kind:5} {path}: {what}\n       {sn}')
    print(f'\n{len(err)} errores · {len(warn)} avisos')
    sys.exit(1 if err else 0)


if __name__ == '__main__':
    main()
