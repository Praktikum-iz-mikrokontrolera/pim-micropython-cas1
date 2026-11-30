from machine import Pin
import time

PIN_ZELENA = "PA5"
PIN_PLAVA = "PB15"
PIN_TASTER = "PC13"
DEBOUNCE_MS  = 20
PERIODA_MS = 500

zelenaDioda = Pin(PIN_ZELENA, Pin.OUT, value=0)
plavaDioda = Pin(PIN_PLAVA, Pin.OUT, value=0)
taster = Pin(PIN_TASTER, Pin.IN)

flag = False

def prekidna_rutina(pin):
    global flag
    flag = True                     # samo najava dogadjaja

taster.irq(trigger=Pin.IRQ_FALLING, handler=prekidna_rutina)

poslednji_treptaj = time.ticks_ms()


while True:
    # 1) obrada pritiska - proverava se svake milisekunde, ne svakih 500
    if flag:
        time.sleep_ms(DEBOUNCE_MS)   # odskoci za to vreme ponovo postave flag...
        flag = False                # ...pa se brise TEK POSLE cekanja
        if taster.value() == 0:     # i dalje pritisnut -> pravi pritisak
            plavaDioda.value(not plavaDioda.value())

    # 2) treperenje bez blokiranja petlje
    if time.ticks_diff(time.ticks_ms(), poslednji_treptaj) >= PERIODA_MS:
        zelenaDioda.value(not zelenaDioda.value())
        poslednji_treptaj = time.ticks_add(poslednji_treptaj, PERIODA_MS)

    time.sleep_ms(1)