def llegir_llista():
    #Prec: -
    #Post: Retorna una llista d'enters fins intro
    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(int(e))
    return l

def sumar_llista(l):
    #Prec: Li passem una llista d'enters
    #Post: Retorna la suma del elements de la llista
    suma=0
    for e in l:
        suma = suma +e
    return suma
#Programa principal

le = llegir_llista()
sum= sumar_llista(le)
print (sum)

def multiplicacio_llista(l):
    #Prec: Li passem una llista d'enters
    #Post: Retorna la multiplicacio del elements de la llista
    multiplicacio=1
    for e in l:
        multiplicacio = multiplicacio *e
    return multiplicacio
#Programa principal

le = llegir_llista()
multiplicacio= multiplicacio_llista(le)
print ("La suma de la llista {} és {} i la multiplicacio és {}".format(le, sum, multiplicacio))