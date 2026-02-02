import constants
from random import random
import sys

'''Fisier care mentine functiile comune in ambele module agent si manager'''

def prepare_PDU_packet(
                        community_string: str = None,
                        pdu_id: int = -1,
                        id_request: int = None,
                        oid = None,
                        value: str = None,
                        error_status: str = None,
                        error_index: str = None,
                        lowest_boundary: int = None, 
                        highest_boundary: int = None,
                        new_name: str = None)-> str:
    

    packet = constants.SNMP_VERSION +'|' \
           
    
    if community_string is not  None:
         packet += community_string + '|'
    else:
         packet += "PUBLIC" + '|'

    packet += str(pdu_id) + '|'
    
    if pdu_id == constants.PDU_ID.RESPONSE_ID.value:
        packet += str(id_request) + '|'
    else:
        if id_request is None:
            packet += str(int(random()* 1000) % 1000) + '|'
    if error_status is None:
            packet += str(constants.Error.noError.value) + '|'
    else:
            packet += str(error_status)+ '|' 

    
         


    if error_index is not None:
            packet += error_index + '|'
    else:
            packet += "-1" '|' 
    
    if oid is None:
        packet += 'undefined;'
    else:
        packet += str(oid)+ ';'
    
    if value is None:
        packet += 'undefined;'
    else:
        packet += str(value) + ';'
     

    if lowest_boundary is not  None:
        packet += str(lowest_boundary) + ';'
    else:
        packet += 'undefined;'

    if highest_boundary is not  None:
        packet += str(highest_boundary) + ';'
    else:
        packet += 'undefined;'

    if new_name is not None:
        packet += new_name + ''
    else:
        packet += 'undefined'

    
    return packet


def pack_tlv(tag, content):
        res = bytes([tag])
        length = len(content)
        if length <= 127:
            res += bytes([length])
        else:
            n = (length.bit_length() + 7) // 8
            res += bytes([0x80 | n]) + length.to_bytes(n, 'big')
        return res + content

def pack_int(val_str):
    try:
        val = int(val_str)
    except: val = 0
    num_bytes = (val.bit_length() // 8) + 1
    b = val.to_bytes(num_bytes, 'big', signed=True)
    return pack_tlv(constants.TAG.INTEGER.value, b)

def pack_oid(oid_str):
    if oid_str == 'undefined':
        return b'\x06\x01\x00'
    
    parts = [int(x) for x in oid_str.split('.')]
    encoded = bytearray([parts[0] * 40 + parts[1]])
    
    for p in parts[2:]:
        if p < 128:
            encoded.append(p)
        else:
            temp = []
            temp.append(p & 0x7f)
            while p > 127:
                p >>= 7
                temp.append((p & 0x7f) | 0x80)
            encoded.extend(reversed(temp))
    return pack_tlv(constants.TAG.OID.value, bytes(encoded))



def encoder_tlv(packet_prepare):
    parts = packet_prepare.split('|')
    header_parts = parts[:6] 
    data_parts = parts[6].split(';') 
    all_fields = header_parts + data_parts

    '''
    VarBind (OID si restul datelor concatenate) 
    payload_text= val;low;high;name
    '''
    payload_text = ";".join(all_fields[7:]) 
    val_bin = pack_tlv(constants.TAG.OCTET.value, payload_text.encode())
    oid_bin = pack_oid(all_fields[6])
    
    var_bind = pack_tlv(constants.TAG.SEQUENCE.value, oid_bin + val_bin)
    var_bind_list = pack_tlv(constants.TAG.SEQUENCE.value, var_bind)

    '''PDU (RequestID, ErrorStatus, ErrorIndex, VarBinds)'''
    pdu_header = pack_int(all_fields[3]) + pack_int(all_fields[4]) + pack_int(all_fields[5])
    
    try:
        pdu_type = int(all_fields[2])
    except:
        pdu_type = 0xA0
        
    pdu_complete = pack_tlv(pdu_type, pdu_header + var_bind_list)

    '''mesaj final (Version + Community + PDU)'''
    version_bin = pack_int(0)
    community_bin = pack_tlv(constants.TAG.OCTET.value, all_fields[1].encode())

    pachet_final = pack_tlv(constants.TAG.SEQUENCE.value, version_bin + community_bin + pdu_complete)

    if len(pachet_final) > 1024:
        #print(f"Eroare: Pachetul depaseste 1024 octeti ({len(pachet_final)})")
        return None

    return pachet_final



def decode_length(data, pos):
    """Extrage lungimea si returneaza (lungime, noua_pozitie)."""
    first_byte = data[pos]
    if not (first_byte & 0x80):
        return first_byte, pos + 1
    
    num_octets = first_byte & 0x7F
    length = int.from_bytes(data[pos + 1 : pos + 1 + num_octets], 'big')
    return length, pos + 1 + num_octets

def decode_tlv(data, pos):
    """Extrage Tag, Date si Pozitia urmatoare."""
    tag = data[pos]
    length, data_start = decode_length(data, pos + 1)
    value = data[data_start : data_start + length]
    return tag, value, data_start + length

def decode_int(data):
    """Transforma binarul inapoi in integer (gestioneaza numere negative)."""
    return int.from_bytes(data, 'big', signed=True)

def decode_oid(data):
    """Transforma binarul inapoi in string OID (ex: 1.3.6.1...)."""
    if not data: return "undefined"
    
    res = [data[0] // 40, data[0] % 40]
    pos = 1
    while pos < len(data):
        val = 0
        while True:
            byte = data[pos]
            val = (val << 7) | (byte & 0x7F)
            pos += 1
            if not (byte & 0x80):
                break
        res.append(val)
    return ".".join(map(str, res))

def decoder_tlv(binary_data):
    """
    Transforma binarul ASN.1 inapoi in formatul string:
    'versiune|comunitate|pdu_id|req_id|err_stat|err_idx|oid;val;low;high;name'
    """
    try:
        '''sequence principal'''
        tag, msg_content, _ = decode_tlv(binary_data, 0)
        
        '''version'''
        tag_v, val_v, pos = decode_tlv(msg_content, 0)
        version = "0000"
        
        '''community'''
        tag_c, val_c, pos = decode_tlv(msg_content, pos)
        community = val_c.decode()
        
        '''PDU (tag: 160, 161, 162)'''
        pdu_tag, pdu_content, _ = decode_tlv(msg_content, pos)
        pdu_id = str(pdu_tag)
        
        '''PDU header: ReqID, ErrorStatus, ErrorIndex'''
        t_id, v_id, p_pdu = decode_tlv(pdu_content, 0)
        req_id = str(decode_int(v_id))
        
        t_err, v_err, p_pdu = decode_tlv(pdu_content, p_pdu)
        err_stat = str(decode_int(v_err))
        
        t_idx, v_idx, p_pdu = decode_tlv(pdu_content, p_pdu)
        err_idx = str(decode_int(v_idx))
        
        _, vbind_list, _ = decode_tlv(pdu_content, p_pdu)
        _, vbind_single, _ = decode_tlv(vbind_list, 0)
        
        t_oid, v_oid, p_vbind = decode_tlv(vbind_single, 0)
        oid = decode_oid(v_oid)
        
        t_val, v_val, _ = decode_tlv(vbind_single, p_vbind)
        '''payload contine val;low;high;name'''
        payload = v_val.decode() if t_val == 0x04 else "undefined;undefined;undefined;undefined"
        
        '''formatul de return'''
        header = f"{version}|{community}|{pdu_id}|{req_id}|{err_stat}|{err_idx}"
        return f"{header}|{oid};{payload}"

    except Exception as e:
        print(f"Eroare la decodare binar: {e}")
        return None



def encode_trap_tlv(trap_string):
    """
    Transformă string-ul de trap în binar ASN.1 BER, 
    păstrând timestamp-ul ca OCTET STRING.
    """
    parts = trap_string.split('|')
    
    community = parts[0]
    agent_ip = parts[1]
    generic_trap = parts[2]
    specific_trap = parts[3] if parts[3] != 'None' else "0"
    timestamp_str = parts[4]
    oid_trap = parts[5]
    value_trap = parts[6]

    def pack_tlv(tag, content):
        res = bytes([tag])
        length = len(content)
        if length <= 127:
            res += bytes([length])
        else:
            n = (length.bit_length() + 7) // 8
            res += bytes([0x80 | n]) + length.to_bytes(n, 'big')
        return res + content

    def pack_int(val_str):
        val = int(val_str)
        num_bytes = (val.bit_length() // 8) + 1
        return pack_tlv(0x02, val.to_bytes(num_bytes, 'big', signed=True))

    def pack_ip(ip_str):
        octets = [int(o) for o in ip_str.split('.')]
        return pack_tlv(0x40, bytes(octets))

    def pack_oid(oid_str):
        if not oid_str or oid_str == 'None' or oid_str == 'undefined': 
            return b'\x06\x01\x00'
        parts = [int(x) for x in oid_str.split('.')]
        encoded = bytearray([parts[0] * 40 + parts[1]])
        for p in parts[2:]:
            if p < 128: encoded.append(p)
            else:
                temp = [p & 0x7f]
                while p > 127:
                    p >>= 7
                    temp.append((p & 0x7f) | 0x80)
                encoded.extend(reversed(temp))
        return pack_tlv(0x06, bytes(encoded))

    '''constructie pdu'''
    
    '''variable binding'''
    payload_val = str(value_trap).encode()
    val_bin = pack_tlv(0x04, payload_val)
    oid_bin = pack_oid(oid_trap)
    vbind = pack_tlv(0x30, oid_bin + val_bin)
    vbind_list = pack_tlv(0x30, vbind)

    '''trap header'''
    enterprise_oid = pack_oid("1.3.6.1.4.1.8072")
    agent_addr = pack_ip(agent_ip)
    generic = pack_int(generic_trap)
    specific = pack_int(specific_trap)
    
    time_stamp_bin = pack_tlv(0x04, timestamp_str.encode())

    trap_pdu = pack_tlv(0xA4, enterprise_oid + agent_addr + generic + specific + time_stamp_bin + vbind_list)

    '''mesaj final'''
    version_bin = pack_int(0)
    comm_bin = pack_tlv(0x04, community.encode())

    return pack_tlv(0x30, version_bin + comm_bin + trap_pdu)


def decode_trap_tlv(binary_data):
    """
    Decodeaza un pachet SNMP Trap (ASN.1 BER) si returneaza string-ul original:
    community|ip_agent|generic_trap|specific_trap|timestamp|oid|value
    """
    try:
        '''decodare sequence(mesajul SNMP)'''
        tag_msg, msg_content, _ = decode_tlv(binary_data, 0)
        
        '''decode versiune'''
        _, _, pos = decode_tlv(msg_content, 0)
        
        '''community (Octet String)'''
        _, val_community, pos = decode_tlv(msg_content, pos)
        community = val_community.decode()
        
        '''trap PDU (tag 0xA4)'''
        tag_trap, trap_content, _ = decode_tlv(msg_content, pos)
        if tag_trap != 0xA4:
            raise ValueError("Pachetul nu este un Trap valid (Tag lipsa 0xA4)")

        '''extragere Trap PDU'''
        '''enterprise OID'''
        _, val_enterprise, pos_p = decode_tlv(trap_content, 0)
        
        '''agent IP (Tag 0x40)'''
        tag_ip, val_ip, pos_p = decode_tlv(trap_content, pos_p)
        ip_agent = ".".join(map(str, val_ip))
        
        '''generic Trap (Integer)'''
        _, val_gen, pos_p = decode_tlv(trap_content, pos_p)
        generic_trap = str(decode_int(val_gen))
        
        '''specific Trap (Integer)'''
        _, val_spec, pos_p = decode_tlv(trap_content, pos_p)
        specific_trap = str(decode_int(val_spec))
        
        '''timeStamp (Octet String)'''
        tag_time, val_time, pos_p = decode_tlv(trap_content, pos_p)
        timestamp = val_time.decode() if tag_time == 0x04 else str(decode_int(val_time))
        
        '''variable Binding (OID + Value)'''
        _, vbind_list, _ = decode_tlv(trap_content, pos_p)
        _, vbind_single, _ = decode_tlv(vbind_list, 0)
        
        '''OID cu Trap'''
        _, val_oid, pos_v = decode_tlv(vbind_single, 0)
        oid = decode_oid(val_oid)
        
        '''valoare OID'''
        _, val_data, _ = decode_tlv(vbind_single, pos_v)
        value = val_data.decode()

        '''asamblarea finală'''
        return f"{community}|{ip_agent}|{generic_trap}|{specific_trap}|{timestamp}|{oid}|{value}"

    except Exception as e:
        print(f"[ERRORE DECODER TRAP] {e}")
        return None