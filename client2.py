import socket
import binascii

HOST = "127.0.0.1"
PORT = 5000

def crc16(text):
    return format(binascii.crc_hqx(text.encode(), 0xffff), "04X")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
packet = client.recv(1024).decode()
client.close()

data, method, incoming_control = packet.split("|")

if method == "CRC16":
    computed_control = crc16(data)
else:
    computed_control = "UNKNOWN"

print("Received Data:", data)
print("Method:", method)
print("Sent Check Bits:", incoming_control)
print("Computed Check Bits:", computed_control)

if incoming_control == computed_control:
    print("Status: DATA CORRECT")
else:
    print("Status: DATA CORRUPTED")
