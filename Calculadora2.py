import math
while True:
        print("----CALCULADORA----")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicacio")
        print("4. Divisio")
        print("5. Equacio de primer grau")
        print("6. Equacio de segon grau")
        print("7. Funcions")
        print("8. Geometria")
        print("9. Sortir")

        opcio = input("Escriu que vol fer: ")

        if opcio == "1":
                print("----Suma----")
                numero1 = (input("Primer número: "))
                numero2 = (input("Segon número: "))

                numero1 = int(numero1)
                numero2 = int(numero2)  
                suma = numero1 + numero2
                print("solucio:",suma)

             

        elif opcio == "2":
                print("----Resta----")
                numero1 = (input("Primer número: "))
                numero2 = (input("Segon número: "))

                numero1 = int(numero1)
                numero2 = int(numero2)
                resta = numero1 - numero2
                print("solucio:",resta)

            
        elif opcio == "3":
                print("----Multiplicacio----")
                numero1 = (input("Primer número: "))
                numero2 = (input("Segon número: "))

                numero1 = int(numero1)
                numero2 = int(numero2)
                multiplicacio = numero1 * numero2
                print("solucio:",multiplicacio)

            
        elif opcio == "4":
                print("----Divisio----")
                numero1 = (input("Primer número: "))
                numero2 = (input("Segon número: "))

                numero1 = int(numero1)
                numero2 = int(numero2)
                divisio = numero1 / numero2
                print("solucio:",divisio)

            
        elif opcio == "5":
            
                while True:
                    print("----Equacions de primer grau----")
                    print("1. Ax + b = 0")
                    print("2. Ax + b = c")
                    print("3. Ax = b")
                    print("4. Tornar menu")

                    opcio = input("Escriu que vol fer: ")

                    if opcio == "1":
                        ax = (input("Valor de a: "))
                        b = (input("Valor de b: "))

                        ax = int(ax)
                        b = int(b)

                        Solucio = -b / ax
                        print("x =", Solucio)

                    elif opcio == "2":
                        ax = (input("valor de a : "))
                        b = (input("valor de b : "))
                        c = (input("valor de c : "))

                        ax = int(ax)
                        b = int(b)  
                        c = int(c)

                        solucio = (c - b) / ax
                        print("x =", solucio)

                    elif opcio == "3":
                        ax = (input("valor de a : "))
                        b = (input("valor de b : "))

                        ax = int(ax)
                        b = int(b)

                        solucio = b / ax
                        print("x =", solucio)

                    elif opcio == "4":
                        break
            

        elif opcio == "6":
            
                while True:
                    print("----Equacions de segon grau----")
                    print("1. Ax2 + Bx + C = 0")
                    print("2. Ax2 + Bx = 0")
                    print("3. Ax2 + C = 0")
                    print("4. Tornar menu")

                    Opcio = input("Escriu que vol fer: ")

                    if Opcio == "1":             
                         A = (input("Valor de A: "))
                         B= (input("Valor de B: "))
                         C = (input("Valor de C: "))

                         A = int(A)
                         B = int(B)
                         C = int(C)
                         D = B ** 2 - 4 * A * C
                         if D < 0:
                             print("No hi ha solucions reals.")
                             print("Solucions complexes:")
                             real = -B / (2 * A)
                             imagina = math.sqrt(-D) / (2 * A)
                             print("x1 =", real, "+", imagina, "i")
                             print("x2 =", real, "-", imagina, "i")
                         elif D == 0:
                             x = -B / (2 * A)
                             print("Una solucio:", x)
                         else:
                             x1 = (-B + math.sqrt(D)) / (2 * A)
                             x2 = (-B - math.sqrt(D)) / (2 * A)
                             print("Dues solucions:", x1, "i", x2)
                    elif Opcio == "2":
                        A=(input("valor de A:"))
                        B=(input("valor de B:"))

                        A = int(A)
                        B = int(B)

                        x1 = 0
                        x2 = -B / A
                        print("Dues solucions:", x1, "i", x2)
                    elif Opcio == "3":
                        A=(input("valor de A:"))
                        C=(input("valor de C:"))

                        A = int(A)
                        C = int(C)
                        D = (- C) / A
                        if D < 0:
                            print("No hi ha solucions reals.")
                            print("Solucions complexes:")
                            real = 0
                            imagina = math.sqrt(-D)
                            print("x1 =", real, "+", imagina, "i")
                            print("x2 =", real, "-", imagina, "i")
                        else:

                            x1 = math.sqrt(D)
                            x2 = -math.sqrt(D)
                            print("x1 =", x1)
                            print("x2 =", x2)
                    elif Opcio == "4":
                        break
            
        
        elif opcio == "7":
            
                while True:
                    print("----Funcions----")
                    print("1. f(X) = Ax + B")
                    print("2. Tornar menu")

                    opcio = input("Escriu que vol fer: ")

                    if opcio == "1":
                        A = (input("Valor de A: "))
                        B = (input("Valor de B: "))
                        X = (input("Valor de X: "))

                        A = int(A)
                        B = int(B)
                        X = int(X)
                        resultat = A * X + B

                        print("f(x) =", resultat)

                    elif opcio == "2":
                        break
            
        elif opcio == "8":
            
                while True:
                    print("----Area----")
                    print("1. Area del rectangle")
                    print("2. Area del triangle")
                    print("3. Area del cercle")
                    print("4. Pitagoras")
                    print("5. Tornar menu")

                    opcio = input("Escriu que vol fer: ")

                    if opcio == "1":
                        base = (input("Base: "))
                        altura = (input("Altura: "))

                        base = int(base)
                        altura = int(altura)

                        area = base * altura
                        print("Area:", area)

                    elif opcio == "2":
                        base = (input("Base: "))
                        altura = (input("Altura: "))

                        base = int(base)
                        altura = int(altura)

                        area = base * altura / 2
                        print("Area:", area)

                    elif opcio == "3":
                        radi = (input("Radi: "))

                        radi = int(radi)

                        area = math.pi * radi ** 2
                        print("Area:", area)

                    elif opcio == "4":
                        while True:
                            print("----Pitagoras----")
                            print("1. Calcular la Hipotenusa")
                            print("2. Calcular el catet")
                            print("3. Calcular l'oposat")
                            print("4. Tornar menu")

                            opcio = input("Escriu que vol fer: ")

                            if opcio == "1":
                                catet = (input("Valor del catet: "))
                                oposat = (input("Valor del oposat: "))

                                catet = int(catet)
                                oposat = int(oposat)

                                hipotenusa = math.sqrt(catet ** 2 + oposat ** 2)
                                print("Hipotenusa:", hipotenusa)

                            elif opcio == "2":
                                hipotenusa = (input("Valor de la hipotenusa: "))
                                oposat = (input("Valor del oposat: "))

                                hipotenusa = int(hipotenusa)
                                oposat = int(oposat)

                                catet = math.sqrt(hipotenusa ** 2 - oposat ** 2)
                                print("Catet:", catet)

                            elif opcio == "3":
                                hipotenusa = (input("Valor de la hipotenusa: "))
                                catet = (input("Valor del catet: "))

                                hipotenusa = int(hipotenusa)
                                catet = int(catet)

                                oposat = math.sqrt(hipotenusa ** 2 - catet ** 2)
                                print("Oposat:", oposat)

                            elif opcio == "4":
                                break

                    elif opcio == "5":
                        break
            
        elif opcio == "9":
            print("Sortir")
            break
