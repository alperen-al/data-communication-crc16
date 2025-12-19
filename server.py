import socket
import random

HOST = "127.0.0.1"
PORT = 5000

def corrupt_data(data):
    if len(data) == 0:
        return data
    i = random.randint(0, len(data) - 1)
    return data[:i] + chr(random.randint(65, 90)) + data[i+1:]

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(2)

print("Server çalışıyor...")

# Client1 bağlantısı (gönderici)
conn1, _ = server.accept()
packet = conn1.recv(1024).decode()
print("Client1 gönderdi:", packet)

data, method, control = packet.split("|")
corrupted = corrupt_data(data)
new_packet = f"{corrupted}|{method}|{control}"

# Client2 bağlantısı (alıcı)
conn2, _ = server.accept()
conn2.send(new_packet.encode())

conn1.close()
conn2.close()
server.close()
