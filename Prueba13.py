l=list()
i=0
while i<10:
    l.append(int(input("Número: ")))
    
#Llegir llista de 10 números
#Imprimir els números mentre siguin menors de 10, llavors ens aturem
l= list()
i=0
while i<10:
    num=int(input("Número: "))
    i = i +1
    i = 0
while l[i]<10:
    print(l[i])









#Llegir llista de 10 números
llista = []
for i in range(10):
    num = int(input("Introdueix un número: "))
    llista.append(num)

#Cercar els que són senars i crearem una nova llista
senars = []
for num in llista:
    if num % 2 == 1:
        senars.append(num)

#Imprimir 2 llistes
print("Llista primera:", llista)
print("Llista dels senars:", senars)

"""C1={1,2,3,4}
C2={2,6,8,10}
C3= C1|C2= {1,2,3,4,6,8,10}"""

# Conjunts repetits
"""a={1, 2, 3, 4, 5, 6}
b= set(a)
if len(a)==len(b):
    print("No hi ha duplicats")
print(a)"""

"""a = [1, 2, 3, (4, 5, 6)]
print (a.count(3))
print(a.index(3,3))"""

