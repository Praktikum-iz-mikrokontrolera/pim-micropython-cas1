"""
Zadatak 4 - dvocifren broj na displeju (multipleksiranje, bez drajvera)

Na displeju se prikazuje broj 42. Obe cifre dele iste linije segmenata
(a..g), pa u jednom trenutku moze svetleti samo jedna cifra. Glavna petlja
ih zato naizmenicno ukljucuje; ako je smena dovoljno brza (oko 5 ms po
cifri), oko zbog tromosti vida vidi obe cifre istovremeno.

Koraci (isti kao na slajdu "Multipleksiranje korak po korak"):
  1. iskljuci obe cifre
  2. postavi segmente leve cifre
  3. ukljuci levu cifru i sacekaj
  4. iskljuci obe cifre
  5. postavi segmente desne cifre
  6. ukljuci desnu cifru i sacekaj

Displej je sa ZAJEDNICKOM ANODOM:
  - segment svetli kada je na njegovom pinu logicka NULA
    (katoda LED segmenta se spusta na masu),
  - cifra je ukljucena kada je na njenom pinu logicka NULA
    (0 na bazi PNP tranzistora ga otvara, pa anoda cifre dobija napajanje).

Nije potreban nijedan dodatni fajl na plocici.
"""

from machine import Pin
import time

BROJ = 42               # dvocifreni broj koji se prikazuje (0..99)
VREME_CIFRE_MS = 500    # koliko dugo svetli svaka cifra:
                        #   500 ms - jasno se vidi smenjivanje cifara,
                        #    50 ms - vidi se treperenje,
                        #     5 ms - oko vidi obe cifre kao stalno upaljene

# Svaki segment je posebna promenljiva; linije su zajednicke za obe cifre.
# value=1 odmah pri kreiranju: kod zajednicke anode 1 znaci ugasen segment.
#
#      aaa
#     f   b
#     f   b
#      ggg
#     e   c
#     e   c
#      ddd
seg_a = Pin("PA10", Pin.OUT, value=1)   # gornji
seg_b = Pin("PA9",  Pin.OUT, value=1)   # gornji desni
seg_c = Pin("PA8",  Pin.OUT, value=1)   # donji desni
seg_d = Pin("PB10", Pin.OUT, value=1)   # donji
seg_e = Pin("PB5",  Pin.OUT, value=1)   # donji levi
seg_f = Pin("PB4",  Pin.OUT, value=1)   # gornji levi
seg_g = Pin("PB3",  Pin.OUT, value=1)   # srednji

# Pinovi za izbor cifre (baze PNP tranzistora).
# value=1: tranzistor zatvoren, obe cifre iskljucene na pocetku.
cifra_leva = Pin("PB6", Pin.OUT, value=1)
cifra_desna = Pin("PC7", Pin.OUT, value=1)


def postavi_segmente(cifra):
    """Postavlja linije a..g za zadatu cifru (0..9).
    Vrednosti na pinovima: 0 = segment svetli, 1 = segment ugasen.
    Ne ukljucuje nijednu cifru; to radi glavna petlja."""
    if cifra == 0:      # svetle a b c d e f, ugasen g
        seg_a.value(0)
        seg_b.value(0)
        seg_c.value(0)
        seg_d.value(0)
        seg_e.value(0)
        seg_f.value(0)
        seg_g.value(1)
    elif cifra == 1:    # svetle b c
        seg_a.value(1)
        seg_b.value(0)
        seg_c.value(0)
        seg_d.value(1)
        seg_e.value(1)
        seg_f.value(1)
        seg_g.value(1)
    elif cifra == 2:    # svetle a b d e g
        seg_a.value(0)
        seg_b.value(0)
        seg_c.value(1)
        seg_d.value(0)
        seg_e.value(0)
        seg_f.value(1)
        seg_g.value(0)
    elif cifra == 3:    # svetle a b c d g
        seg_a.value(0)
        seg_b.value(0)
        seg_c.value(0)
        seg_d.value(0)
        seg_e.value(1)
        seg_f.value(1)
        seg_g.value(0)
    elif cifra == 4:    # svetle b c f g
        seg_a.value(1)
        seg_b.value(0)
        seg_c.value(0)
        seg_d.value(1)
        seg_e.value(1)
        seg_f.value(0)
        seg_g.value(0)
    elif cifra == 5:    # svetle a c d f g
        seg_a.value(0)
        seg_b.value(1)
        seg_c.value(0)
        seg_d.value(0)
        seg_e.value(1)
        seg_f.value(0)
        seg_g.value(0)
    elif cifra == 6:    # svetle a c d e f g
        seg_a.value(0)
        seg_b.value(1)
        seg_c.value(0)
        seg_d.value(0)
        seg_e.value(0)
        seg_f.value(0)
        seg_g.value(0)
    elif cifra == 7:    # svetle a b c
        seg_a.value(0)
        seg_b.value(0)
        seg_c.value(0)
        seg_d.value(1)
        seg_e.value(1)
        seg_f.value(1)
        seg_g.value(1)
    elif cifra == 8:    # svetle svi segmenti
        seg_a.value(0)
        seg_b.value(0)
        seg_c.value(0)
        seg_d.value(0)
        seg_e.value(0)
        seg_f.value(0)
        seg_g.value(0)
    elif cifra == 9:    # svetle a b c d f g
        seg_a.value(0)
        seg_b.value(0)
        seg_c.value(0)
        seg_d.value(0)
        seg_e.value(1)
        seg_f.value(0)
        seg_g.value(0)


# Rastavljanje broja na cifre (racuna se samo jednom, pre petlje).
leva = BROJ // 10       # desetice: 42 // 10 = 4
desna = BROJ % 10       # jedinice: 42 % 10 = 2

while True:
    # --- leva cifra ---
    cifra_leva.value(1)                 # 1. iskljuci obe cifre, da se nove
    cifra_desna.value(1)                #    vrednosti segmenata ne vide na pogresnoj cifri
    postavi_segmente(leva)              # 2. segmenti za levu cifru
    cifra_leva.value(0)                 # 3. ukljuci levu cifru (0 otvara PNP)...
    time.sleep_ms(VREME_CIFRE_MS)       #    ...i drzi je upaljenom

    # --- desna cifra ---
    cifra_leva.value(1)                 # 4. iskljuci obe cifre
    cifra_desna.value(1)
    postavi_segmente(desna)             # 5. segmenti za desnu cifru
    cifra_desna.value(0)                # 6. ukljuci desnu cifru...
    time.sleep_ms(VREME_CIFRE_MS)       #    ...i drzi je upaljenom