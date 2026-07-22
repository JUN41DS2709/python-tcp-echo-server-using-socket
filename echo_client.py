import socket

# creating a socket
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET , socket.SO_REUSEADDR ,1)
s.bind(("127.0.0.1",8888))
print("listening at port 8888.....")
s.listen(1)
client,addr = s.accept()
print("Connected to the server ")


while True:
        cmd = input("Enter Message ")
        client.send(cmd.encode())
        if cmd =="exit":
                break
        output = (client.recv(1024)).decode()
        print(f"Echo: {output}")
