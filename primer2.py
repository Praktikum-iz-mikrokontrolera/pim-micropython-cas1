"""
Zadatak 3 - jedna cifra na displeju

Na levoj poziciji displeja prikazuje se cifra 0..9. Svaki pritisak
plavog tastera (prekid) uvecava cifru za jedan; posle 9 ide 0.

Prekidna rutina samo menja cifru i postavlja zastavicu, a displej
se osvezava u glavnoj petlji.

Potreban fajl na plocici: sedmoseg.py
"""

from machine import Pin
import time
import sedmoseg

PIN_TASTER = "PC13"     # plavi taster na Nucleo plocici, pritisnut = 0
MIROVANJE_MS = 200
DEBOUNCE_MS = 20

displej = sedmoseg.Displej()
taster = Pin(PIN_TASTER, Pin.IN)

poslednji = time.ticks_add(time.ticks_ms(), -MIROVANJE_MS)

flag = False


def prekidna_rutina(pin):
    global flag
    flag = True                 # rutina samo registruje dogadjaj


taster.irq(trigger=Pin.IRQ_FALLING, handler=prekidna_rutina)

cifra = 0
displej.prikazi(sedmoseg.LEVA, cifra)

while True:
    if flag:
        time.sleep_ms(DEBOUNCE_MS)   # odskoci za to vreme ponovo postave flag...
        flag = False                # ...pa se brise tek posle cekanja
        if taster.value() == 0:     # i dalje pritisnut -> pravi pritisak
            cifra = (cifra + 1) % 10    # posle 9 ide 0
            displej.prikazi(sedmoseg.LEVA, cifra)
    time.sleep_ms(1)