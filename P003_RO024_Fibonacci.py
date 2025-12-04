#
anterior =0
maxim = 100
fibonacci = 1 
print("Sèrie de Fibonacci dels ", maxim, "primers nombres\n")
print (0,fibonacci, end = " ")

while fibonacci < maxim:
    x = fibonacci #
    fibonacci = fibonacci + anterior
    anterior = x
    print(fibonacci)
 
 
anterior = 100
maxim = 100
fibonacci = 1
