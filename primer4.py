from machine import Pin
import time
zujalica = Pin("PA11", Pin.OUT)

#Izracunamo koliko dugo treba da bude ukljucen napon na izlazu tj. iskljucen da bi se generisao zvuk
#Ciljana frekvencija je 4kHz, posto je to rezonantna frekvencija zujalice
#Zbog nepreciznosti funkcija za kasnjenje, izmerena frekvencija je bliza 3,3kHz
#Da bi frekvencija bila preciznija, potrebno je da koristimo tajmere, sto je uradjeno u sledecem primeru
freq = 4000
period = 1/freq*1e6
wait_time = int(period/2)

while True:
    zujalica.value(True)
    time.sleep_us(wait_time)
    zujalica.value(False)
    time.sleep_us(wait_time)
    #U glavnoj petlji ne sme da bude dodatnih funkcija za cekanje, i trebalo bi teziti ka minimalnom broju instrukcija