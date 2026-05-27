print("============\n¡Bienvenid@!\n============")


while True:

    subTotal = 0 
    descuento = 0
    pikachu = 0
    otaku = 0
    pulpo = 0
    anguila = 0
    cantidadProductos = 0
    

    while True:

        print("\n¿Qué roll desea comprar?")
        print("1. Pikachu Roll ($4.500)")
        print("2. Otaku Roll ($5.000)")
        print("3. Pulpo Venenoso Roll ($5.200)")
        print("4. Anguila Eléctrica Roll ($4.800)")
        
        while True:
            try:
                roll = int(input("Elija una opción: "))

                if roll not in [1,2,3,4]:
                    print("\n¡Opción incorrecta! Intente nuevamente.")
                else:
                    break

            except ValueError:
                print("\n¡Debe introducir sólo carácteres numéricos!")

        if roll == 1:
            subTotal += 4500
            pikachu += 1
            cantidadProductos += 1
            
        elif roll == 2:
            subTotal += 5000
            otaku += 1
            cantidadProductos += 1

        elif roll == 3:
            subTotal += 5200
            pulpo += 1
            cantidadProductos += 1

        else:
            subTotal += 4800
            anguila += 1
            cantidadProductos += 1

        while True:
            try:
                añadir = input("\n¿Desea añadir otro roll a su pedido? (S/N)\n").upper()

                if añadir == "S":
                    break
                elif añadir not in ["S","N"]:
                    print("¡Opción no válida! Intente nuevmente.")
                else:
                    print(f"\nTiene un total de: ${subTotal}")
                    break
            except ValueError:
                print("¡Debe ingresar sólamente S o N!")

        if añadir == "N":
            break

    while True:
            
        while True:

            preguntaDescuento = input("¿Tiene algún código de descuento? (S/N)\n").upper()

            if preguntaDescuento == "S":
                codigo = input("Ingrese su código de descuento: ")

                if codigo == "soyotaku":
                    descuento = (subTotal * 10) / 100
                    print(f"¡Usted tiene un descuento de: ${descuento}")
                    break
                else:
                    opcion = input("¡Código no válido! ¿Desea volver a intentarlo? (S/N)").upper()

                    if opcion == "S":
                        continue
                    else:
                        break

            elif preguntaDescuento not in ["S","N"]:
                print("¡Opción no válida! Intente nuevmente.")
            else:
                 break

        if preguntaDescuento == "N":
            break    

            

    total = subTotal - descuento

    print(f"\n*****************\nTOTAL PRODUCTOS: {cantidadProductos}\n*****************")
    print(f"Pikachu Roll: {pikachu}")
    print(f"Otaku Roll: {otaku}")
    print(f"Pulpo Venenoso Roll: {pulpo}")
    print(f"Anguila Eléctrica Roll: {anguila}")
    print("*****************")
    print(f"Subtotal por pagar: ${subTotal}")
    print(f"Descuento por código: ${descuento}")
    print(f"Total: ${total}")

    while True:

        repeat = input("\n¿Desea realizar otro pedido? (S/N)\n").upper()

        if repeat not in ["S", "N"]:
            print("¡Opción no válida! Intente nuevamente.")
        elif repeat == "S":
            break
        else:
            print("¡Gracias por su compra!")
            break

    if repeat == "N":
        break


        