"""세로로 놓은 브레드보드(인쇄 번호 60이 위, a~e가 오른쪽) 기준 배치도. 만능기판 연결판(저전압 회로만).
구멍 이름은 보드에 인쇄된 번호 그대로다 (인쇄 번호 = 64 − 기존 그림 번호).
출력: docs/breadboard_portrait_perf.svg  (PNG는 브라우저 렌더)
"""
import os, math, sys
WIRES = '--wires' in sys.argv      # 우노 신호선 자리만 강조한 그림
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'docs', 'breadboard_portrait_wires.svg' if WIRES else 'breadboard_portrait_perf.svg')
P = 28
Y0 = 190
W, H = (1750 if WIRES else 1900), Y0 + 63 * P + 130
BX = 470                       # 보드 왼쪽 끝
XS = {'B+': BX + 40, 'B-': BX + 40 + P, 'j': BX + 120, 'i': BX + 120 + P, 'h': BX + 120 + 2 * P, 'g': BX + 120 + 3 * P, 'f': BX + 120 + 4 * P,
      'e': BX + 290, 'd': BX + 290 + P, 'c': BX + 290 + 2 * P, 'b': BX + 290 + 3 * P, 'a': BX + 290 + 4 * P,
      'T-': BX + 290 + 4 * P + 80, 'T+': BX + 290 + 5 * P + 80}
BW = XS['T+'] + 40 - BX
F = 'font-family="Noto Sans CJK KR, Malgun Gothic, Apple SD Gothic Neo, sans-serif"'
RAILNAME = {'T+': '오른쪽 바깥 줄(+5V)', 'T-': '오른쪽 안쪽 줄(GND)', 'B-': '왼쪽 안쪽 줄(GND)', 'B+': '왼쪽 바깥 줄(+5V)'}
o, top, items, wl = [], [], [], []
def yy(d): return Y0 + (d - 1) * P            # d = 기존 그림 열 번호
def pos(s):
    if s[0] in 'TB': return XS[s[:2]], yy(int(s[2:]))
    return XS[s[0]], yy(int(s[1:]))
def nm(s):
    if s[0] in 'TB': return RAILNAME[s[:2]]
    return f'{s[0]}{64 - int(s[1:])}'
def pin(x, y): return f'<rect x="{x-4}" y="{y-4}" width="8" height="8" rx="2" fill="#d5d5d5" stroke="#555"/>'
def num(x, y, n, col='#222'):
    if WIRES: return
    top.append(f'<circle cx="{x}" cy="{y}" r="10.5" fill="#fff" stroke="{col}" stroke-width="1.8"/>'
               f'<text x="{x}" y="{y+4.5}" font-size="12.5" text-anchor="middle" font-weight="700" fill="{col}" {F}>{n}</text>')
def add(kind, desc, col):
    items.append((kind, desc, col)); return len(items)
def mid(p1, p2, off):
    return (p1[0] + p2[0]) / 2 + off[0], (p1[1] + p2[1]) / 2 + off[1]
def res(h1, h2, val, off=(0, 0)):
    p1, p2 = pos(h1), pos(h2); L = math.hypot(p2[0]-p1[0], p2[1]-p1[1]); ang = math.degrees(math.atan2(p2[1]-p1[1], p2[0]-p1[0]))
    mx, my = mid(p1, p2, (0, 0)); bl = min(40, L - 12)
    o.append(f'<g transform="translate({mx},{my}) rotate({ang})"><line x1="{-L/2}" x2="{L/2}" y1="0" y2="0" stroke="#999" stroke-width="3"/>'
             f'<rect x="{-bl/2}" y="-8" width="{bl}" height="16" rx="7" fill="#7fb8e6" stroke="#3f6f96" stroke-width="1.3"/></g>{pin(*p1)}{pin(*p2)}')
    n = add('저항 ' + val, f'{nm(h1)} ↔ {nm(h2)}', '#1f5f99'); num(mx + off[0], my + off[1], n, '#1f5f99')
def cap(h1, h2, code, off=(0, 0)):
    p1, p2 = pos(h1), pos(h2); mx, my = mid(p1, p2, (0, 0))
    o.append(f'<line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="#999" stroke-width="3"/>'
             f'<ellipse cx="{mx}" cy="{my}" rx="12" ry="12" fill="#e9a92b" stroke="#946410" stroke-width="1.3"/>{pin(*p1)}{pin(*p2)}')
    n = add(f'커패시터 {code}', f'{nm(h1)} ↔ {nm(h2)}', '#a36a00'); num(mx + off[0], my + off[1], n, '#a36a00')
def jmp(h1, h2, what, color='#2a9d5c', off=(0, 0)):
    p1, p2 = pos(h1), pos(h2)
    o.append(f'<line x1="{p1[0]}" y1="{p1[1]}" x2="{p2[0]}" y2="{p2[1]}" stroke="{color}" stroke-width="7" stroke-linecap="round"/>{pin(*p1)}{pin(*p2)}')
    n = add('점퍼선', f'{nm(h1)} ↔ {nm(h2)}  ({what})', '#222'); mx, my = mid(p1, p2, off); num(mx, my, n)
def ext(h, label, color, side, what, dy=0):
    x, y = pos(h); x2 = BX - 30 if side == 'L' else BX + BW + 30
    top.append(f'<path d="M{x},{y} L{x2},{y+dy}" stroke="{color}" stroke-width="5" stroke-linecap="round" fill="none" opacity="0.85"/>{pin(x, y)}')
    tx = x2 - 8 if side == 'L' else x2 + 8
    top.append(f'<text x="{tx}" y="{y+dy+6}" font-size="17" font-weight="700" fill="{color}" text-anchor="{"end" if side=="L" else "start"}" {F}>{label}</text>')
    add('바깥 선 ' + label.split(' ')[0], f'{nm(h)}  ({what})', color)
    if WIRES:
        top.append(f'<circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{color}" stroke-width="3.5"/>')
        wl.append((label, nm(h), color))
def q(dE, dB, dC, row, name):
    # 평평한 면이 가운데 홈 쪽
    x = XS[row]; ys = [yy(dE), yy(dB), yy(dC)]; y1, y2 = min(ys) - 13, max(ys) + 13; s = 1 if row == 'e' else -1
    o.append(f'<path d="M{x-s*9},{y1} L{x-s*9},{y2} Q{x+s*40},{(y1+y2)/2} {x-s*9},{y1} Z" fill="#222" stroke="#000"/>')
    for d, t in ((dE, 'E'), (dB, 'B'), (dC, 'C')):
        o.append(pin(x, yy(d)) + f'<text x="{x+s*17}" y="{yy(d)+5}" font-size="12" font-weight="700" fill="#ffd54a" text-anchor="middle" {F}>{t}</text>')
    r = {dE: 'E', dB: 'B', dC: 'C'}
    n = add(f'트랜지스터 {name} (2N3904)', ', '.join(f'{r[d]}={row}{64-d}' for d in sorted(r)) + '  · 평평한 면이 가운데 홈 쪽', '#222')
    num(x + s * 44, (y1 + y2) / 2, n)
def ic(d0):
    x1, x2 = XS['f'] - 2, XS['e'] + 2; y1, y2 = yy(d0) - 14, yy(d0 + 3) + 14
    for i in range(4): o.append(pin(XS['f'], yy(d0 + i)) + pin(XS['e'], yy(d0 + i)))
    o.append(f'<rect x="{x1+8}" y="{y1}" width="{x2-x1-16}" height="{y2-y1}" rx="4" fill="#1b1b1b"/>'
             f'<path d="M{(x1+x2)/2-9},{y1} a9,9 0 0 0 18,0" fill="#666"/><circle cx="{x1+19}" cy="{y1+13}" r="3.5" fill="#999"/>'
             f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2+5}" font-size="13" font-weight="700" fill="#eee" text-anchor="middle" {F}>555</text>'
             f'<text x="{(x1+x2)/2}" y="{y1-8}" font-size="12" font-weight="700" fill="#c62828" text-anchor="middle" {F}>홈</text>')
    for i in range(4):
        o.append(f'<text x="{x1+15}" y="{yy(d0+i)+4}" font-size="10" fill="#ffd54a" text-anchor="middle" {F}>{i+1}</text>'
                 f'<text x="{x2-15}" y="{yy(d0+i)+4}" font-size="10" fill="#ffd54a" text-anchor="middle" {F}>{8-i}</text>')
    add('TLC555', f'1~4번 = f{64-d0}~f{64-d0-3}, 8~5번 = e{64-d0}~e{64-d0-3}  · 반달 홈이 위(60 쪽), 1번이 왼쪽 위', '#222')

# ---------- 보드 ----------
o.append(f'<rect x="{BX}" y="{Y0-45}" width="{BW}" height="{63*P+70}" rx="10" fill="#f6f5f0" stroke="#bbb" stroke-width="2"/>')
o.append(f'<rect x="{(XS["f"]+XS["e"])/2-9}" y="{Y0-20}" width="18" height="{62*P+40}" fill="#e3e1d8"/>')
for r, col in (('B+', '#2a66c8'), ('B-', '#d0312d'), ('T-', '#2a66c8'), ('T+', '#d0312d')):   # 이 보드의 인쇄 색
    lx = XS[r] + (-15 if r in ('B+', 'T-') else 15)
    o.append(f'<line x1="{lx}" y1="{Y0-10}" x2="{lx}" y2="{yy(63)+10}" stroke="{col}" stroke-width="2.5"/>')
for d in range(1, 64):
    for r in 'abcdefghij': o.append(f'<rect x="{XS[r]-4.5}" y="{yy(d)-4.5}" width="9" height="9" rx="1.5" fill="#3a3a3a"/>')
    if 2 <= d <= 60 and (d - 1) % 6 != 0:
        for r in ('T+', 'T-', 'B-', 'B+'): o.append(f'<rect x="{XS[r]-4.5}" y="{yy(d)-4.5}" width="9" height="9" rx="1.5" fill="#3a3a3a"/>')
    p = 64 - d
    if p % 5 == 0 or p == 1:
        for x in (XS['j'] - 26, XS['a'] + 26):
            o.append(f'<text x="{x}" y="{yy(d)+6}" font-size="16" font-weight="700" fill="#555" text-anchor="middle" {F}>{p}</text>')
for r in 'abcdefghij':
    for y in (Y0 - 24, yy(63) + 34): o.append(f'<text x="{XS[r]}" y="{y}" font-size="16" font-weight="700" fill="#555" text-anchor="middle" {F}>{r}</text>')
for r, t, c in (('B+', '+5V', '#c62828'), ('B-', 'GND', '#111'), ('T-', 'GND', '#111'), ('T+', '+5V', '#c62828')):
    o.append(f'<text x="{XS[r] + (-14 if r in ("B+","T-") else 14)}" y="{Y0-52}" font-size="15" font-weight="700" fill="{c}" text-anchor="middle" {F}>{t}</text>')

NB = len(o)
# ---------- 공통 ----------
jmp('T+60', 'B+60', '바깥 줄끼리: +5V', '#fff', (0, -14)); jmp('T-59', 'B-59', '안쪽 줄끼리: GND', '#fff', (0, -14))
ext('T+2', '우노 5V', '#d0312d', 'R', '오른쪽 바깥 줄 맨 위'); ext('T-4', '우노 GND', '#111', 'R', '오른쪽 안쪽 줄 위쪽')
ext('B-32', 'D3', '#8a5a2b', 'L', '왼쪽 안쪽 줄(GND). 아밍 허용'); ext('B-35', '만능기판 H2 GND', '#111', 'L', '왼쪽 안쪽 줄(GND)')
ncommon = len(items)

def channel(k, ka, trig, gate, g):
    ext(f'a{3+k}' if k == 0 else f'e{3+k}', ka + ' 유지', '#e0a800', 'R', '유지 신호')
    cap(f'c{3+k}', f'c{5+k}', '100nF(104)', (-26, 0)); res(f'b{5+k}', f'b{8+k}', '1kΩ', (26, 0)); res(f'a{8+k}', f'T-{9+k}', '10kΩ', (0, -17))
    q(7 + k, 8 + k, 9 + k, 'e', 'Q3' if k == 0 else 'Q4')
    jmp(f'a{7+k}', f'T-{6+k}', '이미터 → GND', '#f2c400', (0, -15)); jmp(f'd{9+k}', f'd{11+k}', '컬렉터 → 555 7번', '#2a9d5c', (0, 0))
    ic(10 + k)
    jmp(f'a{10+k}', f'T+{10+k}', '555 8번 → +5V', '#2a9d5c', (-20, -14)); jmp(f'b{11+k}', f'b{12+k}', '555 7번 ↔ 6번', '#888', (-22, 0))
    res(f'a{11+k}', f'T+{11+k}', '470kΩ', (10, 0)); cap(f'a{12+k}', f'T-{12+k}', '100nF(104)', (0, 0)); cap(f'a{13+k}', f'T-{14+k}', '10nF(103)', (0, 0))
    ext(f'j{8+k}', trig + ' 트리거', '#2a9d5c', 'L', '트리거')
    cap(f'h{8+k}', f'h{11+k}', '10nF(103)', (0, 0)); jmp(f'j{10+k}', f'B-{10+k}', '555 1번 → GND', '#f2c400', (0, -15))
    res(f'i{11+k}', f'B+{11+k}', '10kΩ', (-40, 0)); jmp(f'j{13+k}', f'B+{14+k}', '555 4번 → +5V', '#2a9d5c', (-20, 14))
    res(f'g{12+k}', f'g{16+k}', '330Ω', (0, 0)); jmp(f'h{16+k}', f'h{20+k}', '330Ω → G+ 줄', '#8e44ad', (0, 0))
    q(25 + k, 24 + k, 23 + k, 'f', 'Q1' if k == 0 else 'Q2')
    jmp(f'h{23+k}', f'h{21+k}', 'Q 컬렉터 → G− 줄', '#111', (0, 0)); jmp(f'j{25+k}', f'B-{24+k}', '이미터 → GND', '#f2c400', (0, -15))
    res(f'i{24+k}', f'i{28+k}', '1kΩ', (0, 0)); ext(f'g{28+k}', gate + ' 게이트', '#2a66c8', 'L', '게이트', 14); res(f'j{28+k}', f'B-{28+k}', '10kΩ', (0, 17))
    ext(f'j{20+k}', f'H1 G{g}+', '#8e44ad', 'L', '만능기판 H1. 시험 때는 LED 긴 다리', -8); ext(f'j{21+k}', f'H1 G{g}−', '#607d8b', 'L', '만능기판 H1. 시험 때는 LED 짧은 다리', 14)
channel(0, 'D9', 'D4', 'D5', 1); n1 = len(items); channel(30, 'D10', 'D7', 'D6', 2)

NP = len(o)
# ---------- 목록 ----------
def listing(x, y, title, rng, numbered_from):
    o.append(f'<text x="{x}" y="{y}" font-size="21" font-weight="700" fill="#111" {F}>{title}</text>'); y += 12
    for i in rng:
        kind, desc, col = items[i]; y += 26
        lead = f'{i+1}.' if not kind.startswith(('바깥 선', 'TLC555')) else '•'
        o.append(f'<text x="{x}" y="{y}" font-size="16" {F}><tspan font-weight="700" fill="{col}">{lead} {kind}</tspan><tspan fill="#333">  {desc}</tspan></text>')
    return y
LX = BX + BW + 250
if WIRES:
    o[NB:NP] = ['<g opacity="0.28">'] + o[NB:NP] + ['</g>']
if not WIRES:
    listing(LX, 70, '공통', range(0, ncommon), 0)
    listing(LX, 300, 'CH1 (손목)', range(ncommon, n1), 0)
    listing(LX, yy(31) + 60, 'CH2 (삼두)', range(n1, len(items)), 0)
else:
    # 시험용 LED (CH1: j44-j43, CH2: j14-j13)
    for d, t in ((20, 'CH1'), (50, 'CH2')):
        x = XS['j'] - 0; y1, y2 = yy(d), yy(d + 1)
        top.append(f'<circle cx="{XS["i"]+4}" cy="{(y1+y2)/2}" r="15" fill="#ff3b30" stroke="#8b0000" stroke-width="2" opacity="0.9"/>'
                   f'<text x="{XS["i"]+4}" y="{(y1+y2)/2+5}" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" {F}>LED</text>')
    y = 150
    o.append(f'<text x="{LX-60}" y="{y-40}" font-size="24" font-weight="700" fill="#111" {F}>우노에서 오는 선 (우노 핀 → 꽂는 구멍)</text>')
    order = ['우노 5V', '우노 GND', 'D3', 'D9 유지', 'D4 트리거', 'D5 게이트', 'D10 유지', 'D7 트리거', 'D6 게이트']
    d = {l: (h, c) for l, h, c in wl}
    for l in order:
        h, c = d[l]
        if l == 'D9 유지': y += 14; o.append(f'<text x="{LX-60}" y="{y}" font-size="19" font-weight="700" fill="#555" {F}>CH1 — 먼저 이것만</text>'); y += 36
        if l == 'D10 유지': y += 14; o.append(f'<text x="{LX-60}" y="{y}" font-size="19" font-weight="700" fill="#555" {F}>CH2 — CH1이 켜진 뒤에</text>'); y += 36
        o.append(f'<line x1="{LX-60}" y1="{y-7}" x2="{LX-10}" y2="{y-7}" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'
                 f'<text x="{LX+6}" y="{y}" font-size="21" {F}><tspan font-weight="700" fill="{c}">{l.split(" ")[-1] if l.startswith("우노") else l.split(" ")[0]}</tspan><tspan fill="#222">  →  {h}</tspan><tspan fill="#777" font-size="16">{"" if l.startswith(("우노","D3")) else "   (" + l.split(" ")[1] + ")"}</tspan></text>')
        y += 40
    y += 30
    for t in ['시험용 LED (저항 없이 LED만)', 'CH1: 긴 다리 j44, 짧은 다리 j43', 'CH2: 긴 다리 j14, 짧은 다리 j13', '', 'H1·H2로 가는 선은 LED 시험을 통과한 뒤에 꽂는다.', '흐리게 그린 부품은 이미 꽂혀 있는 것 (건드리지 않는다).']:
        o.append(f'<text x="{LX-60}" y="{y}" font-size="18" fill="#333" {F}>{t}</text>'); y += 30
o.append(f'<text x="30" y="50" font-size="30" font-weight="700" fill="#111" {F}>브레드보드 배치도 — 보드 인쇄 번호 기준 (세로, 60이 위)</text>')
o.append(f'<text x="30" y="82" font-size="17" fill="#444" {F}>구멍 이름은 보드에 인쇄된 글자·숫자 그대로. 저전압 회로만 (TENS 선은 꽂지 않는다)</text>')
notes = ['레일은 색이 아니라 위치로:', '오른쪽 바깥 = +5V, 오른쪽 안쪽 = GND', '왼쪽 안쪽 = GND, 왼쪽 바깥 = +5V', '(왼쪽은 인쇄 색과 반대다)', '', '레일 구멍은 같은 높이 근처', '아무 구멍이나 같다.', '', 'a~e 37~47, f43·f44, f13·f14는', '비워 둔다.', '', 'CH2는 CH1을 30칸 아래로', '그대로 복제한 것.']
for i, t in enumerate(notes): o.append(f'<text x="30" y="{150+i*26}" font-size="16.5" fill="#333" {F}>{t}</text>')
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>' + '\n'.join(o + top) + '</svg>'
open(OUT, 'w', encoding='utf-8').write(svg); print(OUT, len(items))
