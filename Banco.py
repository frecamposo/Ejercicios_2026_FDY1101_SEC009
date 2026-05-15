saldoInicial=5000000
total_giros=0
total_depositos=0
ciclo= True
while ciclo:
    print('''
          Sistema Bancario
          1) Girar
          2) Depositar
          3) Estado de Cuenta
          4) Salir
          ''')
    try:
        op=int(input("Seleccione:"))
        match op:
            case 1:
                print("Girar Dinero")
                while True:
                    try:
                        giro=int(input("Ingrese monto a girar:"))
                        if giro>=5000:
                            break
                        else:
                            print("ingrese un valor mayor o igual a 5000")
                    except ValueError:
                        print("ingrese numeros ")
                if saldoInicial>=giro:
                    saldoInicial = saldoInicial - giro
                    total_giros=total_giros+giro
                    print(f"Giro:{giro}")
                    print(f"Nuevo Saldo:{saldoInicial}")
                else:
                    print(f"saldo insuficiente, tiene solo {saldoInicial}")
                    
            case 2:
                print("Depositar Dinero")
                while True:
                    try:
                        deposito=int(input("Ingrese Monto a Depositar:"))
                        if deposito>=1000 and deposito<=300000:
                            break
                        else:
                            print("limite de deposito entre 1000 y 300000")
                    except:
                        print("ingrese numeros")
                saldoInicial=saldoInicial+deposito
                total_depositos=total_depositos+deposito
            case 3:
                print("Estado de Cuenta")
                print(f"Saldo    :{saldoInicial}")
                print(f"Depositos:{total_depositos}")
                print(f"Giros    :{total_giros}")
            case 4:
                ciclo= False
            case _:
                print("Opcion Incorrecta")
    except ValueError:
        print("debe ingresar un numero")