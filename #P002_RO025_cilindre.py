#P002_RO025_cilindre.py

pi = 3.1416

radi = int(input("radi= "))
altura= int(input("altura="))

print("Àreai i volum d'un cilindre. Dades en cm")
#volum = pi * radi * radi * altura
#volum = pi * radi**2 * altura
volum = pi * pow(radi,2) * altura

print("volum = ", volum, "cm3")
