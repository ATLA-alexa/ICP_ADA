# -*- coding: utf-8 -*-
"""Build quatro-WORKING.html: the base page, then the bar photos, then the
patch block, all spliced in just before </body>. Run from the repo root, then
run scripts/build-crew.py for the crew file."""
import io

base = io.open('quatro.html', encoding='utf-8').read()
photos = io.open('quatro-photos.html', encoding='utf-8').read()
# 05.12.26: the dry bar storage photos, kept in the crew build too
store = io.open('quatro-photos-store.html', encoding='utf-8').read()
patch = io.open('quatro-patch.html', encoding='utf-8').read()
# The Russian, German and Arabic catalogs (02.12.26), keyed by the English
# text, go in the head so the page has them before its first render.
import json, os
cat = {}
for l in ('ru', 'de', 'ar'):
    f = os.path.join('i18n', l + '.json')
    if os.path.exists(f):
        cat[l] = json.load(io.open(f, encoding='utf-8'))
js = json.dumps(cat, ensure_ascii=False, separators=(',', ':'), sort_keys=True).replace('</', '<\\/')
base = base.replace('</head>', '<script>window.QUATRO_I18N = ' + js + ';</script>\n</head>', 1)
i = base.rindex('</body>')
out = base[:i] + photos + store + patch + '\n' + base[i:]
io.open('quatro-WORKING.html', 'w', encoding='utf-8').write(out)
print('quatro-WORKING.html built: %d bytes' % len(out))
