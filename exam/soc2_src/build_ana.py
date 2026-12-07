# 기말 모의고사 문항분석서 빌더: python3 build_ana.py <N>
import json, sys, html
EXAM = '/home/user/Hyun/exam/'
N = int(sys.argv[1])
A = json.load(open(f'{EXAM}soc2_src/data/ana{N}.json', encoding='utf-8'))
Q = json.load(open(f'{EXAM}soc2_src/data/mock{N}.json', encoding='utf-8'))
I = A['items']
assert len(I) == 30
C = '①②③④⑤'
UNITS = [('Ⅺ-01', '법의 의미와 목적', '202~205'), ('Ⅺ-02', '법의 종류와 사회법', '206~209'), ('Ⅺ-03', '재판의 의미와 공정한 재판', '210~217'),
         ('Ⅻ-01', '인권 보장과 기본권', '220~227'), ('Ⅻ-02', '기본권 제한과 기본권 침해 시 구제', '228~231'), ('Ⅻ-03', '근로자의 권리와 노동권 보장', '232~237')]
KIND = {1: '기본 개념', 2: '자료 해석·사례 적용', 3: '고난도·실전 최종 점검'}

old = open(EXAM + '1학년_사회_문항분석서.html', encoding='utf-8').read()
head = old[:old.index('<div class="diff">')]
tail = old[old.index('<div class="keep">'):]
for x, y in [('2학기 중간고사 대비 모의고사', '2학기 기말고사 대비 모의고사'), ('사회 ① Ⅶ~Ⅸ단원 · 교과서 128~179쪽', '사회 ① Ⅺ~Ⅻ단원 · 교과서 201~237쪽'),
             ('<small>D-3 모의고사</small>', f'<small>기말 모의고사 {N}회</small>'), ('오늘 틀린 문제가<br>3일 뒤 중간고사 점수!', '오늘 틀린 문제가<br>기말고사 점수!'),
             ('오늘 틀린 문제가 3일 뒤 중간고사 점수예요!', '오늘 틀린 문제가 기말고사 점수예요!'), ('중간고사 전날', '기말고사 전날')]:
    assert x in head, x
    head = head.replace(x, y)
import re
head = re.sub(r'<title>.*?</title>', f'<title>기말 파이널 모의고사 {N}회 문항 분석서</title>', head)

lv = {k: [i + 1 for i, it in enumerate(I) if it['level'] == k] for k in ('쉬움', '보통', '어려움', '킬러')}
killer = ', '.join(map(str, lv['킬러']))
o = [f'''<div class="diff">
  <h2 style="margin-top:0">이석준쌤의 모의고사 코멘트 · 기말 파이널 모의고사 {N}회</h2>
  <div class="df-memo">{A["comment"]}<div class="sig">- 이석준 쌤</div></div>
  <table class="df-tbl">
    <tr><th>쉬움</th><th>보통</th><th>어려움</th><th>킬러</th></tr>
    <tr><td>{len(lv["쉬움"])}문항</td><td>{len(lv["보통"])}문항</td><td>{len(lv["어려움"])}문항</td><td>{len(lv["킬러"])}문항 ({killer}번)</td></tr>
  </table>''']
for k, (sc, (bt, bb)) in enumerate(zip(['90~100점', '75~89점', '60~74점', '59점 이하'], A['bands'])):
    o.append(f'  <div class="band b{k+1}"><div class="bh"><span class="sc">{sc}</span><span class="bt">{bt}</span></div>\n    <div class="bb">{bb}</div></div>')
o.append('</div>\n')
o.append(f'''<div class="brand">SEL입시연구소</div>
<h1>2학기 기말고사 대비 파이널 모의고사 {N}회 1학년 사회 문항 분석서</h1>
<div class="sub">SEL입시연구소 학습 자료 · {KIND[N]} 회차 · 목일중학교 1학년 대상<br>출제 범위: 사회 ① Ⅺ. 일상생활과 법 ~ Ⅻ. 인권과 기본권 (교과서 201~237쪽)</div>
<h2>1. 출제 범위와 문항 배치</h2>
<table>
  <tr><th style="width:30%">단원</th><th style="width:16%">교과서 쪽</th><th style="width:18%">문항 번호</th><th>핵심 개념</th></tr>''')
for code, name, pg in UNITS:
    qs = [str(i + 1) for i, it in enumerate(I) if it['unit'] == code]
    o.append(f'  <tr><td>{code} {name}</td><td class="c">{pg}</td><td class="c">{", ".join(qs)}</td><td>{A["unit_concepts"].get(code, "")}</td></tr>')
o.append('</table>\n<table style="margin-top:3mm">\n  <tr><th style="width:20%">난이도</th><th>문항 번호</th><th style="width:12%">문항 수</th></tr>')
for k in ('쉬움', '보통', '어려움', '킬러'):
    extra = f' ({A["killer_note"]})' if k == '킬러' and A.get('killer_note') else ''
    o.append(f'  <tr><td class="c">{k}</td><td>{", ".join(map(str, lv[k]))}{extra}</td><td class="c">{len(lv[k])}</td></tr>')
o.append('</table>\n\n<div class="pb"></div>\n<h2 style="margin-top:0">2. 꼭 구별해야 할 개념 (오답이 많이 나올 부분)</h2>\n<div class="board">')
for k, nt in enumerate(A['notes']):
    o.append(f'<div class="note n{k%3}"><div class="nt">{nt["t"]}<span class="nq">{nt["q"]}</span></div><div class="nb">{nt["b"]}</div></div>')
o.append('</div>\n\n<h2 class="pb">3. 문항별 분석</h2>\n')
for i, it in enumerate(I):
    q = Q[i]
    pts = q['pts']
    wrong = it.get('wrong') or []
    wv = wrong[0] if len(wrong) == 1 else '<ul>' + ''.join(f'<li>{w}</li>' for w in wrong) + '</ul>'
    rows = [('핵심 개념', it['concept']), ('정답 근거', it['basis'])]
    if wrong:
        rows.append(('오답 피하기', wv))
    if it.get('review'):
        rows.append(('복습 포인트', it['review']))
    rh = ''.join(f'\n  <div class="row"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in rows)
    o.append(f'''<!-- {i+1} -->
<div class="qwrap">
<div class="q"><div class="qh"><div class="no">{i+1}</div><div class="meta"><span class="tag">{it["unit"]}</span><span class="tag">교과서 {it["page"]}</span><span class="tag">{it["level"]} · {pts}점</span><span class="tag">{it["type"]}</span></div><div class="ans">정답 {C[q["ans"]-1]}</div></div><div class="qb">{rh}
</div></div>
<div class="memo"><span class="who">이석준쌤의 한마디</span>{it["memo"]}</div>
</div>
''')
out = f'{EXAM}1학년_사회_기말_파이널모의고사_{N}회_문항분석서.html'
open(out, 'w', encoding='utf-8').write(head + '\n'.join(o) + '\n' + tail)
print('ok', out, {k: len(v) for k, v in lv.items()})
