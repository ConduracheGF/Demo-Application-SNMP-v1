import socket
import asyncio
import extractiong_oids as extracting
import agent_utilis
import constants
import common_functions
from time import sleep
import sys

'''
numarul de trapuri date de un agent
activeaza trap_lin_down cand atingea valoarea prestabilita de trapuri
'''
trap_counter: int = 0 
trap_counter_limit = 10


def prepare_trap_packet(generic_trap, specific_trap, timestamp, oid, value) -> str:
    '''
    Se preagateste apchetul de tip trap.
    
    :param generic_trap: un id specific trap-ului generic 
    :param specific_trap: un oid care este specific arhitecturii din care face parte router-ul
    :param timestamp: momentul cand s-a produs trap specific 
    :param oid: argument care este folosit cand este un trap specific
    :param value: valoarea acelui oid specific
    :return: se intoarce pachetul de pe care l-am format
    '''
    fields = [
        str(constants.COMMUNITY_STRING),      
        str(constants.IP_AGENT),      
        str(generic_trap),    
        str(specific_trap),   
        str(timestamp),       
        str(oid),             
        str(value)            
    ]
    
    return "|".join(fields)




async def trap_cold_start(manager_socket: socket.socket, ip_manager: str, port_manager: int):
    
    loop = asyncio.get_running_loop()
    
    packet_str = prepare_trap_packet(
        generic_trap = constants.TRAP_KINDS.TRAP_COLD_START.value,
        specific_trap = None,
        timestamp = extracting.extract_uptime(),
        oid = constants.OID.SYSNAME_OID.value,
        value = sys.argv[1]
        )
    
    #packet_bytes = packet_str.encode()
    packet_bytes = common_functions.encode_trap_tlv(packet_str)

    await loop.sock_sendto(manager_socket, packet_bytes, (ip_manager, port_manager))




async def trap_link_down(manager_socket: socket.socket, ip_manager: str, port_manager: int, oid_value):
    loop = asyncio.get_running_loop()

    packet_str = prepare_trap_packet(
        generic_trap = constants.TRAP_KINDS.TRAP_LINK_DOWN.value,
        specific_trap = None,
        timestamp = extracting.extract_uptime(),
        oid = constants.OID.SYSNAME_OID.value,
        value = oid_value
        )
    
     #packet_bytes = packet_str.encode()
    packet_bytes = common_functions.encode_trap_tlv(packet_str)

    await loop.sock_sendto(manager_socket, packet_bytes, (ip_manager, port_manager))



async def trap_link_up(manager_socket: socket.socket, ip_manager: str, port_manager: int, oid_value):
    loop = asyncio.get_running_loop()
    
    packet_str = prepare_trap_packet(
        generic_trap = constants.TRAP_KINDS.TRAP_LINK_UP.value,
        specific_trap = None,
        timestamp = extracting.extract_uptime(),
        oid = constants.OID.SYSNAME_OID.value,
        value = oid_value
        )
    
     #packet_bytes = packet_str.encode()
    packet_bytes = common_functions.encode_trap_tlv(packet_str)

    await loop.sock_sendto(manager_socket, packet_bytes, (ip_manager, port_manager))




async def trap_auth_failure(manager_socket: socket.socket, ip_manager: str, port_manager: int):
    loop = asyncio.get_running_loop()

    packet_str = prepare_trap_packet(
        generic_trap=constants.TRAP_KINDS.TRAP_AUTH_FAILURE.value,
        specific_trap=None,
        timestamp=extracting.extract_uptime(),
        oid=None,
        value=None
    )

     #packet_bytes = packet_str.encode()
    packet_bytes = common_functions.encode_trap_tlv(packet_str)

    await loop.sock_sendto(manager_socket, packet_bytes, (ip_manager, port_manager))




async def check_for_trap(socket: socket.socket, ip_manager: str, port_manager: int):
    global trap_counter, trap_counter_limit

    while True:
        await asyncio.sleep(10)
        temperature = extracting.extract_temperature_calculator(0)
        cpu_usage = extracting.extract_cpu_usage()
        ram_usage = extracting.extract_ram_usage()
        disk_usage = extracting.extract_memory_usage()
        battery_usage = extracting.extract_battery()

        
        
        sent_1 = await check_oids(socket, ip_manager, port_manager, constants.OID.TEMPERATURE_CELSIUS_OID.value, temperature)
        sent_2 = await check_oids(socket, ip_manager, port_manager, constants.OID.CPU_OID.value, cpu_usage)
        sent_3 = await check_oids(socket, ip_manager, port_manager, constants.OID.RAM_OID.value, ram_usage)
        sent_4 = await check_oids(socket, ip_manager, port_manager, constants.OID.MEMORY_OID.value, disk_usage)
        sent_5 = await check_oids(socket, ip_manager, port_manager, constants.OID.BATTERY_OID.value, battery_usage)

        
        any_trap_sent = sent_1 or sent_2 or sent_3 or sent_4 or sent_5

        if any_trap_sent:
            trap_counter += 1
            #print(f"[ALERT] Trap sent! Counter actual: {trap_counter}")
            
            
            if trap_counter >= trap_counter_limit:
                #print("[LIMIT REACHED] Simulating Link Down...")
                trap_counter = 0
                await simulate_link_up_link_down(
                    sock=socket,
                    ip_manager=ip_manager,
                    port_manager=port_manager
                )
        else:
            
            if trap_counter > 0:
                trap_counter = 0
                #print("[INFO] Sistem stabil. Counter resetat la 0.")

        
        update_agent_oids(temperature, cpu_usage, ram_usage, disk_usage, battery_usage)
        


async def simulate_link_up_link_down(sock: socket.socket, ip_manager: str, port_manager: int):
    '''
    Functie prin care se simuleaza un eveniment
    de tip link_down urmat de un eveniment link_up
    '''

    await trap_link_down(
        manager_socket = sock,
        ip_manager = ip_manager,
        port_manager = port_manager,
        oid_value = agent_utilis.oids[constants.INDEX_OID.NAME_INDEX.value]
    )

    '''se simuleaza un comportament de hibernare pana isi revine deviceul'''
    sleep(60)

    '''se trimte un packet de link_up in care se anunta managerul ca agentul este din nou online'''
    await trap_link_up(
        manager_socket = sock,
        ip_manager = ip_manager,
        port_manager = port_manager,
        oid_value =  agent_utilis.oids[constants.INDEX_OID.NAME_INDEX.value]
    )




async def check_oids(sock: socket.socket, ip_manager: str, port_manager: int, oid: str, value: int) -> bool:
    """
    Returnează True dacă s-a trimis un trap, False altfel.
    NU mai modifică trap_counter direct pentru resetare.
    """
    limit = constants.BOUNDARIES_PARAMETERS_AGENT[oid][0]
    loop = asyncio.get_running_loop()
    
    '''logica de detectie'''
    need_trap = False
    if oid == constants.OID.TEMPERATURE_CELSIUS_OID.value:
        low, high = constants.BOUNDARIES_PARAMETERS_AGENT[oid]
        need_trap = value < low or value > high
    elif oid == constants.OID.BATTERY_OID.value:
        need_trap = value < limit
    else: #CPU, RAM, MEMORY
        need_trap = value > limit
    
    '''daca totul e ok, returnam false (nu s a intamplat nimic rau)'''
    if not need_trap:
        return False

    '''daca e nevoie de trap, trimitem pachetul'''
    generic_trap = constants.TRAP_KINDS.TRAP_ENTERPRISE_SPECIFIC.value
    specific_trap = constants.SPECIFIC_TRAP_CODES.get(oid, 0)
    timestamp = extracting.extract_uptime() 
    
    packet_str = prepare_trap_packet(generic_trap, specific_trap, timestamp, oid, value)
    packet_trap_asn1 = common_functions.encode_trap_tlv(packet_str)
    

    await loop.sock_sendto(sock, packet_trap_asn1, (ip_manager, port_manager))
    
    '''True - am trimis un trap'''
    return True





def update_agent_oids(temp, cpu, ram, disk, bat):

    agent_utilis.oids[constants.INDEX_OID.TEMPERATURE_INDEX.value][0] = f"{temp}°C"
    agent_utilis.oids[constants.INDEX_OID.TEMPERATURE_INDEX.value][1] = f"{extracting.convert_temperature(temp, 1)}K"
    agent_utilis.oids[constants.INDEX_OID.TEMPERATURE_INDEX.value][2] = f"{extracting.convert_temperature(temp, 2)}°F"

    agent_utilis.oids[constants.INDEX_OID.CPU_INDEX.value] = f"{cpu}%"
    agent_utilis.oids[constants.INDEX_OID.RAM_INDEX.value] = f"{ram}%"
    agent_utilis.oids[constants.INDEX_OID.MEMORY_INDEX.value] = f"{disk}%"
    agent_utilis.oids[constants.INDEX_OID.BATTERY_INDEX.value] = f"{bat}%"

    agent_utilis.oids[constants.INDEX_OID.UPTIME_INDEX.value] = extracting.extract_uptime()
