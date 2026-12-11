"""게이팅 켬/끔 시험 (TENS 미연결 전용). ssr_blink.py와 같은 동작이지만
우노가 보내는 응답을 계속 읽어서 화면에 보여 준다 (아밍이 풀리면 바로 보인다).
사용: python gate_test.py COM11 1     (마지막 숫자: 1=CH1, 2=CH2, 3=둘 다)
"""
import sys, time, threading
import serial

port = sys.argv[1] if len(sys.argv) > 1 else 'COM11'
mask = int(sys.argv[2]) if len(sys.argv) > 2 else 1

def pkt(b):
    c = 0
    for ch in b: c ^= ord(ch)
    return f'${b}*{c:02X}\n'.encode()

ser = serial.Serial(port, 115200, timeout=0.05)
stop = False
state = {'s': '?', 'n': 0}
def reader():
    buf = b''
    while not stop:
        buf += ser.read(256)
        while b'\n' in buf:
            raw, buf = buf.split(b'\n', 1)
            line = raw.decode(errors='replace').strip()
            if line.startswith('$S,'):
                state['n'] += 1
                state['s'] = line.split('*')[0].split(',')[-1]     # 0 IDLE, 1 ARMED, 2 자극중, 9 FAULT
            elif line.startswith('$'):
                print('      우노 응답:', line)
threading.Thread(target=reader, daemon=True).start()

print('보드 리셋 대기...'); time.sleep(3.0)
ser.write(pkt('A,1')); time.sleep(0.4)
print(f'채널 마스크 {mask}. 상태 숫자: 1=아밍됨, 2=자극 중, 0=아밍 풀림, 9=FAULT')
try:
    for cycle in range(5):
        print(f'[{cycle+1}/5] 켬 (2초)  <- LED가 켜져야 함'); t0 = time.time()
        while time.time() - t0 < 2.0:
            ser.write(pkt(f'W,{mask}')); time.sleep(0.1)
        print(f'      켬 구간 끝의 상태 = {state["s"]}  (2여야 정상)')
        ser.write(pkt('W,0'))
        print(f'[{cycle+1}/5] 끔 (2초)  <- LED가 꺼져야 함'); t0 = time.time()
        while time.time() - t0 < 2.0:
            ser.write(pkt('H')); time.sleep(0.2)
        print(f'      끔 구간 끝의 상태 = {state["s"]}  (1이어야 정상)')
finally:
    ser.write(pkt('X')); time.sleep(0.3); stop = True; time.sleep(0.1); ser.close(); print('정지')
