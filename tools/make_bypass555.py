"""555를 건너뛰는 임시 시험: 게이팅용 330Ω의 g12 다리를 아래 + 레일로 옮기는 그림 (간소화판, CH1).
출력: docs/bypass555_test.svg  (PNG는 브라우저로 렌더)
"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1780, 900
F = 'font-family="Malgun Gothic, Apple SD Gothic Neo, WenQuanYi Zen Hei, sans-serif"'
o = []
def a(s): o.append(s)
def t(x, y, s, size=14, anchor='middle', c='#222', bold=False):
    w = 'font-weight="700"' if bold else ''
    a(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}" {F} {w}>{s}</text>')
def tag(x, y, s, size=13, c='#222', anchor='middle'):
    w = sum(1.0 if ord(ch) > 0x2e80 else 0.58 for ch in s) * size + 16
    x0 = x - w / 2 if anchor == 'middle' else x - 8 if anchor == 'start' else x - w + 8
    a(f'<rect x="{x0}" y="{y-size-4}" width="{w}" height="{size+11}" rx="6" fill="#fffdf5" stroke="{c}" stroke-width="1.5"/>')
    t(x, y, s, size, anchor, c, True)

RED, BLUE = '#d62728', '#2f6fd6'
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-opacity="0.25"/></filter>'
  '<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#1d8348"/></marker></defs>')
a(f'<rect width="{W}" height="{H}" fill="#e9e6df"/>')
t(40, 48, '555 건너뛰기 시험 — 330Ω 다리 하나를 g12에서 아래 + 레일 12열로 옮긴다 (임시)', 26, 'start', bold=True)
t(40, 78, '브레드보드 아래쪽 절반(f~j)과 맨 아래 레일 두 줄을 확대한 그림. CH1 기준. 시험이 끝나면 반드시 g12로 되돌린다.', 15, 'start', c='#555')

def panel(ox, title, moved):
    P = 50; C0, C1 = 9, 21
    def cx(c): return ox + (c - C0) * P
    ROW = {'f': 230, 'g': 280, 'h': 330, 'i': 380, 'j': 430}
    BM, BP = 495, 540                                   # 아래 − 레일, 아래 + 레일
    a(f'<rect x="{ox-50}" y="150" width="{cx(C1)-ox+100}" height="430" rx="14" fill="#f7f5ef" stroke="#cfc9bb" stroke-width="2" filter="url(#sh)"/>')
    a(f'<rect x="{ox-40}" y="160" width="{cx(C1)-ox+80}" height="22" rx="4" fill="#dcd6c8"/>')
    t((ox + cx(C1)) / 2, 176, '가운데 홈 (위쪽 a~e는 생략)', 12, c='#8a8473')
    a(f'<line x1="{ox-40}" y1="{BM-22}" x2="{cx(C1)+40}" y2="{BM-22}" stroke="{BLUE}" stroke-width="3"/>')
    a(f'<line x1="{ox-40}" y1="{BP+22}" x2="{cx(C1)+40}" y2="{BP+22}" stroke="{RED}" stroke-width="3"/>')
    t(ox - 32, BM + 6, '−', 20, c=BLUE, bold=True); t(ox - 32, BP + 6, '+', 20, c=RED, bold=True)
    t(cx(C1) + 30, BM + 5, 'GND', 12, 'start', c=BLUE, bold=True); t(cx(C1) + 30, BP + 5, '5V', 12, 'start', c=RED, bold=True)
    for c in range(C0, C1 + 1):
        for y in ROW.values(): a(f'<rect x="{cx(c)-6}" y="{y-6}" width="12" height="12" rx="2" fill="#3b3b3b" stroke="#9b9586"/>')
        if (c - 1) % 6 != 0:
            for y in (BM, BP): a(f'<rect x="{cx(c)-6}" y="{y-6}" width="12" height="12" rx="2" fill="#3b3b3b" stroke="#9b9586"/>')
        t(cx(c), 462, str(c), 13, c='#c4560f' if c in (12, 16, 20) else '#8a8473', bold=c in (12, 16, 20))
    for r, y in ROW.items(): t(ox - 32, y + 5, r, 14, c='#8a8473', bold=True)
    tag((ox + cx(C1)) / 2, 132, title, 16, '#1d8348' if moved else '#333')
    # 555 (아래쪽 다리 f10~f13)
    a(f'<rect x="{cx(10)-20}" y="186" width="{3*P+40}" height="36" rx="4" fill="#1c1c1c"/>')
    t(cx(11.5), 210, 'TLC555 (10~13열)', 13, c='#eee', bold=True)
    for c, n in ((10, '1'), (11, '2'), (12, '3'), (13, '4')):
        a(f'<rect x="{cx(c)-5}" y="{ROW["f"]-8}" width="10" height="14" fill="#ccc" stroke="#555"/>')
    t(cx(12), ROW['f'] + 2, '', 1)
    tag(cx(12) - 4, ROW['f'] - 34 + 0, '3번 = 출력', 11, '#555') if False else None
    # 게이팅 AQY (아래쪽 다리 f20, f21)
    a(f'<rect x="{cx(20)-20}" y="186" width="{P+40}" height="36" rx="4" fill="#1c1c1c"/>')
    t(cx(20.5), 210, '게이팅 (20·21열)', 11, c='#ffb070', bold=True)
    for c in (20, 21): a(f'<rect x="{cx(c)-5}" y="{ROW["f"]-8}" width="10" height="14" fill="#ccc" stroke="#555"/>')
    # 보라 점퍼 h16 ↔ h20
    a(f'<line x1="{cx(16)}" y1="{ROW["h"]}" x2="{cx(20)}" y2="{ROW["h"]}" stroke="#8e44ad" stroke-width="8" stroke-linecap="round"/>')
    for c in (16, 20): a(f'<rect x="{cx(c)-6}" y="{ROW["h"]-6}" width="12" height="12" rx="2" fill="#ccc" stroke="#555"/>')
    # 330Ω
    x2, y2 = cx(16), ROW['g']
    x1, y1 = (cx(12), BP) if moved else (cx(12), ROW['g'])
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#999" stroke-width="4"/>')
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    import math
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a(f'<g transform="translate({mx},{my}) rotate({ang})"><rect x="-38" y="-13" width="76" height="26" rx="11" fill="#8ec2e6" stroke="#4f7fa3" stroke-width="2"/>'
      + ''.join(f'<rect x="{-28+k*11}" y="-13" width="4" height="26" fill="{col}"/>' for k, col in enumerate(('#f08a24', '#f08a24', '#111', '#111', '#7b4a1e'))) + '</g>')
    for x, y in ((x1, y1), (x2, y2)): a(f'<circle cx="{x}" cy="{y}" r="8" fill="#d9d9d9" stroke="#555" stroke-width="1.6"/>')
    tag(mx + (60 if moved else 0), my - (6 if moved else 28), '330Ω', 13, '#12324a')
    if moved:
        a(f'<circle cx="{cx(12)}" cy="{BP}" r="17" fill="none" stroke="#1d8348" stroke-width="4"/>')
        a(f'<circle cx="{cx(12)}" cy="{ROW["g"]}" r="15" fill="none" stroke="#999" stroke-width="3" stroke-dasharray="5,4"/>')
        a(f'<path d="M{cx(12)-24},{ROW["g"]+10} C{cx(12)-70},{ROW["g"]+120} {cx(12)-70},{BP-60} {cx(12)-24},{BP-6}" fill="none" stroke="#1d8348" stroke-width="4" marker-end="url(#ar)"/>')
        tag(cx(12) - 70, ROW['g'] + 120, '다리를 옮긴다', 13, '#1d8348', 'end')
        tag(cx(12), BP + 52, '아래 + 레일 12열 (5V)', 13.5, RED)
        tag(cx(12) + 30, ROW['g'] - 2, 'g12 비움', 12, '#777', 'start')
    else:
        a(f'<circle cx="{cx(12)}" cy="{ROW["g"]}" r="17" fill="none" stroke="#c4560f" stroke-width="4"/>')
        tag(cx(12), ROW['g'] + 46, 'g12 (555 3번 출력 줄)', 13, '#c4560f')
    tag(cx(16), ROW['i'] + 4, 'g16 쪽 다리는 그대로', 12, '#555') if moved else None
    t(cx(10), ROW['j'] + 4, '', 1)
    return cx

panel(110, '① 지금 (원래 배선)', False)
panel(960, '② 시험할 때 (임시)', True)

# 설명
a(f'<rect x="40" y="620" width="{W-80}" height="255" rx="12" fill="#fff" stroke="#bdb6a6" stroke-width="1.5"/>')
t(60, 654, '무엇을 보는 시험인가', 17, 'start', bold=True)
for i, s in enumerate(['330Ω의 g12 쪽 다리는 555 출력에서 전기를 받는다. 이 다리를 5V 레일로 옮기면 555와 상관없이 게이팅 칩에 전기가 간다.',
                       '이 상태에서 ssr_blink.py COM18 1 → LED가 깜빡이면: 트랜지스터 쪽(D5, Q1)은 정상, 문제는 555 쪽 (타이밍 저항 470kΩ, D9, D4 선).',
                       '그래도 안 켜지면: D5 → g28 선, Q1 다리(C·B·E = f23·f24·f25), 보라 점퍼 h16↔h20 · h23↔h21, 게이팅 칩 방향을 확인.']):
    t(60, 690 + i * 30, s, 14.5, 'start', c='#333')
t(60, 790, '꼭 지킬 것', 16, 'start', c='#c0392b', bold=True)
t(60, 820, '· USB를 뽑고 다리를 옮긴다.  · 아래 + 레일 = 빨간 선과 + 표시가 있는 줄 (파란 − 줄이 아니다). 보드마다 안쪽·바깥쪽 순서가 다르니 색과 표시로 찾는다.', 14.5, 'start', c='#c0392b', bold=True)
t(60, 848, '· 시험이 끝나면 다리를 g12로 되돌린다. + 레일에 둔 채로 두면 555 하드웨어 차단이 없는 상태가 된다. 이 상태로 TENS를 연결하지 않는다.', 14.5, 'start', c='#c0392b', bold=True)
a('</svg>')
io.open(os.path.join(HERE, '..', 'docs', 'bypass555_test.svg'), 'w', encoding='utf-8').write('\n'.join(o))
print('ok')
