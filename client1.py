import socket
import binascii

HOST = "127.0.0.1"
PORT = 5000

def crc16(text):
    return format(binascii.crc_hqx(text.encode(), 0xffff), "04X")

data = input("Gönderilecek veri: ")

method = "CRC16"
control = crc16(data)

packet = f"{data}|{method}|{control}"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
client.send(packet.encode())
client.close()

print("Gönderildi:", packet)
