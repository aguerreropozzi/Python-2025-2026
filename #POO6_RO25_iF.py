#POO6_RO26_descompte.py
p = int(input("Ingrese el valor de p: "))
n = int(input("Ingrese el valor de n: "))

if p > 4:
    p = 0.9 * p  

t = n * p

print("El valor final de p es:", p)
print("El resultado de t = n * p es:", t)