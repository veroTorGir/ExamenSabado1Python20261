# Examen de Python - Sábado 7 de marzo de 2026
print("Cadena deportiva \n Bienvenido ")



# Función de login
def login(usuarios, usuario_registrado=None, intentos=3):
	print("\n--- Login ---")
	for intento in range(intentos):
		username = input("Usuario: ")
		password = input("Contraseña: ")
		# Verificar en usuarios de prueba
		encontrado = any(u["username"] == username and u["password"] == password for u in usuarios)
		# Verificar en usuario registrado en la sesión
		if usuario_registrado:
			if usuario_registrado["username"] == username and usuario_registrado["password"] == password:
				encontrado = True
		if encontrado:
			print("Login exitoso")
			return True
		else:
			print(f"Credenciales incorrectas. Intentos restantes: {intentos - intento - 1}")
	print("Cuenta bloqueada temporalmente")
	return False

# Menú principal interactivo
def mostrar_menu():
	while True:
		print("\n--- Menú Principal ---")
		print("Elija una opción:")
		print("1. Mostrar todos los jugadores")
		print("2. Mostrar jugadores organizados de mayor ganador a menor")
		print("3. Salir")
		opcion = input("Opción: ")
		if opcion == "1":
			print("\nLista de todos los jugadores:")
			for j in jugadores_tenis:
				print(f"ID: {j['id']}, Nombre: {j['nombre']}, País: {j['pais']}, Edad: {j['edad']}, Partidos Ganados: {j['partidos_ganados']}, Activo: {'Sí' if j['activo'] else 'No'}")
		elif opcion == "2":
			imprimir_jugadores_ordenados_por_ganados(jugadores_tenis)
		elif opcion == "3":
			print("Saliendo del programa. ¡Hasta luego!")
			break
		else:
			print("Opción no válida. Intente de nuevo.")



# Diccionario de usuarios predefinidos para pruebas de login
usuarios_prueba = [
	{"username": "ana", "password": "ana123"},
	{"username": "luis", "password": "luis456"},

]

def registrar_usuarios():
	print("Registro de usuario único")
	username = input("Nombre de usuario: ")
	password = input("Contraseña: ")
	usuario = {"username": username, "password": password}
	print(f"\nUsuario registrado: {usuario['username']}")
	return usuario

	

# Lista de jugadores de tenis
jugadores_tenis = [
    {"id": 1, "nombre": "Ana Torres", "pais": "México", "edad": 20, "partidos_ganados": 15, "activo": True},
    {"id": 2, "nombre": "Luis Pérez", "pais": "Argentina", "edad": 22, "partidos_ganados": 12,"activo": True},
    {"id": 3, "nombre": "María Gómez", "pais": "España", "edad": 19, "partidos_ganados": 18,"activo": True},
    {"id": 4, "nombre": "Juan Ruiz", "pais": "Chile", "edad": 21, "partidos_ganados": 10,"activo": True},
    {"id": 5, "nombre": "Sofía Castro", "pais": "Colombia", "edad": 23, "partidos_ganados": 20,"activo": True},
    {"id": 6, "nombre": "Carlos Díaz", "pais": "Perú", "edad": 24, "partidos_ganados": 8,"activo": False},
    {"id": 7, "nombre": "Laura Fernández", "pais": "Uruguay", "edad": 20, "partidos_ganados": 14,"activo": True},
    {"id": 8, "nombre": "Pedro Sánchez", "pais": "Brasil", "edad": 22, "partidos_ganados": 11,"activo": True},
    {"id": 9, "nombre": "Elena Ramírez", "pais": "Venezuela", "edad": 18, "partidos_ganados": 17,"activo": False},
    {"id": 10, "nombre": "Diego Herrera", "pais": "Ecuador", "edad": 25, "partidos_ganados": 22,"activo": True}
]



def imprimir_jugadores_ordenados_por_ganados(jugadores):
    print("\nJugadores ordenados por partidos ganados (mayor a menor):")
    jugadores_ordenados = sorted(jugadores, key=lambda x: x["partidos_ganados"], reverse=True)
    for j in jugadores_ordenados:
        print(f"ID: {j['id']}, Nombre: {j['nombre']}, País: {j['pais']}, Edad: {j['edad']}, Partidos Ganados: {j['partidos_ganados']}")

def buscar_jugador_por_nombre(jugadores, nombre):
    for jugador_tenis in jugadores:
        if jugador_tenis["nombre"].lower() == nombre.lower():
            return jugador_tenis
    return None

# Lista de jugadores ordenada

if __name__ == "__main__":
	usuario_registrado = registrar_usuarios()
	if login(usuarios_prueba, usuario_registrado):
		mostrar_menu()


		#agrego cambio porque no se quiere subir el commit 