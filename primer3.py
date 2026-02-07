from machine import Pin, SoftI2C, ADC
from ssd1306 import ssd1306
import time

#Definisemo I2C kao u prethodnim primerima
scl = Pin("PB13")
sda = Pin("PB14")
i2c = SoftI2C(scl, sda)

#Definisemo potenciometar i odgovarajuci ADC za citanje vrednosti sa potenciometra
pot1 = Pin("PA0", Pin.ANALOG)
pot1_adc = ADC(pot1)

#Definisemo instancu ekrana koji kontrolisemo.
#Parametri su: sirina ekrana, visina ekrana, i I2C magistrala na kojoj se nalazi ekran
screen = ssd1306.SSD1306_I2C(128, 64, i2c)

#Za crtanje po ekranu koriste se metode iz FrameBuffer klase, koja iz koje je izvedena klasa SSD1306_I2C
#https://docs.micropython.org/en/latest/library/framebuf.html
while True:
    #Obojimo ceo ekran u boju 1
    screen.fill(1)
    #Napisemo tekst u boji 0
    screen.text("Ime:", 0, 0, 0)
    screen.text("Andrej", 32, 8, 0)
    screen.text("Vrednost POT1:", 0, 32, 0)
    
    #Nacrtamo popunjeni pravugaonik u boji 0
    screen.rect(64, 16, 16, 16, 0, True)
    #Napisemo na ekranu iscitanu vrednost sa potenciometra
    screen.text(f"{pot1_adc.read_u16()}", 0, 40, 0)
    #Prebacimo sve iz memorije mikrokontrolera na ekran
    screen.show()
    
    time.sleep(0.5)