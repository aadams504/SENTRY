import machine
import time

flywheel = machine.PWM(machine.Pin(15))
flywheel.freq(20000)

while True:

    for duty in range(0, 65536, 2500):
        flywheel.duty_u16(duty)
        time.sleep(0.05)
    time.sleep(2)

    for duty in range(65535, -1, -2500):
        flywheel.duty_u16(duty)
        time.sleep(0.05)
    time.sleep(2)