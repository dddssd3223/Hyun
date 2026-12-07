# 사회① XI~XII단원 기말 파이널 모의고사 빌더: python3 build_mock.py <회차> <data.json>
import json, re, sys, html as H
EXAM = '/home/user/Hyun/exam/'
N = int(sys.argv[1]); items = json.load(open(sys.argv[2], encoding='utf-8'))
assert len(items) == 30, len(items)
import os
mp = sys.argv[2].replace('.json', '_pics.json')
if os.path.exists(mp):
    for k, (f, w) in json.load(open(mp, encoding='utf-8')).items():
        items[int(k) - 1]['pic'] = f; items[int(k) - 1]['pic_w'] = w
pts = [it['pts'] for it in items]
n3, n4 = pts.count(3), pts.count(4)
assert sum(pts) == 100 and n3 + n4 == 30, (n3, n4, sum(pts))
C = '①②③④⑤'
NAME = f'기말 파이널 모의고사 {N}회'
DATE = '2026.12.07'


def q_html(no, it):
    o = [f'<div class="q">', f'  <div class="stem"><b class="no">{no}.</b> {it["stem"]} <span class="pt">({it["pts"]}점)</span></div>']
    if it.get('pic'):
        w = it.get('pic_w') or '100%'
        o.append(f'  <div class="pic"><img src="img/tb2/{it["pic"]}" style="width:{w}"></div>')
    if it.get('bx'):
        cls = ' class="hang"' if it.get('bx_hang') else ''
        o.append('  <div class="bx">' + ''.join(f'<p{cls}>{p}</p>' for p in it['bx']) + '</div>')
    if it.get('bogi'):
        o.append('  <div class="bogi">' + ''.join(f'<p>{p}</p>' for p in it['bogi']) + '</div>')
    if it.get('table'):
        t = it['table']
        rows = ''.join(f'<tr><td>{C[i]}</td>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for i, r in enumerate(t['rows']))
        o.append('  <table class="ot"><tr><th></th>' + ''.join(f'<th>{h}</th>' for h in t['head']) + f'</tr>{rows}</table>')
    else:
        cols = it.get('cols', 1)
        cls = {1: 'opts c1', 2: 'opts c2', 3: 'opts'}[cols]
        o.append(f'  <div class="{cls}">' + ''.join(f'<div>{C[i]} {x}</div>' for i, x in enumerate(it['opts'])) + '</div>')
    o.append('</div>')
    return '\n'.join(o)


src = open(EXAM + '1학년_사회_파이널모의고사_1회.html', encoding='utf-8').read()
a = src.index('<div id="pool">') + len('<div id="pool">'); b = src.index('<div class="end" id="endblock">')
s = src[:a] + '\n' + '\n'.join(q_html(i + 1, it) for i, it in enumerate(items)) + '\n\n' + src[b:]
s = s.replace('const MAXQ = 3;', 'const MAXQ = 4;')
s = s.replace('<title>1학년 사회 파이널 모의고사 1회</title>', f'<title>1학년 사회 {NAME}</title>')
s = s.replace('<span class="t2">파이널 모의고사 1회</span>', f'<span class="t2" style="font-size:85%;letter-spacing:-0.5px">{NAME}</span>')
s = s.replace('10월&nbsp;&nbsp;3일(토)', '12월&nbsp;&nbsp;7일(월)')
s = re.sub(r'<td>\d+문항x3점</td><td>\d+점</td>', f'<td>{n3}문항x3점</td><td>{n3*3}점</td>', s)
s = re.sub(r'<td>\d+문항x4점</td><td>\d+점</td>', f'<td>{n4}문항x4점</td><td>{n4*4}점</td>', s)
assert NAME in s and '12월' in s
out = f'{EXAM}1학년_사회_기말_파이널모의고사_{N}회'
open(out + '.html', 'w', encoding='utf-8').write(s)

# 정답/배점 + 해설
k = open(EXAM + '1학년_사회_파이널모의고사_1회_정답.html', encoding='utf-8').read()
k = k.replace('<title>파이널 모의고사 1회 정답/배점</title>', f'<title>{NAME} 정답/배점</title>')
k = k.replace('2026.10.03', DATE).replace('파이널 모의고사 1회 &nbsp;', f'{NAME} &nbsp;')


def row(m):
    r = int(m.group(1)); out = '<tr>'
    for n in (r, r + 15, r + 30, r + 45):
        p, an = (items[n - 1]['pts'], items[n - 1]['ans']) if n <= 30 else ('', '')
        out += f'<td>{n}</td><td>{p}</td><td>{an}</td><td></td>'
    return out + '</tr>'


k, c = re.subn(r'<tr><td>(\d+)</td><td>\d*</td><td>\d*</td><td></td><td>\d+</td>.*?</tr>', row, k)
assert c == 15, c
exp = ''.join(f'<tr><td>{i+1}</td><td>{C[it["ans"]-1]}</td><td class="l">{it["exp"]}</td><td>{it["page"]}</td></tr>' for i, it in enumerate(items))
page2 = f'''<div class="page" style="padding:14mm 13mm"><h1 style="position:static;font-size:15pt;margin-bottom:5mm">{NAME} 해설</h1>
<table style="width:100%;font-size:8pt;line-height:1.3"><colgroup><col style="width:6%"><col style="width:6%"><col><col style="width:7%"></colgroup>
<tr class="h"><td>문항</td><td>정답</td><td>해설</td><td>교과서</td></tr>{exp}</table>
<style>td.l{{text-align:left;padding:0.6mm 1.6mm}}</style><div style="text-align:right;margin-top:3mm">SEL입시연구소 · 이석준 T</div></div>'''
k = k.replace('</div></body></html>', '</div>' + page2 + '</body></html>')
open(out + '_정답.html', 'w', encoding='utf-8').write(k)
print('ok', out, n3, n4, {i: [x['ans'] for x in items].count(i) for i in range(1, 6)})
