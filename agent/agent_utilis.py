import resolve_functions 
import trap
import extractiong_oids as extracting
import socket
import sys
import signal
import asyncio
sys.path.append("..")
import constants
import common_functions

oids = [] #"""o structura de date care mentine fiecare oid a agentului"""

MAXIMUM_LENGTH_MESSAGE = 1024

'''In acest fisier se afla logica principala a agentului
    de la mometul initializarii vectorului oids, 
    la cum trateaza mesajele primite de la manager
    si cum le trimite la acesta. In functia main_agent 
    avem modul cum este structurat agentul pe partea de mesaje PDU '''

'''O structura de date care mentine limietele
    fiecarui oid pentru activarea TRAP-ULUI'''




def init_oids(name_agent: str):
    
    '''Functie care initializeaza oids cu fiecare oid al agentului, 
        functia care este apeleata in momentul deschiderii agentului '''
    
    oids.append(name_agent)
    oids.append([str(extracting.extract_temperature_calculator(0)) + " °C",
                 str(extracting.extract_temperature_calculator(1)) + " K",
                 str(extracting.extract_temperature_calculator(2)) + " °F"
                ])
    oids.append(str(extracting.extract_cpu_usage()) + " %")
    oids.append(str(extracting.extract_ram_usage()) + " %")
    oids.append(str(extracting.extract_memory_usage()) + " %")
    oids.append(str(extracting.extract_battery())+ " %")
    oids.append(str(extracting.extract_uptime()))





def parse_message(message: str)-> list:
    
    '''Functie care are rolul sa parseze mesajul pe care il primeste'''
    
    important_mesaage = message.split('|')
    return important_mesaage



async def receive_message_from_manager(socket: socket.socket)->tuple:
    
    '''Functie care capteaza mesajul de la manager'''

    loop = asyncio.get_running_loop()
    
    mesaj_asn1, addr = await loop.sock_recvfrom(socket, 1024)
    raw_message = common_functions.decoder_tlv(mesaj_asn1)

    #print(f"[Debug] receive_message_from_manager {raw_message}")
    return raw_message, addr




async def sent_to_manager(message: str, socket_agent: socket.socket, ip_manager:str, port_manager: str):
    
    '''Functia care inglobeaza logica de transmitere a mesajelor de tip PDU catre manager.'''

    loop = asyncio.get_running_loop()
    #print(f" sent_to_manager laiefhoiaeshg[ia'{message}")
    ##bytes_transmit = message.encode()
    await loop.sock_sendto(socket_agent, message, (ip_manager, port_manager))



def setup_shutdown(loop: asyncio.BaseEventLoop, sock: socket.socket, agent_name, port_manager, ip_manager):
    def handle_exit():
        #print("[AGENT] Semnal Ctrl+C detectat! Trimitere pachet de deconectare\n")

        try:
            '''pachet trap tip LINK DOWN'''
            exit_packet = trap.prepare_trap_packet(
                generic_trap= constants.TRAP_KINDS.TRAP_LINK_DOWN.value,
                specific_trap= None, 
                timestamp=extracting.extract_uptime(),
                oid = constants.OID.SYSNAME_OID.value,
                value =  oids[constants.INDEX_OID.NAME_INDEX.value]
            )
            packet_binar = common_functions.encode_trap_tlv(exit_packet)

            '''trimitem pachetul la manager, port 162 de trapuri'''
            sock.sendto(packet_binar, (ip_manager, port_manager))
            #print("[AGENT] Pachet trimis cu succes catre manager!\n")
        except Exception as e:
            print(f"[AGENT] Eroare la trimiterea pachetului: {e}")
        finally:
            '''oprim loop pentru a iesi din program'''
            loop.stop()
            #print("[AGENT] Shutdown complet.\n")
            sys.exit(0)
        '''SIGINT (CTRL + C)'''
    loop.add_signal_handler(signal.SIGINT, handle_exit)


async def main_agent(conexiune_pdu: socket.socket, conexiune_trap: socket.socket, ip_manager: str, port_manager: str):

    '''Logica principala a agentului'''    
    #print(f"Inainte de bucla main_agent")
    global oids
    
    '''logica de inchidere a agentului prin SIGINT'''
    loop = asyncio.get_running_loop()

    
    agent_name = oids[0]
    setup_shutdown(loop, conexiune_trap, agent_name, port_manager + 1, ip_manager )
    #print("[AGENT] Apasa CTRL+C pentru a iesi.")

    while True:
        '''resetam statusul de eroare'''
        new_error_status = str(constants.Error.noError.value)
        
        mesaj_de_la_manager, addr = await receive_message_from_manager(conexiune_pdu)
        
        
        '''parsare header | 
        se obtine: [Ver, Comm, Type, ReqID, Err, ErrIdx, "OID;Val;Low;High;Name"]'''

        mesaj_spart_dupa_bara_verticala = parse_message(message=mesaj_de_la_manager)
        
        #print(f"[DEBUG] Header Parts: {mesaj_spart_dupa_bara_verticala}")

        '''validare lungime minima(macar headerul să fie întreg)'''
        if len(mesaj_spart_dupa_bara_verticala) < 7:
            #print("[Error] Pachet incomplet primit")
            continue
        
        if mesaj_spart_dupa_bara_verticala[constants.INDEX_PDU_PACKET.COMMUNITY_STRING.value] != constants.COMMUNITY_STRING:
            await trap.trap_auth_failure(conexiune_trap, ip_manager, port_manager + 1)
            continue
        '''extragere header'''
        pdu_type_received = mesaj_spart_dupa_bara_verticala[constants.INDEX_PDU_PACKET.PDU_TYPE.value]
        
        try:
            incoming_req_id = int(mesaj_spart_dupa_bara_verticala[constants.INDEX_PDU_PACKET.REQUEST_ID.value])
        except ValueError:
            incoming_req_id = 0

        '''extragere payload (partea cu ; )'''
        payload_blob = mesaj_spart_dupa_bara_verticala[6] 
        payload_parts = payload_blob.split(';')
        
        '''OID'''
        target_oid = payload_parts[0] if len(payload_parts) > 0 else "undefined"

        message = None

        #LOGICA GET REQUEST
        if pdu_type_received == str(constants.PDU_ID.GET_REQUEST_ID.value):
            info = resolve_functions.resolve_request(target_oid)

            if info[1] == "undefined":
                #print(f" debug pentru pachete pdu va rog sa ma bagati si pe mine i grupul vostru{incoming_req_id}")
                new_error_status = str(constants.Error.noSuchName.value)
                message = common_functions.prepare_PDU_packet(
                    pdu_id = constants.PDU_ID.RESPONSE_ID.value,
                    id_request = incoming_req_id,
                    oid = info[0],
                    value = info[1],
                    error_status = new_error_status,
                    error_index = str(constants.INDEX_PDU_PACKET.VALUE.value)
                )
                #print(message)
            else:
                '''info[0] = OID, info[1] = Valoare'''
                '''backresponse'''
                if info[0] == constants.OID.SYSNAME_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0"
                    )
                elif info[0] == constants.OID.TEMPERATURE_CELSIUS_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0",
                        lowest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[info[0]][0],
                        highest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[info[0]][1]
                    )
                elif info[0] == constants.OID.TEMPERATURE_KELVIN_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0",
                        lowest_boundary=extracting.convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][0], 1),
                        highest_boundary=extracting.convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][1], 1)
                    )
                elif info[0] == constants.OID.TEMPERATURE_FAHRENHEIT_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0",
                        lowest_boundary=extracting.convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][0], 2),
                        highest_boundary=extracting.convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][1], 2)
                    )
                elif info[0] == constants.OID.CPU_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0",
                        highest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[info[0]][0]
                    )
                elif info[0] == constants.OID.RAM_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0",
                        highest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[info[0]][0]
                    )
                elif info[0] == constants.OID.MEMORY_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0",
                        highest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[info[0]][0]
                    )
                elif info[0] == constants.OID.BATTERY_OID.value:
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid=info[0],
                        value=info[1],
                        error_status=new_error_status,
                        error_index="0",
                        lowest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[info[0]][0]
                    )
                
                
                    
                
                if len(message) > MAXIMUM_LENGTH_MESSAGE:
                    new_error_status = str(constants.Error.tooBig.value)
                    message = common_functions.prepare_PDU_packet(
                        pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                        id_request=incoming_req_id,
                        oid = None,
                        value = None,
                        error_status = new_error_status,
                        error_index = "0"
                    )
           
        #LOGICA SET REQUEST
        elif pdu_type_received == str(constants.PDU_ID.SET_REQUEST_ID.value):
            resolve_functions.resolve_set_request(mesaj_spart_dupa_bara_verticala)
            
            if constants.OID.SYSNAME_OID.value == target_oid:
                '''SysName'''
                message = common_functions.prepare_PDU_packet(
                    pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                    id_request=incoming_req_id,
                    oid=target_oid,
                    new_name=oids[constants.INDEX_OID.NAME_INDEX.value], # Trimitem noul nume ca confirmare
                    error_status=new_error_status,
                    error_index="0"
                )

            elif constants.OID.TEMPERATURE_CELSIUS_OID.value == target_oid:
                '''Temperatura'''
                message = common_functions.prepare_PDU_packet(
                    pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                    id_request=incoming_req_id,
                    oid=target_oid,
                    lowest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[target_oid][0],
                    highest_boundary=constants.BOUNDARIES_PARAMETERS_AGENT[target_oid][1],
                    error_status=new_error_status,
                    error_index="0"
                )

            else:
                '''RAM, CPU, MEMORY, BATTERY si ce o mai fi'''
                if target_oid in constants.BOUNDARIES_PARAMETERS_AGENT:
                    boundary_val = constants.BOUNDARIES_PARAMETERS_AGENT[target_oid][0]
                else:
                    boundary_val = 0

                message = common_functions.prepare_PDU_packet(
                    pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                    id_request=incoming_req_id,
                    oid=target_oid,
                    highest_boundary=boundary_val,
                    error_status=new_error_status,
                    error_index="0"
                )   
                                        
        #LOGICA GET NEXT
        elif pdu_type_received == str(constants.PDU_ID.GET_NEXT_REQUEST_ID.value):
            resolve_functions.resolve_next_request()
            oid_next, val_next = resolve_functions.resolve_current_oid()
            
            message = common_functions.prepare_PDU_packet( 
                pdu_id=constants.PDU_ID.RESPONSE_ID.value,
                id_request=incoming_req_id,
                oid=oid_next,
                value=val_next,
                error_status=new_error_status,
                error_index="0"
            )
        
        else:
            print("[Warning] Unknown PDU Type")

        #print(message)
        pachet_asn1 = common_functions.encoder_tlv(message)

        if message:
            await sent_to_manager(pachet_asn1, conexiune_pdu, ip_manager, port_manager)




async def agent_udp_asincron(conexiune_pdu: socket.socket, conexiune_trap: socket.socket):
    '''agent trimte pachet de conectare catre manager'''
    await trap.trap_cold_start(conexiune_trap, constants.IP_MANAGER, constants.PORT_MANAGER_TRAP)
    #print(f"bucla whle din agent_udp_asincron")
    await main_agent(conexiune_pdu, conexiune_trap, constants.IP_MANAGER, constants.PORT_MANAGER_PDU)




async def agent_main_function():
    '''print("--- Pornire Agent SNMP ---")'''
    
    '''
    if len(sys.argv) != 5:
        print("cum se ruleaza agentul: python3 main.py <name> <community_string> <udp_port> <trap_port>")
        return
    '''

    name = sys.argv[1]
    constants.COMMUNITY_STRING = sys.argv[2]
    port_udp = int(sys.argv[3])
    port_trap = int(sys.argv[4])
    
    init_oids(name)

    
    conexiune_pdu = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_pdu.setblocking(False)
    conexiune_pdu.bind((constants.IP_AGENT, constants.PORT_MANAGER_PDU))

    
    conexiune_trap = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_trap.setblocking(False) 
    conexiune_trap.bind((constants.IP_AGENT, constants.PORT_MANAGER_TRAP))

    #print(f"Agent '{name}' asculta pe port {port_udp}, traps pe {port_trap}")

    current_loop = asyncio.get_running_loop()
    
    
    t1 = current_loop.create_task(agent_udp_asincron(conexiune_pdu, conexiune_trap))
    
    
    t2 = current_loop.create_task(trap.check_for_trap(
        socket=conexiune_trap, 
        ip_manager=constants.IP_MANAGER, 
        port_manager=constants.PORT_MANAGER_TRAP
    ))

    await asyncio.gather(t1, t2)
    

    #current_loop.run_forever()
    #print("task")
