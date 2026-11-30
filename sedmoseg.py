"""
sedmoseg.py - pomocni modul za dvocifreni sedmosegmentni displej

Displej je sa ZAJEDNICKOM ANODOM:
  - segment svetli kada je na njegovom pinu logicka NULA,
  - cifra je ukljucena kada je na njenom pinu logicka NULA
    (anodu cifre ukljucuje PNP tranzistor).
Obe inverzije su sakrivene u ovom modulu, pa se spolja radi sa
"normalnom" logikom: cifra 0..9, pozicija LEVA ili DESNA.

Upotreba - jedna cifra:
    import sedmoseg
    displej = sedmoseg.Displej()
    displej.prikazi(sedmoseg.LEVA, 7)

Upotreba - dve cifre (multipleksiranje, u glavnoj petlji):
    displej.ugasi()                    # 1. iskljuci obe cifre
    displej.postavi_segmente(4)        # 2. segmenti za cifru 4
    displej.ukljuci(sedmoseg.LEVA)     # 3. ukljuci levu cifru
    time.sleep_ms(5)                   #    i sacekaj
    ... isto za desnu cifru
"""

from machine import Pin

# segmenti a, b, c, d, e, f, g
PINOVI_SEGMENATA = ("PA10", "PA9", "PA8", "PB10", "PB5", "PB4", "PB3")

# izbor cifre: (leva, desna)
PINOVI_CIFARA = ("PB6", "PC7")

LEVA = 0
DESNA = 1

# Tabela cifara, redosled (a, b, c, d, e, f, g); 1 = segment svetli.
#
#      aaa
#     f   b
#     f   b
#      ggg
#     e   c
#     e   c
#      ddd
CIFRE = (
    (1, 1, 1, 1, 1, 1, 0),  # 0
    (0, 1, 1, 0, 0, 0, 0),  # 1
    (1, 1, 0, 1, 1, 0, 1),  # 2
    (1, 1, 1, 1, 0, 0, 1),  # 3
    (0, 1, 1, 0, 0, 1, 1),  # 4
    (1, 0, 1, 1, 0, 1, 1),  # 5
    (1, 0, 1, 1, 1, 1, 1),  # 6
    (1, 1, 1, 0, 0, 0, 0),  # 7
    (1, 1, 1, 1, 1, 1, 1),  # 8
    (1, 1, 1, 1, 0, 1, 1),  # 9
)


class Displej:
    def __init__(self):
        # value=1: na pocetku su svi segmenti i obe cifre ugaseni
        self.segmenti = [Pin(p, Pin.OUT, value=1) for p in PINOVI_SEGMENATA]
        self.cifre = [Pin(p, Pin.OUT, value=1) for p in PINOVI_CIFARA]

    def ugasi(self):
        """Iskljucuje obe cifre."""
        self.cifre[LEVA].value(1)
        self.cifre[DESNA].value(1)

    def postavi_segmente(self, cifra):
        """Postavlja segmente za cifru 0..9 (ne ukljucuje nijednu poziciju)."""
        if cifra < 0 or cifra > 9:
            raise ValueError("cifra mora biti od 0 do 9")
        sablon = CIFRE[cifra]
        i = 0
        while i < 7:
            # zajednicka anoda: 0 = segment svetli
            self.segmenti[i].value(0 if sablon[i] else 1)
            i += 1

    def ukljuci(self, pozicija):
        """Ukljucuje cifru na poziciji LEVA ili DESNA."""
        self.cifre[pozicija].value(0)

    def prikazi(self, pozicija, cifra):
        """Prikazuje jednu cifru na zadatoj poziciji (druga se gasi)."""
        self.ugasi()
        self.postavi_segmente(cifra)
        self.ukljuci(pozicija)
