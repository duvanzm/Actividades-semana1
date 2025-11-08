animal = ["gato", "pato", ]

while True :
   
 
    print("Elija una opcion usando (1, 2, 3, ...).")
    print("1. Crear un animal.")
    print("2. Listar todos los animales.")
    print("3. Borrar un animal por ID(Posicion).")
    print("4. Borrar un animal por nombre.")
    print("5. Borrar todos los animales.")
    print("6. Listar un animal por ID(Posicion)")

    option = input("Elija un opcion: ")

    if option == "1" :
        animal.append(input("Ingrese animal: ").lower())
    elif option == "2" :
        print(animal)
        
    elif option == "3":
        delete_animal = int(input("Ingrese el indice del animal a borrar:"))
        if   delete_animal < len(animal) :
            print("Se borro el animal")
        else:
            print("Error en el indice ingresado")
       
    elif option == "4" :
        print(animal)
        animal.remove(input("Ingrese el nombre del animal a borrar: ").lower())
        print("Se borro el animal")
       
    elif option == "5" :
        animal.clear()
        print("Se eliminaron todos los animales")
       
    elif option == "6" :
        show = input("Ingrese el indice del animal a mostrar: ")
        print(animal[show])
       





