import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))
server.listen(1)

print("Echo Server is waiting for client...")

conn, addr = server.accept()
print("Client connected:", addr)

while True:
    message = conn.recv(1024).decode()

    if not message or message.lower() == "exit":
        print("Client disconnected")
        break

    print("Client:", message)
    conn.send(message.encode())

conn.close()
server.close()