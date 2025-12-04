#POO5_RO25_reptes.py
repte= int(input("repte sobre 100 punts:"))
leccio = int(input("lecció sobre 10 punts:"))
tasca1= int(input("tasca1 sobre 10 punts:"))
tasca2= int(input("tasca2 sobre 10 punts:"))
tasca3= int(input("tasca3 sobre 10 punts:"))

tasquestotal = tasca1 + tasca2 + tasca3/3
notafinal = (repte* 0.7)+((leccio * 0.2)*10)+((tasquestotal * 0.1)*10)
print("notafinal es:", notafinal) 