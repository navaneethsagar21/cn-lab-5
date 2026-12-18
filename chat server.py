import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 6000))

reader = client.makefile("r")

print(reader.readline().strip())

name = input("Enter your name: ")
client.sendall((name + "\n").encode())

print("Connected to Group Chat!")
print("Type exit to leave.")

def receive_messages():
    while True:
        try:
            message = reader.readline()

            if not message:
                print("Server disconnected")
                break

            print("\n" + message.strip())

        except:
            break

thread = threading.Thread(target=receive_messages)
thread.daemon = True
thread.start()

while True:
    message = input()

    client.sendall((message + "\n").encode())

    if message.lower() == "exit":
        break

client.close()
print("Disconnected from Group Chat")