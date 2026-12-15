n = int(input(''))

l = list()

for _ in range(n):
    l.append(input(''))

ll = list()

for e in l:
    aux = len(e)
    ll.append(aux)
    print("La paraula {} té una longitud de {}".format(e, aux))

nparells, nsenars = 0, 0

for e in ll:
    if e % 2 == 0:
        nparells = nparells + 1
    else:
        nsenars = nsenars + 1

print("Hi ha {} parells i {} senars".format(nparells, nsenars))

for e in l:
    if 'a' in e or 'A' in e or 'à' in e or 'á' in e or 'À' in e or 'Á' in e:
        print(e)

c = set(l)

if len(l) == len(c):
    print("No hi ha cap paraula repetida")
else:
    lr = list()

    for e in l:
        if l.count(e) > 1 and e not in lr:
            lr.append(e)

    print(lr)
