# 목일 양식 수학 기말 모의고사 빌더 (기출 2종 혼합, 원본 그림 사용): python3 build_math2.py
import json, re
EXAM = '/home/user/Hyun/exam/'
items = json.load(open(EXAM + 'math2_src/items.json', encoding='utf-8'))
N = len(items)
pts = [it['pts'] for it in items]
n4, n5 = pts.count(4), pts.count(5)
assert sum(pts) == 100, (sum(pts), n4, n5)
NUM = '①②③④⑤'


def body(it):
    o = []
    if it.get('pic'):
        o.append(f'<div class="pic"><img src="img/m2/{it["pic"]}" style="width:{it.get("pic_w", "70%")}"></div>')
    if it.get('bx'):
        o.append('<div class="bx">' + ''.join(f'<p>{p}</p>' for p in it['bx']) + '</div>')
    if it.get('bogi'):
        o.append('<div class="bogi">' + ''.join(f'<p>{p}</p>' for p in it['bogi']) + '</div>')
    if it.get('opts_imgs'):
        o.append('<div class="oimg">' + ''.join(f'<div><img src="img/m2/{f}"></div>' for f in it['opts_imgs']) + '</div>')
    elif it.get('opts_img'):
        o.append(f'<div class="pic"><img src="img/m2/{it["opts_img"]}" style="width:{it.get("opts_w", "95%")}"></div>')
    elif it.get('opts'):
        cls = {1: 'opts c1', 2: 'opts c2', 3: 'opts', 5: 'opts c5'}[it.get('cols', 3)]
        o.append(f'<div class="{cls}">' + ''.join(f'<div>{NUM[i]} {t}</div>' for i, t in enumerate(it['opts'])) + '</div>')
    return '\n  '.join(o)


html = []
for i, it in enumerate(items, 1):
    html.append(f'<div class="q">\n  <div class="stem"><b class="no">{i}.</b> {it["stem"]} <span class="pt">({it["pts"]}점)</span></div>\n  {body(it)}\n</div>\n')

src = open(EXAM + '1학년_사회_파이널모의고사_1회.html', encoding='utf-8').read()
a0 = src.index('<div id="pool">') + len('<div id="pool">'); b0 = src.index('<div class="end" id="endblock">')
s = src[:a0] + '\n' + ''.join(html) + '\n' + src[b0:]
s = s.replace('<title>1학년 사회 파이널 모의고사 1회</title>', '<title>1학년 수학 기말 파이널 모의고사</title>')
s = s.replace('<div class="title">사회과<br><span class="t2">파이널 모의고사 1회</span></div>',
              '<div class="title">수학과<br><span class="t2" style="font-size:85%;letter-spacing:-0.5px">기말 파이널 모의고사</span></div>')
s = s.replace('10월&nbsp;&nbsp;3일(토)&nbsp;&nbsp;&nbsp;1교시', '12월&nbsp;&nbsp;7일(월)&nbsp;&nbsp;&nbsp;2교시')
s = (s.replace('과목코드(03)', '과목코드(04)').replace('const MAXQ = 3;', 'const MAXQ = 2;').replace('const FILL = 1.0;', 'const FILL = 0.74;')
     .replace('.col > .q { margin-bottom: 7mm; }', '.col > .q { margin-bottom: 14mm; }')
     .replace('font-size: 10pt; line-height: 1.62;', 'font-size: 10.4pt; line-height: 1.68;'))
s = s.replace('<span class="l1">(1)학년 (사회)과목</span>', '<span class="l1">(1)학년 (수학)과목</span>')
s = re.sub(r'<tr><td rowspan="2">선택형</td>.*?<td>계</td><td>\d+문항</td><td>100점</td></tr>',
           f'<tr><td rowspan="2">선택형</td><td>{n4}문항x4점</td><td>{n4*4}점</td></tr><tr><td>{n5}문항x5점</td><td>{n5*5}점</td></tr><tr><td>계</td><td>{N}문항</td><td>100점</td></tr>',
           s, count=1, flags=re.S)
css = '''
  i.mv { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 1.12em; }
  .ov { text-decoration: overline; text-decoration-thickness: 1px; }
  .fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 0.85em; line-height: 1.1; margin: 0 1px; }
  .fr, .fr > span { text-indent: 0; padding-left: 0; }
  .fr > span:first-child { border-bottom: 1px solid #000; padding: 0 2px; }
  .page.first .col.r { padding-top: 4mm; }
  .oimg { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm 2mm; margin-top: 2mm; align-items: end; justify-items: center; }
  .oimg img { width: 24mm; }
'''
s = s.replace('</style>', css + '</style>', 1)
s = s.replace("document.getElementById('pool').remove();", """document.querySelectorAll('.col').forEach(col => {
    const qs = Array.from(col.querySelectorAll(':scope > .q, :scope > .end'));
    if (!qs.length || !col.lastElementChild) return;
    const used = col.lastElementChild.getBoundingClientRect().bottom - col.getBoundingClientRect().top;
    const free = col.clientHeight - used;
    const rest = qs.filter(q => q.classList.contains('q')).slice(1);
    if (!rest.length) return;
    const g = Math.max(0, Math.min(free * 0.6 / rest.length, 175));
    rest.forEach(q => { q.style.marginTop = (parseFloat(getComputedStyle(q).marginTop) + g) + 'px'; });
  });
  document.getElementById('pool').remove();""")
s = s.replace('for (const b of blocks) {', "for (const b of blocks) {\n    if (b.classList.contains('end') && ci === 0) ci = 1;\n    if (b.querySelector && b.querySelector('.no') && b.querySelector('.no').textContent === '24.' && n < 8) { n += 1; page = makePage(n, false); cols = page.querySelectorAll('.col'); ci = 0; }", 1)
assert '수학과' in s and f'{n4}문항x4점' in s
open(EXAM + '1학년_수학_기말_파이널모의고사.html', 'w', encoding='utf-8').write(s)
print('ok', N, n4, n5)
