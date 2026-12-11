"""짧은 반동($T) 시험. 2초 간격으로 5번 쏜다.
사용: python pulse_test.py COM11 2 120     (채널 1|2, 길이 ms 60~250)
"""
import sys, time, threading
import serial

port = sys.argv[1] if len(sys.argv) > 1 else 'COM11'
chn = int(sys.argv[2]) if len(sys.argv) > 2 else 1
dur = int(sys.argv[3]) if len(sys.argv) > 3 else 120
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
print(f'CH{chn}, {dur}ms 반동 5번')
try:
    for i in range(5):
        t0 = time.time()
        while time.time() - t0 < 2.0:
            ser.write(pkt('H')); time.sleep(0.2)
        print(f'[{i+1}/5] 탁!')
        ser.write(pkt(f'T,{chn},{dur},100,0'))
    time.sleep(0.6)
finally:
    ser.write(pkt('X')); time.sleep(0.3); stop = True; time.sleep(0.1); ser.close(); print('정지')
