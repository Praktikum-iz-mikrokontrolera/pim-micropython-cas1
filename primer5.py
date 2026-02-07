from machine import Pin
from pyb import Timer
import time

#Na priljucku PA11, dostupan je izlaz sa kanala 4 tajmera 1
#Podesimo tajmer na 4kHz
#Izmerena fekvencija na izlazu prikljucka je priblizno 4kHz
timer = Timer(1, freq=4000)
#Podesimo kanal 4 da radi kao izlaz impulsno sirinske modulacije sa 50% ispunjenosti periode
timer.channel(4, Timer.PWM, pulse_width_percent=50)
#Podesimo prikljucak PA11 da se na njemu pojavljuje signal sa prethodno podesenog kanala
zujalica = Pin("PA11", Pin.ALT, alt=Pin.AF1_TIM1)

#U glavnoj petlji moze da se izvrsava kod koji ne zavisi od izlaza tajmera
led2 = Pin("PB15", Pin.OUT)
while True:
    led2.value(True)
    time.sleep(1)
    led2.value(False)
    time.sleep(1)