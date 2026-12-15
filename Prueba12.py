def menu_calculadora():
    opcio = 0

    while opcio < 1 or opcio > 5:
        opcio = int(input("""Elegeixi una opció:
1. Suma
2. Resta
3. Multiplicació
4. Divisió
5. Sortir
"""))

        if opcio > 0 and opcio < 6:
            return opcio
        else:
            print("L'opció seleccionada no és correcta, torni-ho a provar!!\n")


def calculadora(opcio, conjunt):
    if conjunt == 1:
        a = int(input("Introdueixi el primer número: "))
        b = int(input("Introdueixi el segon número: "))
    else:
        a = float(input("Introdueixi el primer número: "))
        b = float(input("Introdueixi el segon número: "))

    match opcio:
        case 1:
            # Suma
            print("Estic fent la suma!\n")
            c = a + b
            print("El resultat de sumar {} + {} és {}".format(a, b, c))

        case 2:
            # Resta
            print("Estic fent la resta!\n")
            c = a - b
            print("El resultat de restar {} - {} és {}".format(a, b, c))

        case 3:
            # Multiplicació
            print("Estic fent la multiplicació!\n")
            c = a * b
            print("El resultat de multiplicar {} * {} és {}".format(a, b, c))

        case 4:
            # Divisió
            if b != 0:
                print("Estic fent la divisió!\n")
                c = a / b
                print("El resultat de dividir {} / {} és {}".format(a, b, c))
            else:
                print("No es pot dividir per zero.")

        case 5:
            print("Gràcies, fins aviat!\n")




































