while (True):
    try:
        print("\n--- MENU ---")
        print("1. Calcular MCD de dos números")
        print("2. Crear una cadena repetidad N veces")
        print("3. Calcular el factorial de un número")
        print("4. Convertir un número decimal a Binario")
        print("5. Salir")
        op = int(input("Ingrese una opción para continuar:  "))

        if op == 1:
          def CalculoMCD(num1, num2):
              residuo = num1 % num2
              if residuo == 0:
                  return print(f"El maximo común divisor es: {num2}")
              else:
                  return CalculoMCD(num2, residuo)

          print("\nCalculo de MCD")
          while True:
              num1prueba = (input("Ingrese el primer Número:  "))
              num1=int(num1prueba)
              if num1 == num1prueba :
                  print("Se ha guardado exitosamente")
                  num2prueba = (input("Ingrese el segundo Número:  "))
                  num2=int(num2prueba)
                  if num1 == num1prueba:
                      print("Se ha guardado exitosamente")
                      break
                  else:
                      print("\nError: Ha no ha ingresado un entero")
              else:
                  print("\nError: Ha no ha ingresado un entero")


          CalculoMCD(num1, num2)
        elif op == 2:
         def Cadena(palabra, veces):
            if veces == 0:
                return 0
            else:
                print(palabra)
                Cadena(palabra, veces - 1)

         Pa = input("Ingrese la palabra que quieres repetir:  ")
         times = int(input("Ingrese las veces que lo quieras repetir:  "))
         Cadena(Pa, times)

        elif op == 3:
            def factorial(num):
                if num == 1:
                    return 1
                else:
                    return num*factorial(num - 1)
            numero=int(input("Ingrese el número que desee ver el factorial:  "))
            print(factorial(numero))

        elif op == 4:
           binariolista = []
           def Convertir(num):
              div = int(num / 2)
              re =num % 2
              binariolista.append(re)
              if div == 1:
                  binariolista.append(div)
                  binariolista.reverse()
                  print(binariolista)

              else:

                    return Convertir(div)

           number = int(input("Ingrese el Número a convertir:  "))
           Convertir(number)

        elif op == 5:
            break
        else:
            print("\nIngrese una opcion valida")
    except TypeError:
        print("\nHa ingresado datos no validos (Error de formato)")
    except ValueError:
        print("\nEl valor ingresado no es valido ")
    except KeyboardInterrupt:
        print("\nHa interrumpido el programa presionado teclas")
    except Exception as a:
        print(f"\nHa ocurrido un error:{a}")