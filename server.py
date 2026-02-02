import common_functions
import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('127.0.0.1', 5005))
raw_data, addr = sock.recvfrom(1024)
date_utile = common_functions.decoder_tlv(raw_data)
print(date_utile)