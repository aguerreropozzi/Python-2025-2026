#P004_R025_Paritmetica_01.py
# Exercici 1 llibre de mates
# Exercici 4 RO25 (Rodirguez de ojeda, pàg 25, ex  4)


a1 = 6
n = 1
d = 7/3

while n < 11:
    an= a1+ (n-1) * d
    print ("a",n, "= ", round (an,2))
    n = n + 1
print ("a", n-1,"= ",round (an,2))