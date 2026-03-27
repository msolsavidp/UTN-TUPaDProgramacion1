# Requisitos
# 1. Pedir nombre del cliente (solo letras, validar con .isalpha() en while).
# 2. Pedir cantidad de productos a comprar (número entero positivo, validar con
# .isdigit() en while).
# 3. Por cada producto (usar for):
# o Pedir precio (entero, validar .isdigit()).
# o Pedir si tiene descuento S/N (validar con while, aceptar s o n en
# cualquier mayuscula/minuscula).
# o Si tiene descuento: aplicar 10% al precio de ese producto.
# 4. Al final mostrar:
# o Total sin descuentos
# o Total con descuentos
# o Ahorro total
# o Promedio por producto (usar float y formatear con :.2f, ejem:
# x = 3.14159
# print(f"{x:.2f}"))

# name = input("Ingresá tu nombre: ")
# while not name.isalpha():
#     print("Solo letras, sin números ni espacios")
#     name = input("Ingresá tu nombre: ")

# products_quantity = input("Cantidad de productos: ")

# if products_quantity == 0:
#     print("Solo números positivos admitidos")
#     products_quantity = input("Cantidad de productos: ")

# while not products_quantity.isdigit():
#     print("Solo números enteros admitidos")
#     products_quantity = input("Cantidad de productos: ")

# products_quantity = int(products_quantity)

# sum_without_discount = 0
# sum_with_discount = 0
# saved_money = 0


# for i in range(1, products_quantity + 1):
#     print(f"\nProducto {i}:")

#     price = input(f"Precio del producto {i}: ")

#     while not price.isdigit():
#         print("Solo numeros enteros positivos")
#         price = int(input(f"Precio del producto {i}: "))

#     discount = input(f"El producto {i} tiene descuento? (s/n): ")
#     while discount != 'n' and discount != 's' and discount != 'N' and discount != 'S':
#         print("Responda con s para SI o n para NO")
#         discount = input(f"El producto {i} tiene descuento? (s/n): ")

#     price = int(price)

#     if discount == 's' or discount == 'S':
#         final_price = price*0.9
#     else: 
#         final_price = price

#     sum_without_discount += price
#     sum_with_discount+= final_price

# saved_money = sum_without_discount - sum_with_discount
# promedio = float(sum_with_discount) / products_quantity

# print(f"El total sin descuentos es: ${sum_without_discount}\n El total con descuentos es: ${sum_with_discount:.2f}\n Te ahorras ${saved_money:.2f}\n Precio promedio por producto: ${promedio:.2f}")

# Ejercicio 2
# Requisitos
# 1. Definir credenciales fijas en el código:
# o usuario correcto: "alumno"
# o clave correcta: "python123"
# 2. Permitir máximo 3 intentos para ingresar usuario y clave.
# 3. Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar.
# 4. Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir:
# 1. Ver estado de inscripción (mostrar “Inscripto”)
# 2. Cambiar clave (pedir nueva clave y confirmación; deben
# coincidir)
# 3. Mostrar mensaje motivacional (1 frase)
# 4. Salir
# 5. Validación del menú:
# o Debe ser número (.isdigit())
# o Debe estar entre 1 y 4
# Cambio de clave
# • La nueva clave debe tener mínimo 6 caracteres (validar con len()), si no,
# rechazar.

# user = "alumno"
# password = "python123"
# attempts = 0

# while attempts < 3:
#     user_attempt = input("Ingresá tu usuario: ")
#     password_attempt = input("Ingresá tu contraseña: ")

#     if user_attempt == user and password_attempt == password:
#         break
#     else:
#         attempts += 1
#         print(f"Credenciales incorrectas. Te quedan {3 - attempts} intentos.")

# if attempts == 3:
#     print("Cuenta bloqueada")
# else:
#     option = input("\nIngresá una opción (1-4): ")

#     while not option.isdigit() or int(option) < 1 or int(option) > 4:
#         print("Ingresá un número entre 1 y 4")
#         option = input("Ingresá una opción (1-4): ")

#     while option != "4":
#         if option == "1":
#             print("Estado de inscripción: Inscripto")

#         elif option == "2":
#             new_password = input("Ingresá la nueva clave: ")
#             while len(new_password) < 6:
#                 print("La clave debe tener al menos 6 caracteres")
#                 new_password = input("Ingresá la nueva clave: ")

#             confirm_password = input("Confirmá la clave: ")
#             while new_password != confirm_password:
#                 print("Las claves no coinciden")
#                 confirm_password = input("Confirmá la clave: ")

#             password = new_password
#             print("Clave cambiada con éxito!")

#         elif option == "3":
#             print("Frase motivacional!")

#         option = input("\nIngresá una opción (1-4): ")
#         while not option.isdigit() or int(option) < 1 or int(option) > 4:
#             print("Ingresá un número entre 1 y 4")
#             option = input("Ingresá una opción (1-4): ")

#     print("¡Adiós!")
      

# Ejercicio 3
# Hay 2 días de atención: Lunes y Martes.
# Cada día tiene cupos fijos:
# • Lunes: 4 turnos
# • Martes: 3 turnos
# Reglas
# 1. Pedir nombre del operador (solo letras).
# 2. Menú repetitivo hasta salir:
# 1. Reservar turno
# 2. Cancelar turno (por nombre)
# 3. Ver agenda del día
# 4. Ver resumen general
# 5. Cerrar sistema
# 3. Reservar:
# o Elegir día (1=Lunes, 2=Martes).
# o Pedir nombre del paciente (solo letras).
# o Verificar que no esté repetido en ese día (comparando con las variables
# ya cargadas).
# o Guardar en el primer espacio libre (ej. lunes1, lunes2…).
# 4. Cancelar:
# o Elegir día.
# o Pedir nombre del paciente (solo letras).
# o Si existe, cancelar y dejar el espacio vacío ("").
# 5. Ver agenda del día:
#  Mostrar los turnos del día en orden (Turno 1..N), indicando “(libre)” si
# está vacío.
# 6. Resumen general:
# o Turnos ocupados y disponibles por día.
# o Día con más turnos (o empate).
# Restricciones
# • ❌ No listas, no diccionarios, no sets, no tuplas.
# • ✅ Se permite usar "" como “vacío”.
# • ✅ Validaciones con .isalpha() y .isdigit() (sin try/except)

# lunes1 = ""
# lunes2 = ""
# lunes3 = ""
# lunes4 = ""

# martes1 = ""
# martes2 = ""
# martes3 = ""

# operador = input("Nombre del operador: ")
# while not operador.isalpha():
#     print("Solo letras.")
#     operador = input("Nombre del operador: ")

# opcion = ""
# while opcion != "5":

#     print("\n--- MENÚ ---")
#     print("1. Reservar turno")
#     print("2. Cancelar turno")
#     print("3. Ver agenda del día")
#     print("4. Ver resumen general")
#     print("5. Cerrar sistema")

#     opcion = input("Elegí una opción: ")
#     while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
#         print("Ingresá un número entre 1 y 5.")
#         opcion = input("Elegí una opción: ")

#     # ── OPCIÓN 1: RESERVAR ──────────────────────────────────────
#     if opcion == "1":
#         dia = input("¿Qué día? (1=Lunes, 2=Martes): ")
#         while dia != "1" and dia != "2":
#             print("Solo 1 o 2.")
#             dia = input("¿Qué día? (1=Lunes, 2=Martes): ")

#         paciente = input("Nombre del paciente: ")
#         while not paciente.isalpha():
#             print("Solo letras.")
#             paciente = input("Nombre del paciente: ")

#         if dia == "1":
#             # Verificar que no esté repetido
#             if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
#                 print(f"{paciente} ya tiene turno el Lunes.")
#             # Guardar en el primer espacio libre
#             elif lunes1 == "":
#                 lunes1 = paciente
#                 print(f"Turno 1 del Lunes reservado para {paciente}.")
#             elif lunes2 == "":
#                 lunes2 = paciente
#                 print(f"Turno 2 del Lunes reservado para {paciente}.")
#             elif lunes3 == "":
#                 lunes3 = paciente
#                 print(f"Turno 3 del Lunes reservado para {paciente}.")
#             elif lunes4 == "":
#                 lunes4 = paciente
#                 print(f"Turno 4 del Lunes reservado para {paciente}.")
#             else:
#                 print("No hay turnos disponibles el Lunes.")

#         else:  # dia == "2"
#             if paciente == martes1 or paciente == martes2 or paciente == martes3:
#                 print(f"{paciente} ya tiene turno el Martes.")
#             elif martes1 == "":
#                 martes1 = paciente
#                 print(f"Turno 1 del Martes reservado para {paciente}.")
#             elif martes2 == "":
#                 martes2 = paciente
#                 print(f"Turno 2 del Martes reservado para {paciente}.")
#             elif martes3 == "":
#                 martes3 = paciente
#                 print(f"Turno 3 del Martes reservado para {paciente}.")
#             else:
#                 print("No hay turnos disponibles el Martes.")

#     # ── OPCIÓN 2: CANCELAR ──────────────────────────────────────
#     elif opcion == "2":
#         dia = input("¿Qué día? (1=Lunes, 2=Martes): ")
#         while dia != "1" and dia != "2":
#             print("Solo 1 o 2.")
#             dia = input("¿Qué día? (1=Lunes, 2=Martes): ")

#         paciente = input("Nombre del paciente a cancelar: ")
#         while not paciente.isalpha():
#             print("Solo letras.")
#             paciente = input("Nombre del paciente a cancelar: ")

#         if dia == "1":
#             if lunes1 == paciente:
#                 lunes1 = ""
#                 print(f"Turno de {paciente} cancelado (Turno 1 - Lunes).")
#             elif lunes2 == paciente:
#                 lunes2 = ""
#                 print(f"Turno de {paciente} cancelado (Turno 2 - Lunes).")
#             elif lunes3 == paciente:
#                 lunes3 = ""
#                 print(f"Turno de {paciente} cancelado (Turno 3 - Lunes).")
#             elif lunes4 == paciente:
#                 lunes4 = ""
#                 print(f"Turno de {paciente} cancelado (Turno 4 - Lunes).")
#             else:
#                 print(f"{paciente} no tiene turno el Lunes.")

#         else:
#             if martes1 == paciente:
#                 martes1 = ""
#                 print(f"Turno de {paciente} cancelado (Turno 1 - Martes).")
#             elif martes2 == paciente:
#                 martes2 = ""
#                 print(f"Turno de {paciente} cancelado (Turno 2 - Martes).")
#             elif martes3 == paciente:
#                 martes3 = ""
#                 print(f"Turno de {paciente} cancelado (Turno 3 - Martes).")
#             else:
#                 print(f"{paciente} no tiene turno el Martes.")

#     # ── OPCIÓN 3: VER AGENDA DEL DÍA ───────────────────────────
#     elif opcion == "3":
#         dia = input("¿Qué día? (1=Lunes, 2=Martes): ")
#         while dia != "1" and dia != "2":
#             print("Solo 1 o 2.")
#             dia = input("¿Qué día? (1=Lunes, 2=Martes): ")

#         if dia == "1":
#             print("\n── Agenda del Lunes ──")
#             # Usamos el truco: si está vacío mostramos "(libre)"
#             print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
#             print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
#             print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
#             print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
#         else:
#             print("\n── Agenda del Martes ──")
#             print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
#             print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
#             print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

#     # ── OPCIÓN 4: RESUMEN GENERAL ───────────────────────────────
#     elif opcion == "4":
#         # Contar ocupados (si no está vacío, suma 1)
#         ocupados_lunes = 0
#         if lunes1 != "": ocupados_lunes += 1
#         if lunes2 != "": ocupados_lunes += 1
#         if lunes3 != "": ocupados_lunes += 1
#         if lunes4 != "": ocupados_lunes += 1

#         ocupados_martes = 0
#         if martes1 != "": ocupados_martes += 1
#         if martes2 != "": ocupados_martes += 1
#         if martes3 != "": ocupados_martes += 1

#         libres_lunes = 4 - ocupados_lunes
#         libres_martes = 3 - ocupados_martes

#         print("\n── Resumen general ──")
#         print(f"Lunes  → Ocupados: {ocupados_lunes} | Disponibles: {libres_lunes}")
#         print(f"Martes → Ocupados: {ocupados_martes} | Disponibles: {libres_martes}")

#         # Día con más turnos
#         if ocupados_lunes > ocupados_martes:
#             print("Día con más turnos: Lunes")
#         elif ocupados_martes > ocupados_lunes:
#             print("Día con más turnos: Martes")
#         else:
#             print("Empate: ambos días tienen la misma cantidad de turnos.")

# print("\nHasta la proxima!")



# Ejercicio 4 — “Escape Room: La Bóveda”
# Historia
# Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo
# limitados.
# Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.
# Variables iniciales (NO se piden por teclado)
# • energia = 100
# • tiempo = 12
# • cerraduras_abiertas = 0
# • alarma = False
# • codigo_parcial = ""
# Validaciones obligatorias
# • No usar try/except.
# • Pedir nombre del agente y validar con .isalpha() en un while.
# • Validar opciones del menú y cualquier número pedido con .isdigit() en un
# while.
# • El juego debe funcionar con estructuras secuenciales, condicionales y
# repetitivas (puede usar funciones propias del lenguaje como .lower(), len(),
# formateo, etc.).
# Regla anti-spam (muy importante)
# Para evitar que el jugador gane eligiendo “Forzar cerradura” 3 veces seguidas al
# iniciar:
# ✅ Si el jugador elige Forzar cerradura (opción 1) 3 veces seguidas, entonces:
# • se cobra el costo normal (-20 energía, -2 tiempo),
# • NO abre cerradura, y
# • se activa la alarma automáticamente (alarma = True) porque “la cerradura se
# trabó”.
# Si el jugador elige opción 2 o 3, se corta la racha de “forzar seguidas”.
# Menú de acciones (se repite mientras el juego siga)
# El juego continúa mientras:
# • energia > 0, tiempo > 0, cerraduras_abiertas < 3
# • y no esté bloqueado por alarma.
# En cada turno mostrar el estado y el siguiente menú:
# 1. Forzar cerradura (costo: -20 energía, -2 tiempo)
# o Si la energía está por debajo de 40, hay “riesgo de alarma”:
# ▪ pedir un número 1-3 (validado). Si elige 3 → alarma=True.
# o Si no hay alarma, abre 1 cerradura.
# o Regla anti-spam: si es la 3ra vez seguida forzando, se activa alarma y
# no abre.
# 2. Hackear panel (costo: -10 energía, -3 tiempo)
# o Debe usar un for de 4 pasos mostrando progreso.
# o En cada paso sumar una letra al codigo_parcial (por ejemplo “A”).
# o Si len(codigo_parcial) >= 8, se abre automáticamente 1 cerradura si
# todavía falta 3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10
# energía extra)
# Regla de bloqueo por alarma
# • Si alarma == True y tiempo <= 3 y todavía no se abrió la bóveda, el sistema
# se bloquea y se pierde.
# Condiciones de fin
# • Si cerraduras_abiertas == 3 → VICTORIA
# • Si energia <= 0 o tiempo <= 0 → DERROTA
# • Si se bloquea por alarma → DERROTA (bloqueo)

# energia = 100
# tiempo = 12
# cerraduras_abiertas = 0
# alarma = False
# codigo_parcial = ""
# forzar_seguidas = 0 

# agente = input("Nombre del agente: ")
# while not agente.isalpha():
#     print("Solo letras.")
#     agente = input("Nombre del agente: ")

# print(f"\nBienvenido, Agente {agente}. La bóveda te espera...")


# while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma:

#     # Verificar bloqueo por alarma antes de cada turno
#     if alarma and tiempo <= 3:
#         print("\nSISTEMA BLOQUEADO. La alarma se activó y no hay tiempo de reacción.")
#         break

#     opcion = input("\n  Elegí una acción: ")
#     while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
#         print(" Opción inválida. Ingresá 1, 2 o 3.")
#         opcion = input("  Elegí una acción: ")

#     # ── OPCIÓN 1: FORZAR CERRADURA 
#     if opcion == "1":
#         energia -= 20
#         tiempo -= 2
#         forzar_seguidas += 1

#         print(f"\n  >> Forzando cerradura (-20 energía, -2 tiempo)")

#         # Regla anti-spam: 3 veces seguidas forzando
#         if forzar_seguidas >= 3:
#             print("  ¡La cerradura se trabó! ")
#             print("  ALARMA ACTIVADA automáticamente.")
#             alarma = True

#         else:
#             # Riesgo de alarma si energía < 40
#             if energia < 40:
#                 print(f"  Energía baja ({energia}). Riesgo de alarma.")
#                 numero = input("  Elegí un número del 1 al 3: ")
#                 while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
#                     print("  Solo números entre 1 y 3.")
#                     numero = input("  Elegí un número del 1 al 3: ")

#                 if numero == "3":
#                     print("  Mala elección. ALARMA ACTIVADA.")
#                     alarma = True
#                 else:
#                     cerraduras_abiertas += 1
#                     print(f"  Cerradura {cerraduras_abiertas} abierta!")

#             else:
#                 cerraduras_abiertas += 1
#                 print(f"  Cerradura {cerraduras_abiertas} abierta!")

#     # ── OPCIÓN 2: HACKEAR PANEL
#     elif opcion == "2":
#         energia -= 10
#         tiempo -= 3
#         forzar_seguidas = 0 

#         print("\n  >> Hackeando el panel...")

#         for paso in range(1, 5):
#             codigo_parcial += "A"
#             print(f"  Paso {paso}/4 → código: '{codigo_parcial}'")

#         print(f"  Hackeo completo. Código acumulado: '{codigo_parcial}' ({len(codigo_parcial)} chars)")

#         # Si el código tiene 8+ caracteres, abre una cerradura
#         if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
#             cerraduras_abiertas += 1
#             print(f"  ✅ ¡Código suficiente! Cerradura {cerraduras_abiertas} abierta automáticamente.")

#     # ── OPCIÓN 3: DESCANSAR
#     elif opcion == "3":
#         tiempo -= 1
#         forzar_seguidas = 0

#         if alarma:
#             # Con alarma activa: +15 energía pero -10 extra por el estrés
#             energia += 15
#             energia -= 10
#             print("\n  >> Descansás... pero la alarma te agota.")
#             print("  +15 energía, -10 por alarma, -1 tiempo")
#         else:
#             energia += 15
#             print("\n  >> Descansás y recuperás fuerzas. (+15 energía, -1 tiempo)")

#         # Energía no puede superar 100
#         if energia > 100:
#             energia = 100

#         print(f"  Energía actual: {energia}")

#     # Verificar bloqueo por alarma al final del turno
#     if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
#         print("\n  🔴 BLOQUEO FINAL: alarma activa con tiempo ≤ 3. Sistema cerrado.")
#         break

# # ── CONDICIONES DE FIN
# print("\n" + "="*45)

# if cerraduras_abiertas == 3:
#     print(f"  🏆 VICTORIA, Agente {agente}!")
#     print(f"  Abriste la bóveda con {energia} de energía y {tiempo} turnos restantes.")

# elif alarma and tiempo <= 3:
#     print(f"  💀 DERROTA — Bloqueo por alarma.")
#     print(f"  La bóveda quedó sellada para siempre.")

# elif energia <= 0:
#     print(f"  💀 DERROTA — Sin energía.")
#     print(f"  Caíste agotado frente a la bóveda.")

# elif tiempo <= 0:
#     print(f"  💀 DERROTA — Sin tiempo.")
#     print(f"  El tiempo se agotó. La bóveda nunca se abrió.")

# print("="*45)


# Ejercicio 5 — “Escape Room:"La Arena del
# Gladiador"
# 1. Descripción del Escenario
# Vas a desarrollar un simulador de batalla por turnos en Python. El programa enfrentará a un
# usuario (Gladiador) contra un oponente controlado por la computadora (Enemigo). El
# objetivo es reducir los puntos de vida del oponente a cero antes de que él lo haga contigo.
# Este ejercicio evalúa el uso de variables (int, float, string, boolean), estructuras de
# control (if/elif/else), ciclos (while y for) y validación de datos estricta.
# 2. Requerimientos Técnicos
# A. Tipos de Datos
# Debes utilizar obligatoriamente los siguientes tipos de datos para las variables del juego:
# • • String: Para el nombre del jugador.
# • • Int: Para los Puntos de Vida (HP) y cantidad de pociones.
# • • Float: Para el cálculo del daño (ej: un golpe crítico multiplica el ataque por 1.5). 
# • • Boolean: Para controlar si el juego sigue activo o quién tiene el turno.
# B. Reglas de Validación (¡Importante!)
# • • No está permitido usar bloques try / except.
# • • Para validar texto, debes usar el método .isalpha() dentro de un ciclo while.
# • • Para validar números, debes usar el método .isdigit() dentro de un ciclo
# while.
# 3. Flujo del Programa
# Paso 1: Configuración del Personaje
# El programa inicia pidiendo el nombre del Gladiador.
# • • Validación: El nombre solo puede contener letras. Si el usuario ingresa números,
# símbolos o lo deja vacío, el programa debe decir "Error: Solo se permiten letras" y volver a
# preguntar hasta que sea válido.
# Paso 2: Inicialización de Estadísticas 
# El programa debe definir las variables iniciales (sin preguntar al usuario):
# • • Vida del Gladiador: 100 (int)
# • • Vida del Enemigo: 100 (int)
# • • Pociones de Vida: 3 (int)
# • • Daño base "Ataque Pesado": 15 (int)
# • • Daño base del enemigo: 12 (int)
# • • Turno Gladiador : True (booleano)
# Paso 3: El Ciclo de Combate
# El juego entra en un ciclo que se repite mientras ambos combatientes tengan más de 0
# puntos de vida.
# Turno del Jugador:
# Muestra la vida actual de ambos y las pociones restantes. Luego, ofrece un menú con 3
# opciones:
# 1. Ataque Pesado
# 2. Ráfaga Veloz (Requiere uso de for)
# 3. Curar
# • Validación del Menú: El programa debe pedir la opción al usuario. 1. Verificar que lo
# ingresado sea un número (.isdigit()).
# 2. Verificar que el número sea 1, 2 o 3.
# o Si falla alguna validación, mostrar mensaje de error y volver a pedir.
# Lógica de las Acciones:
# Acción A: Ataque Pesado (Opción 1)
# • • Calcula el daño final. Si la vida del enemigo es menor a 20 puntos, el jugador
# realiza un "Golpe Crítico" multiplicando su daño base por 1.5 (resultado float).
# • • Resta el daño a la vida del enemigo.
# • • Muestra un mensaje: "¡Atacaste al enemigo por X puntos de daño!"
# Acción B: Ráfaga Veloz (Opción 2)
# • • Esta acción realiza una serie de golpes rápidos. Debes implementar un bucle for.
# • • El bucle debe repetirse 3 veces (usando range).
# • • Dentro del bucle, en cada repetición: 1. Resta 5 puntos de daño a la vida del enemigo.
# • 2. Muestra el mensaje: " > Golpe conectado por 5 de daño".
# •
# Acción C: Curar (Opción 3)
# • • Si tienes pociones (> 0): Suma 30 puntos a tu vida y resta 1 poción.
# • • Si NO tienes pociones: Muestra "¡No quedan pociones!" y pierdes el turno (el
# enemigo ataca igual).
# Turno del Enemigo:
# Justo después de tu acción, el enemigo ataca automáticamente.
# • • Resta el daño base del enemigo (12) a tu vida.
# • • Muestra un mensaje: "¡El enemigo te atacó por 12 puntos de daño!"
# Paso 4: Fin del Juego
# Cuando el ciclo termine (porque la vida de alguno llegó a 0 o menos), debes evaluar:
# • • Si vida_jugador > 0: Mostrar "¡VICTORIA! [Nombre] ha ganado la batalla."
# • • Si vida_jugador <= 0: Mostrar "DERROTA. Has caído en combate." 

# nombre = input("Nombre del Gladiador: ")
# while not nombre.isalpha():
#     print("Error: Solo se permiten letras.")
#     nombre = input("Nombre del Gladiador: ")

# vida_jugador = 100       
# vida_enemigo = 100       
# pociones = 3            
# daño_pesado = 15        
# daño_enemigo = 12        
# turno_gladiador = True   

# while vida_jugador > 0 and vida_enemigo > 0:

#     # Estado actual
#     print("="*45)
#     print(f"  {nombre}:  {vida_jugador} HP  |  Pociones: {pociones}")
#     print(f"  Enemigo: {vida_enemigo} HP")
#     print("="*45)
#     print("  1. Ataque Pesado")
#     print("  2. Ráfaga Veloz")
#     print("  3. Curar")

#     # Validar opción del menú
#     opcion = input("\n  Tu acción: ")
#     while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
#         print("  Error: Ingresá 1, 2 o 3.")
#         opcion = input("  Tu acción: ")

#     # ── ACCIÓN 1: ATAQUE PESADO ─────────────────────────────────
#     if opcion == "1":
#         if vida_enemigo < 20:
#             daño_final = daño_pesado * 1.5   # float — golpe crítico
#             print(f"\n  ⚔️  ¡GOLPE CRÍTICO! Atacaste por {daño_final} puntos.")
#         else:
#             daño_final = daño_pesado          # int normal
#             print(f"\n  ⚔️  ¡Atacaste al enemigo por {daño_final} puntos de daño!")

#         vida_enemigo -= daño_final

#     # ── ACCIÓN 2: RÁFAGA VELOZ ──────────────────────────────────
#     elif opcion == "2":
#         print("\n  💨 ¡Ráfaga Veloz!")
#         for golpe in range(3):
#             vida_enemigo -= 5
#             print(f"   > Golpe conectado por 5 de daño.")
#         print(f"  Total: 15 puntos de daño.")

#     # ── ACCIÓN 3: CURAR ─────────────────────────────────────────
#     elif opcion == "3":
#         if pociones > 0:
#             vida_jugador += 30
#             pociones -= 1
#             if vida_jugador > 100:
#                 vida_jugador = 100
#             print(f"\n  🧪 Usaste una poción. Vida: {vida_jugador} HP. Pociones restantes: {pociones}.")
#         else:
#             print("\n  ❌ ¡No quedan pociones! Perdés el turno.")

#     # ── TURNO DEL ENEMIGO ───────────────────────────────────────
#     if vida_enemigo > 0:
#         vida_jugador -= daño_enemigo
#         print(f"  👹 ¡El enemigo te atacó por {daño_enemigo} puntos de daño!")

# # ── FIN DEL JUEGO ───────────────────────────────────────────────
# print("\n" + "="*45)
# if vida_jugador > 0:
#     print(f"  🏆 ¡VICTORIA! {nombre} ha ganado la batalla.")
# else:
#     print(f"  💀 DERROTA. Has caído en combate.")
# print("="*45)
