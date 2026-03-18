import grpc

# Import the generated classes
import greeting_pb2
import greeting_pb2_grpc

# Function to send a request to the gRPC server
def run():
    # Establish a channel with the server
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = greeting_pb2_grpc.GreeterStub(channel)  # Create a stub (client)
        
        # Create a request with a name
        name = input("Enter your name: ")
        request = greeting_pb2.GreetRequest(name=name)
        
        # Send the request and receive a response
        response = stub.SayHello(request)
        
        # Print the server's response
        print(f"Server response: {response.message}")

if __name__ == '__main__':
    run()