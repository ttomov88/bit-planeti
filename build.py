"""Сглобява index.html от src/ и voice/. Пускане: python3 build.py; преди качване: python3 build.py --release (нов номер и дата на версията)"""
import json, pathlib, sys, datetime, zoneinfo
R = pathlib.Path(__file__).parent
rd = lambda p: (R / p).read_text(encoding='utf-8')
g = json.loads(rd('src/geo.json'))
js = ''.join(rd('src/' + f) for f in ('look.js', 'core.js', 'g1.js', 'g2.js', 'g4.js', 'g5.js', 'g6.js', 'g7.js', 'g8.js', 'g9.js', 'g10.js', 'g11.js', 'g3.js'))
if '--release' in sys.argv:
    v = json.loads(rd('version.json'))
    v = {'n': v['n'] + 1, 'd': datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Sofia')).strftime('%d.%m.%Y %H:%M')}
    (R / 'version.json').write_text(json.dumps(v) + '\n', encoding='utf-8')
geo = 'const VER=' + rd('version.json').strip() + ';\nconst UI=' + rd('src/ui.json').strip() + ';\nconst UIR=' + rd('src/uir.js').strip() + ';\nconst OPTS=' + rd('src/opts.json').strip() + ';\nconst BODY=' + json.dumps(rd('src/body.svg'), ensure_ascii=False) + ';\nconst TR=' + rd('src/tr.json').strip() + ';\nconst WORLD50=' + json.dumps(rd('src/world50.txt').strip()) + ';\nconst ENC=' + rd('src/enc.json').strip() + ';\nconst STORY=' + rd('src/stories.json').strip() + ';\nconst WORDP=' + rd('src/wordp.json').strip() + ';\nconst GEO=' + json.dumps({'bg': g['bg'], 'world': g['world']}) + ';\n'
(R / 'index.html').write_text(rd('src/a.html').replace('/*FONT*/', rd('src/font.css')) + geo + js + '}\n</script>\n' + rd('voice/voice.html') + '</body></html>\n', encoding='utf-8')
