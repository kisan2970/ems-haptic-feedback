"""LED를 탐침으로 써서 강도 사다리 경로의 끊긴 곳을 찾는 그림 (간소화판 v2.2, CH1).
출력: docs/ladder_probe.svg  (PNG는 브라우저로 렌더)
"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1760, 1060
F = 'font-family="Malgun Gothic, Apple SD Gothic Neo, WenQuanYi Zen Hei, sans-serif"'
o = []
def a(s): o.append(s)
def t(x, y, s, size=14, anchor='middle', c='#222', bold=False):
    w = 'font-weight="700"' if bold else ''
    a(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}" {F} {w}>{s}</text>')
def tag(x, y, s, size=13, c='#222', anchor='middle', fill='#fffdf5'):
    w = sum(1.0 if ord(ch) > 0x2e80 else 0.58 for ch in s) * size + 16
    x0 = x - w / 2 if anchor == 'middle' else x - 8 if anchor == 'start' else x - w + 8
    a(f'<rect x="{x0}" y="{y-size-4}" width="{w}" height="{size+11}" rx="6" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')
    t(x, y, s, size, anchor, c, True)

ORG, BLUE, BLK, RED = '#ee7a1d', '#1f5fd6', '#222', '#d62728'
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('<defs><filter id="sh" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-opacity="0.25"/></filter>'
  '<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#c4560f"/></marker></defs>')
a(f'<rect width="{W}" height="{H}" fill="#e9e6df"/>')
t(40, 48, '사다리 경로에서 끊긴 곳 찾기 — LED를 탐침으로 쓴다', 27, 'start', bold=True)
t(40, 78, 'a20↔a21 점퍼는 빼고, 파란 선(LED 짧은 다리 쪽)을 ① → ② → ③ → ④ 순서로 옮겨 꽂는다. 켜지는 곳과 안 켜지는 곳 사이가 끊긴 곳.', 15, 'start', c='#555')

# ---------------- 확대한 위쪽 절반 (16~28열)
P = 62; X0 = 150; C0, C1 = 16, 28
def cx(c): return X0 + (c - C0) * P
ROW = {'a': 330, 'b': 400, 'c': 470, 'd': 540, 'e': 610}
a(f'<rect x="{X0-60}" y="250" width="{cx(C1)-X0+120}" height="440" rx="14" fill="#f7f5ef" stroke="#cfc9bb" stroke-width="2" filter="url(#sh)"/>')
a(f'<rect x="{X0-50}" y="650" width="{cx(C1)-X0+100}" height="22" rx="4" fill="#dcd6c8"/>')
t(cx(23), 666, '가운데 홈 (아래쪽 f~j는 생략)', 12, c='#8a8473')
# 같은 세로줄(전기적으로 연결) 표시
for c in (17, 20, 21, 23, 26):
    a(f'<rect x="{cx(c)-20}" y="{ROW["a"]-24}" width="40" height="{ROW["e"]-ROW["a"]+48}" rx="10" fill="#ff8a3d18" stroke="#ff8a3d88" stroke-width="1.5" stroke-dasharray="5,4"/>')
for c in range(C0, C1 + 1):
    for r, y in ROW.items():
        a(f'<rect x="{cx(c)-7}" y="{y-7}" width="14" height="14" rx="3" fill="#3b3b3b" stroke="#9b9586"/>')
    t(cx(c), 282, str(c), 15, c='#c4560f' if c in (17, 20, 21, 23, 26) else '#8a8473', bold=c in (17, 20, 21, 23, 26))
for r, y in ROW.items(): t(X0 - 38, y + 5, r, 15, c='#8a8473', bold=True)
# 칩 (e줄에 다리)
for c0, nm in ((17, 'LA'), (20, '게이팅'), (26, 'LB')):
    xl, xr = cx(c0) - 22, cx(c0 + 1) + 22
    a(f'<rect x="{xl}" y="{ROW["e"]+8}" width="{xr-xl}" height="70" rx="5" fill="#1c1c1c" filter="url(#sh)"/>')
    t((xl + xr) / 2, ROW['e'] + 50, nm, 14, c='#ffb070', bold=True)
    for c in (c0, c0 + 1): a(f'<rect x="{cx(c)-6}" y="{ROW["e"]-6}" width="12" height="18" fill="#ccc" stroke="#555"/>')
def res(c1, c2, r, val, col='#8ec2e6'):
    x1, x2, y = cx(c1), cx(c2), ROW[r]
    a(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#999" stroke-width="4"/>')
    a(f'<rect x="{(x1+x2)/2-40}" y="{y-14}" width="80" height="28" rx="12" fill="{col}" stroke="#4f7fa3" stroke-width="2"/>')
    t((x1 + x2) / 2, y + 6, val, 14, c='#12324a', bold=True)
    for x in (x1, x2): a(f'<circle cx="{x}" cy="{y}" r="7" fill="#d9d9d9" stroke="#555" stroke-width="1.5"/>')
def jump(c1, r1, c2, r2, col, lab=None):
    x1, y1, x2, y2 = cx(c1), ROW[r1], cx(c2), ROW[r2]
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#00000045" stroke-width="12" stroke-linecap="round"/>')
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')
    for x, y in ((x1, y1), (x2, y2)): a(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" rx="2" fill="#ccc" stroke="#555"/>')
res(17, 20, 'b', '470Ω R1')
res(23, 26, 'b', '1kΩ R2')
jump(18, 'c', 20, 'c', '#333')
jump(23, 'c', 27, 'c', '#1d8a6a')
jump(17, 'a', 23, 'a', '#f4f4f4')
tag((cx(17) + cx(23)) / 2, ROW['a'] - 22, '흰 점퍼 a17↔a23: 끊김 없는 한 가닥', 13, '#b02a1f')
# a26 갈색 → GND
a(f'<path d="M{cx(26)},{ROW["a"]} L{cx(26)},230 L{cx(26)+40},210" fill="none" stroke="#7b4a1e" stroke-width="8" stroke-linecap="round"/>')
tag(cx(26) + 50, 205, '갈색 선 → GND (− 레일)', 13, '#7b4a1e', 'start')
a(f'<rect x="{cx(26)-6}" y="{ROW["a"]-6}" width="12" height="12" rx="2" fill="#ccc" stroke="#555"/>')

# 전류 경로 화살표 (주황)
path = [(cx(21), ROW['d'] + 30), (cx(20), ROW['d'] + 30), (cx(20), ROW['b'] + 26), (cx(17), ROW['b'] + 26), (cx(17), ROW['a'] + 26), (cx(23), ROW['a'] + 26), (cx(23), ROW['b'] + 26), (cx(26), ROW['b'] + 26), (cx(26) + 22, ROW['b'] + 26), (cx(26) + 22, ROW['d'] + 30)]
d = 'M' + ' L'.join(f'{x},{y}' for x, y in path)
a(f'<path d="{d}" fill="none" stroke="#c4560f" stroke-width="3" stroke-dasharray="9,6" marker-end="url(#ar)" opacity="0.85"/>')
tag((X0 + cx(C1)) / 2 + 60, 728, '주황 점선 = 원래 전류 길: a21 → 게이팅 → 20열 → R1 → 17열 → 흰 점퍼 → 23열 → R2 → 26열 → GND', 13, '#c4560f')

# 탐침 위치 ①~④
probes = [(26, 'd', '①'), (23, 'd', '②'), (17, 'd', '③'), (20, 'd', '④')]
for c, r, n in probes:
    x, y = cx(c), ROW[r]
    a(f'<circle cx="{x}" cy="{y}" r="20" fill="none" stroke="{BLUE}" stroke-width="4"/>')
    a(f'<circle cx="{x+26}" cy="{y-24}" r="15" fill="{BLUE}"/>')
    t(x + 26, y - 18, n, 15, c='#fff', bold=True)
# 파란 선 (예: ③ 위치에 꽂힌 모습)
a(f'<path d="M{cx(17)},{ROW["d"]} C{cx(17)},{ROW["d"]+180} {X0-140},{ROW["d"]+160} {X0-170},{ROW["d"]+260}" fill="none" stroke="#00000040" stroke-width="11" stroke-linecap="round"/>')
a(f'<path d="M{cx(17)},{ROW["d"]} C{cx(17)},{ROW["d"]+180} {X0-140},{ROW["d"]+160} {X0-170},{ROW["d"]+260}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>')
a(f'<rect x="{cx(17)-7}" y="{ROW["d"]-7}" width="14" height="14" rx="2" fill="#ccc" stroke="#555"/>')
tag(X0 - 120, ROW['d'] + 290, '파란 선 = LED 짧은 다리 쪽 (예: ③ 위치)', 13, BLUE, 'start')
t(X0 - 112, ROW['d'] + 316, '5V → 330Ω → LED 긴 다리 쪽은 그대로', 12.5, 'start', c='#555')

# ---------------- 오른쪽 표
PX, PY, PW = cx(C1) + 110, 120, W - (cx(C1) + 110) - 30
a(f'<rect x="{PX}" y="{PY}" width="{PW}" height="600" rx="12" fill="#fff" stroke="#bdb6a6" stroke-width="1.5"/>')
t(PX + 20, PY + 34, '파란 선을 옮겨 꽂는 순서', 17, 'start', bold=True)
rows = [('①', 'd26', '갈색 선 → GND', 'a26의 갈색 선이 GND에 안 이어짐'),
        ('②', 'd23', 'R2 1kΩ → ①', 'R2 다리가 b23 · b26에 덜 들어감'),
        ('③', 'd17', '흰 점퍼 → ②', '흰 점퍼 a17↔a23 (가장 의심)'),
        ('④', 'd20', 'R1 470Ω → ③', 'R1 다리가 b17 · b20에 덜 들어감')]
y = PY + 76
for n, h, via, bad in rows:
    a(f'<circle cx="{PX+34}" cy="{y-5}" r="15" fill="{BLUE}"/>'); t(PX + 34, y + 1, n, 15, c='#fff', bold=True)
    t(PX + 62, y, f'{h} 에 꽂기', 15, 'start', bold=True); t(PX + 170, y, f'({via})', 13.5, 'start', c='#555')
    t(PX + 62, y + 26, '안 켜지면 →', 13.5, 'start', c='#555'); t(PX + 150, y + 26, bad, 13.5, 'start', c='#b02a1f', bold=True)
    y += 74
t(PX + 20, y + 6, '같은 세로줄 a~e는 한 점이라 a, c, d 아무 구멍이나 된다.', 13, 'start', c='#555')
t(PX + 20, y + 30, '뒤로 갈수록 저항이 늘어 조금씩 어두워지는 건 정상.', 13, 'start', c='#555')
t(PX + 20, y + 54, '밝은 곳에서는 손으로 그늘을 만들어 본다 (약 1.7mA까지 내려감).', 13, 'start', c='#555')
t(PX + 20, y + 92, '고치는 법', 15, 'start', bold=True)
for i, s in enumerate(['흰 점퍼: 두 가닥을 꼬아 이은 것이면 빼고,', '         a17 ↔ a23을 점퍼선 한 가닥으로 다시 잇는다', '저항: 다리를 끝까지 눌러 꽂는다 (b줄 정확히)', '갈색 선: − 레일 쪽 끝이 빠지지 않았는지']):
    t(PX + 20, y + 120 + i * 24, s, 13.5, 'start', c='#333')

# ---------------- 아래: 끝나면
QX, QY = 40, 930
a(f'<rect x="{QX}" y="{QY}" width="{W-80}" height="100" rx="12" fill="#fff4f2" stroke="#c0392b" stroke-width="2"/>')
t(QX + 22, QY + 34, '찾아서 고친 뒤', 16, 'start', c='#c0392b', bold=True)
t(QX + 22, QY + 62, '파란 선을 다시 a21에 꽂고 python tools\\ssr_blink.py COM18 1 → 2초 켜짐 · 2초 꺼짐이면 통과. 다음은 ladder_test.py COM18 1', 14, 'start', c='#333')
t(QX + 22, QY + 86, 'a20↔a21을 이어 본 점퍼가 남아 있지 않은지 꼭 확인 (남아 있으면 게이팅이 없는 상태)', 14, 'start', c='#c0392b', bold=True)
a('</svg>')
io.open(os.path.join(HERE, '..', 'docs', 'ladder_probe.svg'), 'w', encoding='utf-8').write('\n'.join(o))
print('ok')
