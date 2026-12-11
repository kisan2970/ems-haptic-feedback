"""길게 유지($W) 시험. 원하는 초만큼 켰다가 3초 쉬기를 3번 반복.
사용: python hold_test.py COM11 2 3     (채널 마스크 1|2|3, 켜는 시간 초: 0.3~15)
"""
import sys, time, threading
import serial

port = sys.argv[1] if len(sys.argv) > 1 else 'COM11'
mask = int(sys.argv[2]) if len(sys.argv) > 2 else 1
sec = min(max(float(sys.argv[3]) if len(sys.argv) > 3 else 2.0, 0.3), 15.0)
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
print(f'마스크 {mask}, {sec}초 켬 x 3번')
try:
    for i in range(3):
        t0 = time.time()
        while time.time() - t0 < 3.0:
            ser.write(pkt('H')); time.sleep(0.2)
        print(f'[{i+1}/3] 켬 ({sec}초)'); t0 = time.time()
        while time.time() - t0 < sec:
            ser.write(pkt(f'W,{mask}')); time.sleep(0.1)
        ser.write(pkt('W,0')); print('      끔')
    time.sleep(0.5)
finally:
    ser.write(pkt('X')); time.sleep(0.3); stop = True; time.sleep(0.1); ser.close(); print('정지')
