import grpc
from concurrent import futures
import math
import calculadora_pb2
import calculadora_pb2_grpc

class CalculadoraServicer(calculadora_pb2_grpc.CalculadoraServicer):

    def Suma(self, request, context):
        return calculadora_pb2.Resultado(resultado=request.a + request.b)

    def Resta(self, request, context):
        return calculadora_pb2.Resultado(resultado=request.a - request.b)

    def Multiplica(self, request, context):
        return calculadora_pb2.Resultado(resultado=request.a * request.b)

    def Divide(self, request, context):
        if request.b == 0:
            context.set_details("División por 0")
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            return calculadora_pb2.Resultado()
        return calculadora_pb2.Resultado(resultado=request.a / request.b)

    def Sqrt(self, request, context):
        return calculadora_pb2.Resultado(resultado=math.sqrt(request.valor))

    def Pow(self, request, context):
        if request.exponente < 0:
            context.set_details("Exponente negativo no permitido")
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            return calculadora_pb2.Resultado()
        return calculadora_pb2.Resultado(resultado=request.base ** request.exponente)

    def Factorial(self, request, context):
        n = int(request.valor)
        if n < 0:
            context.set_details("Número negativo no permitido")
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            return calculadora_pb2.Resultado()
        result = 1
        for i in range(1, n + 1):
            result *= i
        return calculadora_pb2.Resultado(resultado=result)

    def Media(self, request, context):
        if len(request.numeros) == 0:
            return calculadora_pb2.Resultado(resultado=0)
        return calculadora_pb2.Resultado(resultado=sum(request.numeros) / len(request.numeros))

    def Maximo(self, request, context):
        return calculadora_pb2.Resultado(resultado=max(request.numeros))

    def Minimo(self, request, context):
        return calculadora_pb2.Resultado(resultado=min(request.numeros))


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    calculadora_pb2_grpc.add_CalculadoraServicer_to_server(
        CalculadoraServicer(), server
    )
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Servidor corriendo en puerto 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()