import socket
import ssl

# --- CONFIGURATION ---
SERVER_IP = '10.30.200.183'  # Change this to your friend's (server) IP address
PORT = 5555

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
secure_sock = context.wrap_socket(sock, server_hostname=SERVER_IP)
secure_sock.connect((SERVER_IP, PORT))

print("Connected to server")

while True:
    msg = input("Enter command (UPDATE name score / GET / EXIT): ")

    if msg == "EXIT":
        break

    try:
        secure_sock.send(msg.encode())
        data = secure_sock.recv(4096).decode()
        if not data:
            print("Server closed connection.")
            break
        print(data)
    except (ConnectionResetError, BrokenPipeError):
        print("Lost connection to server.")
        break
    except Exception as e:
        print(f"An error occurred: {e}")
        break

secure_sock.close()
