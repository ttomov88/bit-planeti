"""Сглобява index.html от src/ и voice/. Пускане: python3 build.py"""
import json, pathlib
R = pathlib.Path(__file__).parent
rd = lambda p: (R / p).read_text(encoding='utf-8')
g = json.loads(rd('src/geo.json'))
js = ''.join(rd('src/' + f) for f in ('core.js', 'g1.js', 'g2.js', 'g3.js'))
geo = 'const GEO=' + json.dumps({'bg': g['bg'], 'world': g['world']}) + ';\n'
(R / 'index.html').write_text(rd('src/a.html') + geo + js + '}\n</script>\n' + rd('voice/voice.html') + '</body></html>\n', encoding='utf-8')
