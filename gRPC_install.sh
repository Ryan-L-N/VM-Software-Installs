sudo apt update
sudo apt install -y protobuf-compiler

#Verify Install
protoc --version

#Install Libraries
pip3 install grpcio grpcio-tools



#Generate gRPC code 
# python3 -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. greeting.proto