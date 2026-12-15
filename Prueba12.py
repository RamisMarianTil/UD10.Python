l = []
for i in range(10):
    l.append(int(input("Número: ")))

l2 = []
for e in l:
    if l.count(e) > 1 and e not in l2:
        l2.append(e)

print("Lista original:", l)
print("Elementos repetidos:", l2)




































"""y = [1, 2, 1, 3, 2, 4, 1, 5, 7, 6, 10, 7, 4, 8, 9, 11]
r = y.copy()
print(r)
r[0]="A"
print(y)"""

"""#y = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11]
y = list()
for i in range(10):
    y.append(int(input("Número: \n ")))
r = list()
for i in range(0,len(y),2):
    r,append
for i in range (0, len(y),2):
    r.append(abs(y[i]-y[i+1]))
print(r)"""

"""for i,e in enumerate(y):
    if i%2==1:
        suma = suma +e
    else:
            sumap=sumap+e 
        print("La suma dels parells és {} i dels senars és {}".format(suma))
    if sumap in y or sumas in y:
        for i,e in enumerate(y):
    if e%2==1:
        sumas = sumas + e
    else:
        sumap=sumap+e
if sumap in y:
    y.remove(sumap)
if sumas in y:
    y.remove(sumas)
print(y)"""

"""l=list()
l.append(3)
l.extend([1,3,5])
print(l)
m = list()
m.extend([2,4,6])
l.insert(0,10)
l[len(l)-2:]=[4,4]
print(l)
x = [1, 2, 3, 4, 5]
del x[0]
print(x)
x.remove(5)
print(x)
x.pop()
print(x)"""
