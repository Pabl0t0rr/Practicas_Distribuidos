import grpc
import calculadora_pb2
import calculadora_pb2_grpc

def menu():
    print("\n--- CALCULADORA gRPC ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Raíz cuadrada")
    print("6. Potencia")
    print("7. Factorial")
    print("8. Media")
    print("9. Máximo")
    print("10. Mínimo")
    print("0. Salir")

def pedir_lista():
    numeros = input("Introduce números separados por espacio: ")
    return list(map(float, numeros.split()))

def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = calculadora_pb2_grpc.CalculadoraStub(channel)

    while True:
        menu()
        opcion = input("Elige opción: ")

        try:
            if opcion == "1":
                a = float(input("A: "))
                b = float(input("B: "))
                r = stub.Suma(calculadora_pb2.Operacion(a=a, b=b))
                print("Resultado:", r.resultado)

            elif opcion == "2":
                a = float(input("A: "))
                b = float(input("B: "))
                r = stub.Resta(calculadora_pb2.Operacion(a=a, b=b))
                print("Resultado:", r.resultado)

            elif opcion == "3":
                a = float(input("A: "))
                b = float(input("B: "))
                r = stub.Multiplica(calculadora_pb2.Operacion(a=a, b=b))
                print("Resultado:", r.resultado)

            elif opcion == "4":
                a = float(input("A: "))
                b = float(input("B: "))
                r = stub.Divide(calculadora_pb2.Operacion(a=a, b=b))
                print("Resultado:", r.resultado)

            elif opcion == "5":
                n = float(input("Número: "))
                r = stub.Sqrt(calculadora_pb2.Numero(valor=n))
                print("Resultado:", r.resultado)

            elif opcion == "6":
                base = float(input("Base: "))
                exp = int(input("Exponente: "))
                r = stub.Pow(calculadora_pb2.Potencia(base=base, exponente=exp))
                print("Resultado:", r.resultado)

            elif opcion == "7":
                n = float(input("Número: "))
                r = stub.Factorial(calculadora_pb2.Numero(valor=n))
                print("Resultado:", r.resultado)

            elif opcion == "8":
                lista = pedir_lista()
                r = stub.Media(calculadora_pb2.ListaNumeros(numeros=lista))
                print("Resultado:", r.resultado)

            elif opcion == "9":
                lista = pedir_lista()
                r = stub.Maximo(calculadora_pb2.ListaNumeros(numeros=lista))
                print("Resultado:", r.resultado)

            elif opcion == "10":
                lista = pedir_lista()
                r = stub.Minimo(calculadora_pb2.ListaNumeros(numeros=lista))
                print("Resultado:", r.resultado)

            elif opcion == "0":
                break

        except grpc.RpcError as e:
            print("Error:", e.details())

if __name__ == "__main__":
    run()