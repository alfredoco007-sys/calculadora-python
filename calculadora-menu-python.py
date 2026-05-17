def pedir_num(mensaje):
     return float(input(mensaje))

def suma():
     num1=pedir_num("primer numero: ")
     num2=pedir_num("segundo numero: ")
     print("el resultado es", num1+num2)

def resta():
     num1=pedir_num("primer numero: ")
     num2=pedir_num("segundo numero: ")
     print("el resultado es", num1-num2)

def multi():
     num1=pedir_num("primer numero: ")
     num2=pedir_num("segundo numero: ")
     print("el resultado es", num1*num2)

def div():
     num1=pedir_num("primer numero: ")
     num2=pedir_num("segundo numero: ")

     if num2==0:
        print("no se puede dividir entre 0")
     else:
        print("el resultado es:", num1/num2)

while True: 
    print("calculadora")
    print("1.sumar")
    print("2.restar")
    print("3.dividir")
    print("4.multiplicar")
    print("5.salir")
    opcion=int(input("que quieres hacer?"))

    if opcion==1:
        suma()

    elif opcion==2:
        resta()
    
    elif opcion==3:
        div()

    elif opcion==4:
        multi()

    elif opcion==5:
         print("saliendo...")
         break
    else:
        print("opcion no valida")