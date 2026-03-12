from entidades.envío_terrestre import EnvioTerrestre


try:

    print("Ingresa el nombre del cliente:")
    nombre = input()

    print("Ingresa la dirección del cliente:")
    direccion = input()

    print("Ingresa el peso del paquete:")
    peso = float(input())

    print("Ingresa la distancia del envío:")
    distancia = float(input())


    print("Ingresa la tarifa del combustible:")
    tarifa_combustible = float(input())

    et = EnvioTerrestre(nombre, 
                        direccion,
                        peso,
                        distancia,
                        tarifa_combustible)


    total = et.calcular_costo()
    print(total)

except ValueError:
    print("El valor debe ser un número decimal")
except ZeroDivisionError:
    #Aquí no aplica en este código, es un ejemplo
    print("No es posible dividir entre cero")
except:
    print("")
