# 사회① XI~XII단원 교과서 빈칸·OX·자료 문제집 빌더: python3 build_wb.py <wb.json>
import json, re, sys
EXAM = '/home/user/Hyun/exam/'
d = json.load(open(sys.argv[1], encoding='utf-8'))
U = d['units']; B = d['blanks']; X = d['ox']; F = d['figs']
assert len(B) == 50 and len(X) == 50, (len(B), len(X))
TOT = 100 + len(F)
BL = '<span class="bl">&nbsp;</span>'
ans_of = lambda t: ', '.join(re.findall(r'\{\{(.*?)\}\}', t))
blank = lambda t: re.sub(r'\{\{.*?\}\}', BL, t)


def units_block(items, start, render, tips):
    o = []
    for ui, u in enumerate(U):
        its = [(i, it) for i, it in enumerate(items) if it['u'] == ui]
        if not its:
            continue
        o.append(f'<div class="unit"><div class="uh">{u["name"]}<span class="pg">교과서 {u["pages"]}쪽</span></div><div class="items">')
        o += [render(start + i, it) for i, it in its]
        o.append('</div>')
        if tips.get(str(ui)):
            o.append(f'<div class="tip c{ui % 3}"><b>이석준쌤의 한마디 :</b> {tips[str(ui)]}</div>')
        o.append('</div>')
    return '\n'.join(o)


p1 = units_block(B, 1, lambda n, it: f'<div class="it"><span class="n">{n}.</span><span class="t">{blank(it["t"])}</span><span class="p">p.{it["p"]}</span></div>', d.get('blank_tips', {}))
p2 = units_block(X, 51, lambda n, it: f'<div class="it"><span class="n">{n}.</span><span class="t">{it["t"]}</span><span class="p">p.{it["p"]}</span><span class="oxb">( O · X )</span></div>', d.get('ox_tips', {}))


def fq(n, it):
    t = blank(it['t'])
    tail = ' <span class="oxb" style="float:right">( O · X )</span>' if it['type'] == 'OX' else ''
    ansl = '' if it['type'] == 'OX' else '<div class="ansl">답 :</div>'
    return (f'<div class="fq"><div class="fh"><span class="fn">{n}</span><span class="ft">{it["type"]}</span><span class="fp">교과서 p.{it["p"]}</span></div>'
            f'<img src="img/tb2/{it["fig"]}"><div class="fqt">{t}{tail}</div>{ansl}</div>')


p3 = []
n = 101
for ui, u in enumerate(U):
    its = [it for it in F if it['u'] == ui]
    if not its:
        continue
    p3.append(f'<div class="uh" style="margin:2mm 0 3mm">{u["name"]}<span class="pg">교과서 {u["pages"]}쪽</span></div><div class="figs">')
    for k in range(0, len(its), 2):
        cells = [fq(n + j, it) for j, it in enumerate(its[k:k + 2])]
        if len(cells) == 1:
            cells.append('<div class="fq empty"></div>')
        p3.append('<div class="frow">' + ''.join(cells) + '</div>')
        n += len(its[k:k + 2])
    p3.append('</div>')

parts = (f'<div class="part"><h2 style="margin-top:0">PART 1. 교과서 빈칸 채우기 50</h2>\n<div class="intro">교과서 핵심 문장의 빈칸에 알맞은 말을 써 보자. 오른쪽의 쪽수는 교과서 위치이다.</div>\n{p1}\n</div>\n'
         f'<div class="part"><h2 style="margin-top:0">PART 2. 헷갈리는 개념 OX 50</h2>\n<div class="intro">옳으면 O, 옳지 않으면 X에 표시하자. X라면 어디가 틀렸는지 밑줄을 긋고 고쳐 써 보자.</div>\n{p2}\n</div>\n'
         + (f'<div class="part"><h2 style="margin-top:0">PART 3. 교과서 자료·그림 문제</h2>\n<div class="intro">교과서에 실린 그림, 사진, 만화, 도표를 보고 물음에 답해 보자. 자료 위 쪽수로 교과서 위치를 확인할 수 있다.</div>\n' + '\n'.join(p3) + '\n</div>\n' if F else ''))

s = open(EXAM + '1학년_사회_교과서문제집.html', encoding='utf-8').read()
a = s.index('<div class="part">'); b = s.rindex('</body>')
s = s[:a] + parts + s[b:]
rep = [('목일중학교 1학년 · 2026학년도 2학기 중간고사 대비', '목일중학교 1학년 · 2026학년도 2학기 기말고사 대비'),
       ('사회 ① Ⅶ~Ⅸ단원 · 교과서 128~179쪽', '사회 ① Ⅺ~Ⅻ단원 · 교과서 201~237쪽'),
       ('<small>교과서 169선</small>', f'<small>교과서 {TOT}선</small>'),
       ('교과서 그림·사진·자료 문제 69', f'교과서 그림·사진·자료 문제 {len(F)}')]
if not F:
    rep[-1] = ('<li>교과서 그림·사진·자료 문제 69</li>', '')
for x, y in rep:
    assert x in s, x
    s = s.replace(x, y)
s = re.sub(r'<title>.*?</title>', '<title>중1 사회 기말 교과서 빈칸·OX·자료</title>', s)
open(EXAM + '1학년_사회_기말_교과서문제집.html', 'w', encoding='utf-8').write(s)

# 정답
t = open(EXAM + '1학년_사회_교과서문제집_정답.html', encoding='utf-8').read()
head = t[:t.index('<body')]
rows = ''
for i in range(25):
    L, R = B[i], B[i + 25]
    rows += f'<tr><td class="n">{i+1}</td><td class="a">{ans_of(L["t"])}</td><td class="pg">{L["p"]}</td><td class="n">{i+26}</td><td class="a">{ans_of(R["t"])}</td><td class="pg">{R["p"]}</td></tr>\n'
oxr = ''.join(f'<tr><td class="n">{51+i}</td><td class="o">{it["a"]}</td><td>{it["exp"]}</td><td class="pg">{it["p"]}</td></tr>\n' for i, it in enumerate(X))
fr = ''.join(f'<tr><td class="n">{101+i}</td><td class="pg">{it["type"]}</td><td class="a">{it["a"] if it["type"]!="빈칸" else ans_of(it["t"])}</td><td>{it["exp"]}</td><td class="pg">{it["p"]}</td></tr>\n' for i, it in enumerate(F))
body = (f'<body>\n<h1 style="font-family:NanumMyeongjo,serif;text-align:center;margin:0 0 1mm">중1 사회 기말 교과서 빈칸·OX·자료 문제 정답과 해설</h1><div style="text-align:center;margin-bottom:5mm">SEL입시연구소 · 이석준 T</div>\n'
        f'<h2>PART 1. 빈칸 채우기 (1~50)</h2>\n<table class="ak"><tr><th>번호</th><th>정답</th><th>쪽</th><th>번호</th><th>정답</th><th>쪽</th></tr>\n{rows}</table>'
        f'<h2>PART 2. OX (51~100)</h2><table class="ak"><tr><th>번호</th><th>정답</th><th>해설</th><th>쪽</th></tr>\n{oxr}</table>'
        f'<h2>PART 3. 교과서 자료·그림 문제 (101~{100+len(F)})</h2><table class="ak"><tr><th>번호</th><th>유형</th><th>정답</th><th>해설</th><th>쪽</th></tr>\n{fr}</table>'
        '<div class="tip" style="margin-left:20mm;margin-top:5mm"><b>이석준쌤의 한마디 :</b> X 문제는 "어디가 틀렸는지" 말할 수 있어야 진짜 아는 거예요. 그림 문제는 교과서 그림을 다시 펴서 말풍선까지 꼼꼼히!</div>\n</body>\n</html>')
open(EXAM + '1학년_사회_기말_교과서문제집_정답.html', 'w', encoding='utf-8').write(head + body)
print('ok', TOT, len(F), {k: [x['a'] for x in X].count(k) for k in 'OX'})
