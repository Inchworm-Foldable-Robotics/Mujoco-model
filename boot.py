from machine import Pin, PWM
from time import sleep
import math

frequency = 50
range_low = 28
range_high = 122
period = .5

servoFoot1 = PWM(Pin(13),frequency)
servoWorm = PWM(Pin(12),frequency)
servoFoot2 = PWM(Pin(14),frequency)

def angle_to_pwm(angle):
    output_range = range_high-range_low
    input_range = 180-0
    output_pwm = (angle/input_range)*output_range+range_low
    if output_pwm<range_low:
        output_pwm=range_low
    if output_pwm>range_high:
        output_pwm=range_high
    return int(output_pwm)

import time

t0 = time.time_ns()
A = 180
f = 2
l=.25

servoFoot1.duty(angle_to_pwm(A-150)) # Foot 1 up 
#servoFoot1.duty(angle_to_pwm(A-80)) # Foot 1 down
time.sleep(.1)
servoFoot2.duty(angle_to_pwm(A-130)) # Foot 2 up
#servoFoot2.duty(angle_to_pwm(A-180)) # Foot 2 down
time.sleep(.1)
#servoWorm.duty(angle_to_pwm(A-30)) # Worm extended
servoWorm.duty(angle_to_pwm(A-180)) # Worm retracted
time.sleep(.5)

while True:
    servoFoot2.duty(angle_to_pwm(A-180)) 
    print("Foot2 Down")
    time.sleep(period/4)
    servoWorm.duty(angle_to_pwm(A-30))
    print("Worm Extend")
    time.sleep(period/4)
    servoFoot2.duty(angle_to_pwm(A-130))
    print("Foot2 Up")
    time.sleep(.001)
    servoFoot1.duty(angle_to_pwm(A-80))
    print("Foot1 Down")
    time.sleep(period/4)
    servoWorm.duty(angle_to_pwm(A-180))
    print("Worm Retract")
    time.sleep(period/4)
    servoFoot1.duty(angle_to_pwm(A-150))
    print("Foot1 Up")
