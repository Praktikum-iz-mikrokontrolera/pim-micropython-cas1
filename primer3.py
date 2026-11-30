"""
Zadatak 4 - dvocifren broj na displeju (multipleksiranje)

Na displeju se prikazuje broj 42. Obe cifre dele iste linije segmenata,
pa se u glavnoj petlji naizmenicno ukljucuju, dovoljno brzo da oko vidi
obe istovremeno.

Koraci (isti kao na slajdu "Multipleksiranje korak po korak"):
  1. iskljuci obe cifre
  2. postavi segmente leve cifre
  3. ukljuci levu cifru i sacekaj
  4. iskljuci obe cifre
  5. postavi segmente desne cifre
  6. ukljuci desnu cifru i sacekaj

Potreban fajl na plocici: sedmoseg.py
"""

import time
import sedmoseg

BROJ = 42
VREME_CIFRE_MS = 500      # probati 50 ms - vidi se treperenje

displej = sedmoseg.Displej()

leva = BROJ // 10       # 4
desna = BROJ % 10       # 2

while True:
    displej.ugasi()                     # 1
    displej.postavi_segmente(leva)      # 2
    displej.ukljuci(sedmoseg.LEVA)      # 3
    time.sleep_ms(VREME_CIFRE_MS)

    displej.ugasi()                     # 4
    displej.postavi_segmente(desna)     # 5
    displej.ukljuci(sedmoseg.DESNA)     # 6
    time.sleep_ms(VREME_CIFRE_MS)
