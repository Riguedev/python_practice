# Uso de condicionales en python

print("escribe el numero 1 o 2")

option = input("Elige una opción: ")

option = int(option)

if (option == 1):
    print("Opcion 1")
elif (option == 2):
    print("Opcion 2")
else : print("No existe esa opcion")