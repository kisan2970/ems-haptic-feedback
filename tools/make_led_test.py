"""우노 5V로 하는 LED 시험 배선 그림 (TENS 리드선은 뺀 상태, 간소화판 v2.2 기준).
출력: docs/led_test_uno.svg  (PNG는 브라우저로 렌더)
"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1840, 1150
F = 'font-family="Malgun Gothic, Apple SD Gothic Neo, WenQuanYi Zen Hei, sans-serif"'
o = []
def a(s): o.append(s)
def t(x, y, s, size=14, anchor='middle', c='#222', bold=False):
    w = 'font-weight="700"' if bold else ''
    a(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}" {F} {w}>{s}</text>')
def tag(x, y, s, size=13, c='#222', anchor='middle'):
    w = sum(1.0 if ord(ch) > 0x2e80 else 0.58 for ch in s) * size + 16
    x0 = x - w / 2 if anchor == 'middle' else x - 8 if anchor == 'start' else x - w + 8
    a(f'<rect x="{x0}" y="{y-size-4}" width="{w}" height="{size+11}" rx="6" fill="#fffdf5" stroke="{c}" stroke-width="1.4" opacity="0.97"/>')
    t(x, y, s, size, anchor, c, True)
def wire(d, col, w=7):
    a(f'<path d="{d}" fill="none" stroke="#00000045" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round"/>')
    a(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def pin(x, y): a(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" rx="2" fill="#ccc" stroke="#555"/>')
def ring(x, y, col): a(f'<circle cx="{x}" cy="{y}" r="15" fill="none" stroke="{col}" stroke-width="3.5"/>')

RED, BLK, ORG, GRN = '#d62728', '#222', '#ee7a1d', '#1d8348'
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-opacity="0.25"/></filter></defs>')
a(f'<rect width="{W}" height="{H}" fill="#e9e6df"/>')
t(40, 48, 'LED 시험 배선 — 우노 5V 사용 (TENS 리드선은 빼고)', 27, 'start', bold=True)
t(40, 78, '간소화판 v2.2 브레드보드의 왼쪽 1~28열 확대. 흐린 부품은 이미 꽂혀 있는 것, 진한 선이 이번에 새로 꽂는 것.', 15, 'start', c='#555')

# ---------------- 확대한 브레드보드 (1~28열)
P = 31; X0 = 250; C1 = 28
def cx(c): return X0 + (c - 1) * P
DY = 90
ROW = {k: v + DY for k, v in {'a': 420, 'b': 460, 'c': 500, 'd': 540, 'e': 580, 'f': 650, 'g': 690, 'h': 730, 'i': 770, 'j': 810}.items()}
RT, RB = 330 + DY, 365 + DY                                    # 위 + 레일, 위 − 레일
RAILC = [c for c in range(1, C1 + 1) if (c - 1) % 6 != 0]
a(f'<rect x="{X0-40}" y="{290+DY}" width="{cx(C1)-X0+80}" height="560" rx="14" fill="#f7f5ef" stroke="#cfc9bb" stroke-width="2" filter="url(#sh)"/>')
a(f'<rect x="{X0-30}" y="{605+DY}" width="{cx(C1)-X0+60}" height="18" rx="4" fill="#dcd6c8"/>')
a(f'<line x1="{X0-28}" y1="{RT-17}" x2="{cx(C1)+28}" y2="{RT-17}" stroke="{RED}" stroke-width="3"/>')
a(f'<line x1="{X0-28}" y1="{RB+17}" x2="{cx(C1)+28}" y2="{RB+17}" stroke="#2f6fd6" stroke-width="3"/>')
t(X0 - 22, RT + 5, '+', 18, c=RED, bold=True); t(X0 - 22, RB + 6, '−', 18, c='#2f6fd6', bold=True)
# TENS 구역 (위쪽 a~e 17~27열)
a(f'<rect x="{cx(17)-14}" y="{ROW["a"]-20}" width="{cx(27)-cx(17)+28}" height="{ROW["e"]-ROW["a"]+40}" rx="8" fill="#ff8a3d1f" stroke="{ORG}" stroke-width="2" stroke-dasharray="6,4"/>')

def hole(x, y): a(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" rx="2" fill="#3b3b3b" stroke="#9b9586"/>')
for c in range(1, C1 + 1):
    for y in ROW.values(): hole(cx(c), y)
    if c in RAILC: hole(cx(c), RT); hole(cx(c), RB)
    if c in (1, 3, 5, 10, 15, 20, 21, 25, 26):
        t(cx(c), (402 if c not in (20, 21, 25, 26) else 840) + DY, str(c), 11, c='#8a8473', bold=c in (3, 5, 21, 26))
for r, y in ROW.items(): t(X0 - 26, y + 4, r, 12, c='#8a8473')

# 이미 꽂힌 부품 (흐리게)
g = '<g opacity="0.33">'
a(g)
a(f'<path d="M{cx(2)},{RT} L{cx(2)},{RT-40} L40,{RT-40}" fill="none" stroke="{RED}" stroke-width="6"/><path d="M{cx(4)},{RB} L{cx(4)},{RB+0} L{cx(4)},{RT-26} L40,{RT-26}" fill="none" stroke="{BLK}" stroke-width="6"/>')
for c0, w in ((10, 4),):
    a(f'<rect x="{cx(c0)-12}" y="{ROW["e"]+6}" width="{(w-1)*P+24}" height="{ROW["f"]-ROW["e"]-12}" rx="3" fill="#1c1c1c"/>')
for c0, nm in ((17, 'LA'), (20, '게이팅'), (26, 'LB')):
    a(f'<rect x="{cx(c0)-12}" y="{ROW["e"]+6}" width="{P+24}" height="{ROW["f"]-ROW["e"]-12}" rx="3" fill="#1c1c1c"/>')
for c1, c2 in ((17, 20), (23, 26)):
    a(f'<line x1="{cx(c1)}" y1="{ROW["b"]}" x2="{cx(c2)}" y2="{ROW["b"]}" stroke="#999" stroke-width="3"/><rect x="{(cx(c1)+cx(c2))/2-20}" y="{ROW["b"]-8}" width="40" height="16" rx="7" fill="#8ec2e6" stroke="#4f7fa3"/>')
for (c1, r1), (c2, r2) in (((18, 'c'), (20, 'c')), ((17, 'a'), (23, 'a')), ((23, 'c'), (27, 'c'))):
    a(f'<line x1="{cx(c1)}" y1="{ROW[r1]}" x2="{cx(c2)}" y2="{ROW[r2]}" stroke="{ORG}" stroke-width="5" stroke-linecap="round"/>')
for (c1, r1), (c2, r2) in (((16, 'h'), (20, 'h')), ((23, 'h'), (21, 'h'))):
    a(f'<line x1="{cx(c1)}" y1="{ROW[r1]}" x2="{cx(c2)}" y2="{ROW[r2]}" stroke="#8e44ad" stroke-width="5" stroke-linecap="round"/>')
a('</g>')
t(cx(11.5), ROW['e'] + 39, '555', 12, c='#444', bold=True)
for c0, nm in ((17, 'LA'), (20, '게이팅'), (26, 'LB')):
    t(cx(c0) + P / 2, ROW['e'] + 39, nm, 11, c='#7a3d0a', bold=True)
tag(40, RT - 52, '우노 5V · GND (이미 꽂혀 있음)', 11.5, '#888', 'start')
tag((cx(17) + cx(27)) / 2, ROW['d'] + 5, '주황 점선 = TENS 구역', 12, '#c4560f')
t((cx(1) + cx(C1)) / 2, 880 + DY, '아래쪽 f~j와 나머지 부품은 그대로 둔다', 13, c='#7d5a8c', bold=True)

# ---------------- 새로 꽂는 선
xp, xm, x21, x26 = cx(3), cx(5), cx(21), cx(26)
YR, YB = 215, 300                                    # 공중 부품 높이, 검정 선 높이
RX1, RX2, LX = 420, 540, 740                          # 330Ω 양 끝, LED 중심
# 검정: 위 − 레일 5열 → a26
wire(f'M{xm},{RB} L{xm},{YB} L{x26},{YB} L{x26},{ROW["a"]}', BLK)
# 빨강: 위 + 레일 3열 → 330Ω → LED → a21
wire(f'M{xp},{RT} L{xp},{YR} L{RX1},{YR}', RED)
wire(f'M{RX2},{YR} L{LX-34},{YR}', RED)
wire(f'M{LX+34},{YR} L{x21},{YR} L{x21},{ROW["a"]}', '#e67e22')
for x, y in ((xp, RT), (xm, RB), (x21, ROW['a']), (x26, ROW['a'])): pin(x, y)
ring(xp, RT, RED); ring(xm, RB, '#2f6fd6'); ring(x21, ROW['a'], '#c4560f'); ring(x26, ROW['a'], '#c4560f')
# 330Ω
a(f'<line x1="{RX1}" y1="{YR}" x2="{RX2}" y2="{YR}" stroke="#a9a9a9" stroke-width="3.5"/>')
a(f'<rect x="{(RX1+RX2)/2-36}" y="{YR-13}" width="72" height="26" rx="12" fill="#8ec2e6" stroke="#4f7fa3" stroke-width="1.6"/>')
for k, col in enumerate(('#f08a24', '#f08a24', '#111', '#111', '#7b4a1e')):
    a(f'<rect x="{(RX1+RX2)/2-27+k*11}" y="{YR-13}" width="4" height="26" fill="{col}"/>')
tag((RX1 + RX2) / 2, YR - 26, '330Ω', 14, '#12324a')
# LED
a(f'<line x1="{LX-34}" y1="{YR}" x2="{LX-14}" y2="{YR}" stroke="#aaa" stroke-width="3"/><line x1="{LX+14}" y1="{YR}" x2="{LX+34}" y2="{YR}" stroke="#aaa" stroke-width="3"/>')
a(f'<circle cx="{LX}" cy="{YR}" r="21" fill="#ff5a4a" stroke="#a11" stroke-width="2.5" filter="url(#sh)"/><circle cx="{LX-7}" cy="{YR-7}" r="6" fill="#ffd0c8"/>')
a(f'<path d="M{LX-9},{YR-10} L{LX-9},{YR+10} L{LX+7},{YR} Z" fill="#fff" opacity="0.85"/><line x1="{LX+8}" y1="{YR-10}" x2="{LX+8}" y2="{YR+10}" stroke="#fff" stroke-width="3"/>')
tag(LX - 38, YR + 44, '긴 다리 (+)', 12, '#a11', 'end'); tag(LX + 38, YR + 44, '짧은 다리 (−)', 12, '#a11', 'start')
tag(LX, YR - 36, 'LED', 14, '#a11')
# 라벨
tag(xp + 22, RT - 30, '① 위 + 레일 3열 (5V)', 13.5, RED, 'start')
tag(xm + 22, RB + 5, '② 위 − 레일 5열 (GND)', 13.5, '#2f6fd6', 'start')
tag(x21 - 16, ROW['a'] - 26, '③ a21', 14, '#c4560f', 'end')
tag(x26 + 16, ROW['a'] - 26, '④ a26', 14, '#c4560f', 'start')
t(cx(15), YB - 12, '검정 점퍼: 위 − 레일 5열 → a26', 13, c='#222', bold=True)
t(x21 + 14, YR + 40, '주황: LED 짧은 다리 → a21', 13, 'start', c='#c4560f', bold=True)
tag(40, 128, '330Ω와 LED는 브레드보드 빈 구멍에 꽂지 않고, 보드 밖 공중에서 선끼리 잇는다 (꼬아 감기 + 테이프)', 13, '#555', 'start')

# TENS 리드선: 빼 둔다
TX, TY = cx(C1) + 70, 380
a(f'<rect x="{TX}" y="{TY}" width="170" height="120" rx="14" fill="#f7f7f5" stroke="#9a9a9a" stroke-width="2" filter="url(#sh)"/>')
t(TX + 85, TY + 40, 'TENS 7000', 15, bold=True); t(TX + 85, TY + 64, '전원 OFF', 13, c='#555')
wire(f'M{TX+60},{TY+120} L{TX+60},{TY+200}', RED, 6)
a(f'<rect x="{TX+49}" y="{TY+200}" width="22" height="22" rx="3" fill="#c33"/>')
for d in ((-1, -1), (-1, 1)):
    pass
a(f'<line x1="{TX+32}" y1="{TY+183}" x2="{TX+88}" y2="{TY+239}" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/><line x1="{TX+88}" y1="{TY+183}" x2="{TX+32}" y2="{TY+239}" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/>')
tag(TX + 85, TY + 278, '리드 A를 a21에서 뺀다', 13.5, '#c0392b')
t(TX + 85, TY + 302, '(전원만 끄지 말고 선을 뺀다)', 12, c='#c0392b')

# ---------------- 오른쪽: 시험과 기대 결과
PX, PY, PW = 1380, 360, 420
a(f'<rect x="{PX}" y="{PY}" width="{PW}" height="450" rx="12" fill="#fff" stroke="#bdb6a6" stroke-width="1.5"/>')
t(PX + 20, PY + 32, '시험 (COM17)', 17, 'start', bold=True)
rows = [('1. ssr_blink.py COM17 1', '2초 켜짐 · 2초 꺼짐 반복', True),
        ('2. ladder_test.py COM17 1', '단계가 내려갈수록 어두워짐', True),
        ('3. 1번이 켜진 순간 D9 선을 a3에서 뽑기', '바로 꺼짐 (하드웨어 차단)', True)]
y = PY + 66
for cmd, exp, b in rows:
    t(PX + 22, y, cmd, 14, 'start', c='#1f4f9e', bold=True); t(PX + 40, y + 22, '→ ' + exp, 13.5, 'start', c='#333'); y += 58
t(PX + 20, y + 6, '강도 단계별 LED 전류 (대략)', 15, 'start', bold=True)
y += 34
for lv, ma, look, w in (('3', '9mA', '밝음', 1.0), ('2', '4mA', '조금 어두움', 0.45), ('1', '2mA', '더 어두움', 0.25), ('0', '1.7mA', '희미하지만 보임', 0.19)):
    a(f'<circle cx="{PX+40}" cy="{y-5}" r="10" fill="#ff5a4a" opacity="{0.12 + 0.88*w}" stroke="#a11"/>')
    t(PX + 62, y, f'강도 {lv}', 13.5, 'start', bold=True); t(PX + 140, y, ma, 13.5, 'start', c='#555'); t(PX + 220, y, look, 13.5, 'start', c='#333')
    y += 30
t(PX + 20, y + 10, '사다리를 아직 안 꽂았으면', 12.5, 'start', c='#555'); t(PX + 20, y + 30, 'a26 대신 a20에 꽂는다 (게이팅만 시험)', 12.5, 'start', c='#555')

# ---------------- 아래: 끝나면
QX, QY = 40, 1000
a(f'<rect x="{QX}" y="{QY}" width="{W-80}" height="130" rx="12" fill="#fff4f2" stroke="#c0392b" stroke-width="2"/>')
t(QX + 22, QY + 34, '끝나면 TENS를 다시 꽂기 전에 반드시', 17, 'start', c='#c0392b', bold=True)
for i, s in enumerate(['☐  a21, a26에 꽂은 점퍼선 2개를 뺐다',
                       '☐  위 + 레일 3열, 위 − 레일 5열에 꽂은 선을 뺐다',
                       '☐  330Ω과 LED를 치웠다  →  그다음에 리드 A를 a21에 꽂는다']):
    t(QX + 40 + (i % 2) * 0, QY + 66 + i * 24, s, 15, 'start', c='#333', bold=(i == 2))
t(W - 70, QY + 66, '우노 선이 TENS 구멍에 남은 채로 TENS를 연결하면', 13.5, 'end', c='#c0392b', bold=True)
t(W - 70, QY + 90, 'PC와 몸이 전기적으로 이어진다', 13.5, 'end', c='#c0392b', bold=True)
a('</svg>')
io.open(os.path.join(HERE, '..', 'docs', 'led_test_uno.svg'), 'w', encoding='utf-8').write('\n'.join(o))
print('ok')
