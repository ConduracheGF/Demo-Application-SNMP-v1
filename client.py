import common_functions
import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# 0xA0 = GET_REQUEST

# 1. Obtii string-ul din functia ta (pe care ai vrut sa o lasi asa)
string_pachet = common_functions.prepare_PDU_packet(
    community_string="PUBLIC",
    pdu_id=162,
    id_request=78,
    oid="1.3.6.1.1.1.0",
    value="200°",
    lowest_boundary=10,
    highest_boundary=95,
    new_name="agent_test"
)

# 2. Codifici in binar ASN.1
binar_final = common_functions.encoder_tlv(string_pachet)

# 3. Trimiti pe retea
if binar_final:
    # sock.sendto(binar_final, (IP, PORT))
    print(f"Pachet trimis! Lungime: {len(binar_final)} octeti.")
    print(f"Hex: {binar_final.hex().upper()}")


if len(binar_final) <= 1024:
    print(type(binar_final))
    sock.sendto(binar_final, ('127.0.0.1', 5005))