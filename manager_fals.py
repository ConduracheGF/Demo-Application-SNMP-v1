import socket
import common_functions
import constants

if __name__ == '__main__':
    malicious_socket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
    malicious_packet = common_functions.prepare_PDU_packet(
        community_string="FALS",
        pdu_id=constants.PDU_ID.GET_REQUEST_ID.value,
        oid=constants.OID.SYSNAME_OID.value,
    )
    malicious_socket.sendto(malicious_packet.encode(), ('127.0.0.1', 5020))

    