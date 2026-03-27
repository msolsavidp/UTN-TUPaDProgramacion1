# 1
# edad = int(input('Inserte su edad: '))

# print('Es mayor de edad') if (edad >= 18) else print('Es menor de edad')

#2
# nota = int(input('Inserte la nota obtenida: '))

# print('Aprobado') if (nota >= 6) else print('Desaprobado')

#3
# numero = int(input('Inserte un numero par: '))

# print('Ha ingreado un numero par') if (numero%2 == 0) and (numero != 0) else print('Ingrese un numero par')

# 4
# edad = int(input('Inserte su edad: '))

# if (edad < 12) : print('Niño') 
# elif (edad >= 12) and (edad < 18) : print('Adolescente')
# elif (edad >= 18) and (edad < 30) : print('Adulto joven')
# else : print('Adulto')

#5
# password = input('Ingrese su contraseña: ')
# password_length = len(password)

# print('Ha ingresado una contraseña correcta' if (password_length > 8 and password_length < 14) else 'Por favor, ingrese una contraseña de entre 8 y 14 caracteres')

# 6
# consumo = int(input('Inserte su consumo en kWh: '))

# if (consumo < 150) : print('Consumo bajo') 
# elif (consumo >= 150) and (consumo < 300) : print('Consumo medio')
# elif (consumo >= 300) : print('Consumo alto')
# elif (consumo > 500) : print('Considere medidas de ahorro energético')

#7
# string = input('ingrese su frase:')

# if string.endswith(('a', 'e', 'i', 'o', 'u')) : print(f'{string}!')
# else : print(string)

# 8
# nombre = input('ingrese su nombre:')
# opcion = int(input('ingrese un numero entre el 1 y el 3: '))

# if opcion > 0 and opcion < 4 :
#     if opcion == 1 : print(nombre.upper())
#     elif opcion == 2 : print(nombre.lower())
#     else : print(nombre.title())
# else : print('Ingrese un numero entre el 1 y el 3')

# 9
# magnitud = float(input('ingrese nivel:'))

# if magnitud < 3 : print('Muy leve')
# if magnitud >= 3 and magnitud <= 4 : print('Leve')
# if magnitud >= 4 and magnitud < 5 : print('Moderado')
# if magnitud >= 5 and magnitud < 6 : print('Fuerte')
# if magnitud >= 6 and magnitud < 7 : print('Muy Fuerte')
# if magnitud >= 7 : print('Extremo')

# 10
hemisferio = input('En que hemisferio esta? (N/S):')
mes = int(input('En que mes esta? (en numero): '))
dia = int(input('En que dia esta?: '))


try:
    if hemisferio == 'N' or 'S' :
        if hemisferio == 'N' :
            if mes > 0 and mes < 3 : print('Invierno')
            elif (mes == 3) :
                if dia < 21 : print('Invierno')
                else : print('Primavera')
            elif mes > 3 and mes < 6 : print ('Primavera')
            elif (mes == 6) :
                if dia < 21 : print('Primavera')
                else : print('Verano')
            elif mes > 6 and mes < 9 : print ('Verano')
            elif (mes == 9) :
                if dia < 23 : print('Verano')
                else : print('Otoño')
            elif mes > 9 and mes < 12 : print ('Otoño')
            elif (mes == 12) :
                if dia < 21 : print('Otoño')
                else : print('Invierno')
        elif hemisferio == 'S' :
            if mes > 0 and mes < 3 : print('Verano')
            elif (mes == 3) :
                if dia < 21 : print('Verano')
                else : print('Otoño')
            elif mes > 3 and mes < 6 : print ('Otoño')
            elif (mes == 6) :
                if dia < 21 : print('Otoño')
                else : print('Invierno')
            elif mes > 6 and mes < 9 : print ('Invierno')
            elif (mes == 9) :
                if dia < 23 : print('Invierno')
                else : print('Primavera')
            elif mes > 9 and mes < 12 : print ('Primavera')
            elif (mes == 12) :
                if dia < 21 : print('Primavera')
                else : print('Verano')
            
except:
    print('Tenes que elegir N o S')