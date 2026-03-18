import grpc
from concurrent import futures
import time

# Import the generated classes
import greeting_pb2
import greeting_pb2_grpc

# Define the server class by inheriting from the generated Servicer
class GreeterServicer(greeting_pb2_grpc.GreeterServicer):
    def SayHello(self, request, context):
        # Handle the incoming request and return a response
        response_message = f"Hello, {request.name}!"
        return greeting_pb2.GreetResponse(message=response_message)

# Function to start the gRPC server
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    greeting_pb2_grpc.add_GreeterServicer_to_server(GreeterServicer(), server)
    server.add_insecure_port('[::]:50051')  # Server listens on port 50051
    server.start()
    print("gRPC server is running on port 50051...")
    try:
        while True:
            time.sleep(86400)  # Keeps the server running for 1 day
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == '__main__':
    serve()