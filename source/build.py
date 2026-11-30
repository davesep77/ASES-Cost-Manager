"""Rebuild index.html from the app template and the sample data.

    python build.py            (run inside the source folder; writes ../index.html)
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(here, 'sample-data.json'), encoding='utf-8'))
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', r'<\/')
html = open(os.path.join(here, 'app_template.html'), encoding='utf-8').read().replace('/*__DATA__*/', js)
open(os.path.join(here, '..', 'index.html'), 'w', encoding='utf-8').write(html)
print('index.html written,', len(html), 'bytes')
