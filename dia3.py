# En este codigo se aprende a crear bucles FOR
"""
for number in range(1,11):
    print(number)
""
for number in range(1,6):
    print(number * 2)
"""
# En este codigo se aprende a crear bucles WHILE
"""
contador = 1

while contador <= 5:
    print(contador)
    contador = contador + 1
"""
"""
#Conjetura Collatz 3n+1
number = int(input("Enter a number positive intiger: ")) 

while number !=1:
    print(number) 
    if number % 2 == 0:
        number //= 2
    else:
        number = (number * 3) + 1
print(number)        
"""
valou = int(input("Give me a number   "))
for number in range(1,11):
    print(number * valou) 