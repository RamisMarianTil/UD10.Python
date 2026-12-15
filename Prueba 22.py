def llegir_llista():
    #Prec: 
    #Post: Retorna una llista d'enters fins a que s'introdueixi una cadena buida
    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(int(e))
    return l
def superposició(l1,l2):
    #Prec: Donades dues llistes d'enters
    #Post: Retorna True si hi ha algun element comú i False si no n'hi ha
    for i in l1:
        if i in l2:
            return True
    return False

#Programa principal
l1=llegir_llista()
l2=llegir_llista()
if superposició(l1,l2):
    print("Les llistes tenen algun element en comú")
else:
    print("Les llistes no tenen cap element en comú")

#Fer un altre programa que siguin cadena de caràcters en lloc d'enters i que retorni True si hi ha algun element comú i False si no n'hi ha.