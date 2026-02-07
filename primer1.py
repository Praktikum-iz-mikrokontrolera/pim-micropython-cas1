from machine import Pin, SoftI2C

#I2C magistrala radi sa dve lininje za komunikaciju (+masa)
scl = Pin("PB13")
sda = Pin("PB14")
#Definisemo softversku kontrolu I2C magistrale
i2c = SoftI2C(scl, sda)

#Maksimalna adresa koja moze da se adresira sa 7 bita je 0111 1111 tj. 0x7F
for adresa in range(0, 0x7F):
    try:
        #Ukoliko dobijemo odgovor na magistrali, zabelezimo adresu sa koje smo dobili odgovor
        i2c.writeto(adresa, bytearray([0x0]))
        print(f"Pronadjen uredjaj na adresi: {adresa}")
    except Exception:
        #Ukoliko nema odgovora, preskace se greska koju vraca metoda writeto
        pass