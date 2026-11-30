"""
Zadatak 3 - jedna cifra na displeju (bez drajvera)

Na levoj poziciji displeja prikazuje se cifra 0..9. Svaki pritisak
plavog tastera (prekid) uvecava cifru za jedan; posle 9 ide 0.

Prekidna rutina samo postavlja zastavicu. Brojanje i osvezavanje
displeja rade se u glavnoj petlji.

Displej je sa ZAJEDNICKOM ANODOM:
  - segment svetli kada je na njegovom pinu logicka NULA
    (katoda LED segmenta se spusta na masu),
  - cifra je ukljucena kada je na njenom pinu logicka NULA
    (0 na bazi PNP tranzistora ga otvara, pa anoda cifre dobija napajanje).

Nije potreban nijedan dodatni fajl na plocici.
"""

from machine import Pin
import time

PIN_TASTER = "PC13"     # plavi taster na Nucleo plocici; pritisnut = 0, pusten = 1
DEBOUNCE_MS = 20        # vreme cekanja da se smire odskoci kontakta tastera
POCETNA_CIFRA = 0       # koja cifra je prikazana na pocetku (0..9)

# Svaki segment je posebna promenljiva.
# value=1 odmah pri kreiranju: kod zajednicke anode 1 znaci ugasen segment,
# pa displej ne "blesne" pri pokretanju programa.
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
# value=1: tranzistor zatvoren, cifra iskljucena na pocetku.
cifra_leva = Pin("PB6", Pin.OUT, value=1)
cifra_desna = Pin("PC7", Pin.OUT, value=1)   # ne koristi se, ali se drzi iskljucenom


def prikazi_levu_cifru(cifra):
    """Prikazuje cifru (0..9) na levoj poziciji displeja.
    Vrednosti na pinovima: 0 = segment svetli, 1 = segment ugasen."""

    # 1. Iskljuci obe cifre pre promene segmenata, da se tokom
    #    prepisivanja ne vidi mesavina stare i nove cifre.
    cifra_leva.value(1)
    cifra_desna.value(1)

    # 2. Za izabranu cifru postavi svaki segment posebno.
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

    # 3. Tek kada su segmenti spremni, ukljuci levu cifru
    #    (0 otvara PNP tranzistor i dovodi napajanje na anodu).
    cifra_leva.value(0)


# Taster kao ulaz (na Nucleo plocici vec ima spoljni pull-up otpornik).
taster = Pin(PIN_TASTER, Pin.IN)

# Zastavica koju postavlja prekid, a cita i brise glavna petlja.
flag = False


def prekidna_rutina(pin):
    # Prekidna rutina mora biti sto kraca: ne cekamo, ne crtamo,
    # samo javljamo glavnoj petlji da se desio pritisak tastera.
    global flag
    flag = True


# Prekid na padajucu ivicu (1 -> 0), tj. u trenutku pritiska tastera.
taster.irq(trigger=Pin.IRQ_FALLING, handler=prekidna_rutina)

# Pocetno stanje displeja.
cifra = POCETNA_CIFRA
prikazi_levu_cifru(cifra)

while True:
    if flag:
        # Odskoci kontakta mogu izazvati jos nekoliko prekida u ovih 20 ms;
        # svi oni samo ponovo postave flag...
        time.sleep_ms(DEBOUNCE_MS)
        # ...pa zastavicu brisemo tek POSLE cekanja, cime ih sve ignorisemo.
        flag = False
        # Ako je taster i dalje pritisnut (0), pritisak je stvaran, a ne smetnja.
        if taster.value() == 0:
            cifra = (cifra + 1) % 10    # 0,1,...,9 pa ponovo 0
            prikazi_levu_cifru(cifra)   # osvezavanje displeja samo u glavnoj petlji
    time.sleep_ms(1)    # kratka pauza da petlja ne trosi procesor bez potrebe