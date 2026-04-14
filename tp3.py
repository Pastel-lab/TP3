# --- PROGRAMA: ASISTENTE DE MISIÓN ESPACIAL (TP3 - COLECCIONES) ---

def mostrar_menu():
    """Muestra las opciones del sistema de control."""
    print("\n" + "="*40)
    print("   SISTEMA DE CONTROL LUNAR - TP3")
    print("="*40)
    print("1. Configurar Playlist de la Misión (Listas)")
    print("2. Promedio de Calificaciones (Funciones de Listas)")
    print("3. Inventario de Suministros (Listas + Tuplas)")
    print("4. Coordenadas de Alunizaje (Tuplas)")
    print("5. Registro de Invitados Unicos (Sets)")
    print("6. Salir")
    print("="*40)

def ejecutar_asistente():
    nave = "Apolo 11"
    continuar = True

    while continuar:
        mostrar_menu()
        opcion = input("Seleccione una opcion (1-6): ")

        if opcion == "1":
            # --- OPCION 1: PLAYLIST DINAMICA ---
            print(f"\nGenerando lista de reproduccion para la nave {nave}...")
            playlist_mision = []
            try:
                cantidad = int(input("¿Cuantas canciones deseas agregar?: "))
                for i in range(cantidad):
                    cancion = input(f"Cancion {i + 1}: ")
                    playlist_mision.append(cancion)
                
                # Ordenamiento alfabetico
                playlist_mision.sort()
                print("\nLista de reproduccion final:")
                for c in playlist_mision:
                    print(f" - {c}")
            except ValueError:
                print("Error: Ingrese un numero entero para la cantidad.")

        elif opcion == "2":
            # --- OPCION 2: PROMEDIO DE CALIFICACIONES ---
            print("\nCalculo de promedio de calificaciones")
            notas = []
            try:
                cant = int(input("¿Cuantas notas desea evaluar?: "))
                for i in range(cant):
                    nota = float(input(f"Ingrese nota {i+1}: "))
                    notas.append(nota)
                
                # Uso de sum() para calcular el total
                total = sum(notas)
                promedio = total / len(notas) if len(notas) > 0 else 0
                
                print(f"\nLista de notas: {notas}")
                print(f"Promedio final: {promedio:.2f}")
            except ValueError:
                print("Error: Ingrese valores numericos validos.")

        elif opcion == "3":
            # --- OPCION 3: INVENTARIO (LISTAS + TUPLAS) ---
            print("\nInventario de Productos (ID, Descripcion, Precio)")
            # Lista que contiene tuplas
            inventario = [
                (101, "Tanque de Oxigeno", 1500.50),
                (102, "Racion de Comida", 250.00),
                (103, "Kit de Herramientas", 800.75)
            ]
            
            total_inventario = 0
            print("-" * 40)
            for producto in inventario:
                # Desempaquetado de tupla (Unpacking)
                id_prod, descripcion, precio = producto
                print(f"ID: {id_prod} | Articulo: {descripcion} | Precio: ${precio}")
                total_inventario += precio
            
            print("-" * 40)
            print(f"Precio total del inventario: ${total_inventario}")

        elif opcion == "4":
            # --- OPCION 4: COORDENADAS (TUPLAS) ---
            print("\nRegistro de Coordenadas (Inmutabilidad)")
            x = input("Ingrese valor para coordenada X: ")
            y = input("Ingrese valor para coordenada Y: ")
            
            coordenada = (x, y)
            print(f"Coordenada almacenada: {coordenada}")
            print(f"Dato en indice 0: {coordenada[0]}")
            
            # Intento de modificacion para demostrar inmutabilidad
            print("\nIntentando modificar el valor de la tupla...")
            try:
                coordenada[0] = 999
            except TypeError as e:
                print(f"Resultado: No se pudo modificar. Error: {e}")
                print("Nota: Las tuplas no permiten reasignacion de valores.")

        elif opcion == "5":
            # --- OPCION 5: REGISTRO DE INVITADOS (SETS) ---
            print("\nRegistro de Invitados (Control de duplicados)")
            invitados = set()
            
            while True:
                nombre = input("Ingrese nombre (o 'fin' para terminar): ")
                if nombre.lower() == 'fin':
                    break
                # El set.add() ignora el elemento si ya existe
                invitados.add(nombre.strip().title())
            
            print(f"\nLista de invitados unicos: {invitados}")
            print(f"Total de invitados: {len(invitados)}")
            
            # Verificacion con operador 'in'
            buscar = input("\nIngrese nombre a verificar en lista: ").strip().title()
            if buscar in invitados:
                print(f"El invitado {buscar} ya se encuentra registrado.")
            else:
                print(f"El invitado {buscar} no esta en la lista.")

        elif opcion == "6":
            print(f"\nCerrando sistema desde la nave {nave}. Fin de la mision.")
            continuar = False
        else:
            print("Opcion no valida. Intente nuevamente.")

if __name__ == "__main__":
    ejecutar_asistente()