from machine import Pin
import time

#Na tasteru zelimo da dodamo funkciju koja se izvrsava kada se taster pritisne
taster = Pin("PC13", Pin.IN)
led1 = Pin("PA11", Pin.OUT)

#Definisanje funkcije koja se pokrece kada dodje do prekida
def tasterPritisnut(argument1):
    print("Taster pritisnut")
    print(argument1)

taster.irq(tasterPritisnut, Pin.IRQ_FALLING)

#Kod u glavnoj funkciji se izvrsava nezavisno od prekida
while True:
    led1.value(True)
    time.sleep(1)
    led1.value(False)
    time.sleep(1)