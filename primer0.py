"""
Zadatak 1 - taster pali i gasi diodu (polling + debouncing)

Svakim pritiskom plavog tastera menja se stanje zelene diode na Nucleo
plocici. Taster se ocitava u glavnoj petlji.

Debouncing potvrdom: kada se otkrije opadajuca ivica (1 -> 0), program
saceka da se kontakt smiri i ponovo ocita taster. Pritisak se prihvata
samo ako je taster i dalje pritisnut.
"""

from machine import Pin
import time

PIN_LED = "PA5"         # zelena LED na Nucleo plocici
PIN_TASTER = "PC13"     # plavi taster na Nucleo plocici, pritisnut = 0
DEBOUNCE_MS = 5         # koliko se ceka da se kontakt smiri



led = Pin(PIN_LED, Pin.OUT, value=0)
taster = Pin(PIN_TASTER, Pin.IN)

prethodno = taster.value()

while True:
    trenutno = taster.value()

    if prethodno == 1 and trenutno == 0:        # opadajuca ivica
        time.sleep_ms(DEBOUNCE_MS)               # sacekaj da se kontakt smiri
        if taster.value() == 0:                 # i dalje pritisnut?
            led.value(not led.value())          # pravi pritisak
        trenutno = taster.value()

    prethodno = trenutno
    time.sleep_ms(1)
