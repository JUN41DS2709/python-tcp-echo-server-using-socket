import socket
import subprocess

s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
print("connecting....")

s.connect(("127.0.0.1",8888))

print("connection succesfull......")

while  True:
        data = (s.recv(1024)).decode()
        print(f"Recieved: {data}")
        if data == "exit":
                break
        output = data
        s.send(output.encode())

client.close()
socket.close()
