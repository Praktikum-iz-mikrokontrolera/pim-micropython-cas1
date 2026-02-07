from machine import Pin, SoftI2C

#Definisemo I2C na slican nacin kao u prethodnim primerima
scl = Pin("PB13")
sda = Pin("PB14")
i2c = SoftI2C(scl, sda)

#Koristimo ugradjenu metodu za skeniranje uredjaja
print(i2c.scan())