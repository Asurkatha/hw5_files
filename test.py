import socket

def main():
    client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_sock.connect(("localhost", 2222))

    print(client_sock.recv(256).decode())  # Receive greeting from the server
   # client_sock.send(b"This is a test message\n")  # Send a message to the server

    #client_sock.close()

if __name__ == "__main__":
    main()
