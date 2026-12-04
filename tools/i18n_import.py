# -*- coding: utf-8 -*-
"""Convierte traducciones escritas por número de segmento en los JSON de i18n_pages.

  python3 tools/i18n_import.py <pagina> <idioma> <archivo.txt>

El .txt tiene una línea por texto: «N<TAB>traducción», donde N es la posición
del texto en tools/i18n/<pagina>.es.json. Un texto que no aparece se deja
igual que en español (nombres propios, correos, etc.).
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
page, lang, path = sys.argv[1:4]
keys = json.load(open(os.path.join(ROOT, 'tools', 'i18n', f'{page}.es.json'), encoding='utf-8'))
out_f = os.path.join(ROOT, 'tools', 'i18n', f'{page}.{lang}.json')
tr = json.load(open(out_f, encoding='utf-8')) if os.path.exists(out_f) else {}
seen = set()
for line in open(path, encoding='utf-8'):
    line = line.rstrip('\n')
    if not line.strip():
        continue
    n, text = line.split('\t', 1)
    tr[keys[int(n)]] = text
    seen.add(int(n))
same = [i for i in range(len(keys)) if i not in seen and keys[i] not in tr]
for i in same:
    tr[keys[i]] = keys[i]
json.dump(tr, open(out_f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{page}.{lang}: {len(seen)} traducidos, {len(same)} iguales al español: {same}')
