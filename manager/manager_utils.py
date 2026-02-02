import socket
import handling
import resolve_functions as resolving_manager
import sys
sys.path.append("..")
import constants
import asyncio
import common_functions
from collections import namedtuple
from enum import Enum
from threading import  Event

'''Fisier care contine logica managerului'''

pooling_enabled = False
stop_pooling = asyncio.Event()
current_selected_agent: str | None = None
manager_socket: socket.socket | None = None
stop_listenig_traps = Event()


async def send_pdu_to_agent(pdu, agent_name, gui_log=None):
    '''
    Functie prin care trimitem pachetul catre manager
    
    :param pdu: pachetul pe care il trimitem catre agnet
    :param agent_name: numele agentului 
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    if not agent_name or agent_name not in handling.agents:
        if gui_log:
            gui_log("[Error] No valid agent selected")
        return

    addr = handling.agents[agent_name]
    #print(addr)
    await sent_pdu(
        socket_manager=manager_socket,
        ip_agent=addr[0],
        port_agent=addr[1],
        pdu_information=pdu
    )

    if gui_log:
        gui_log(f"[Send] PDU sent to {agent_name} -> {addr}")



async def sent_pdu(socket_manager: socket.socket, ip_agent:str, port_agent:int, pdu_information: bytes):
    '''Functie care trimite pachetul pdu catre agent
        .sunt doua tipuri de pachete oid:
        1.cu id-ul pdu si cu oid-ul care ne intereseaza
        2.doar cu id-ul pdu-ul '''
    
    loop = asyncio.get_running_loop()
    #bytes_transmit = b'0'
    #message = "".join(pdu_information)
    #bytes_transmit = message.encode()
    #print(f"{ip_agent}, {port_agent}")
    #print(f"[Denug] sent_pdu {pdu_information}")
    await loop.sock_sendto(socket_manager, pdu_information, (ip_agent, port_agent))



async def send_get_request(oid_value, agent_name, gui_log=None):
    '''
    Functie prin care gestionam un pachet de tip get_request
    
    :param oid_value: valoare oid-ului care ne intereseaza
    :param agent_name: agentul care ne intereseaza
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    pdu = await resolving_manager.resolve_get_request(oid_value)
    
    await send_pdu_to_agent(pdu, agent_name, gui_log)

    if gui_log: gui_log(f"[GET] Sent PDU: {pdu}")


    

async def send_set_request(option, agent_name, value1=None, value2=None, gui_log=None, callback_function = None):
    '''
    Functie prin care gestionam un pachet de tip get_request
    
    :param option: Tipul de oid pe care vrem sa ii modificam paramtri de activare a trap-ului
    :param agent_name: agentul carui vrei sa facem asta
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    :param value1: un nou parametru de modificare 
    :param value2: un nou parametru de modificare pentru oid care au doua limite inferriaore si superriaore
    '''
    pdu = await resolving_manager.resolve_set_request(
        option, 
        value1=value1, 
        value2=value2
    )
    await send_pdu_to_agent(pdu, agent_name, gui_log)
    
    gui_log("Trimis!")    
    if not pdu:
        if gui_log:
            gui_log("[Error] Invalid set request\n")
    if gui_log: gui_log(f"[SET] Sent PDU: {pdu}")
    
    #print(handling.agents)
    if option == constants.OID.SYSNAME_OID.name:
        handling.agents[value1] = handling.agents.pop(agent_name)
        #print(handling.agents)

        if callback_function:
            callback_function(value1)



async def send_get_next_request(agent_name, gui_log=None):
    '''
    Functie prin care gestionam operatia get_next_request
    
    :param agent_name: numele agentului 
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    pdu = await resolving_manager.resolve_get_next_request()
    
    await send_pdu_to_agent(pdu, agent_name, gui_log)

    if gui_log: gui_log(f"[GET-NEXT] Sent PDU: {pdu}")



    
async def manager_udp_asincron(conexiune: socket.socket, gui_log):

    loop = asyncio.get_running_loop()
    while True:
        try:
            raw_data, addr = await asyncio.wait_for(
                loop.sock_recvfrom(conexiune, 1024),
                timeout=3.0
            )

            decoded_data = common_functions.decoder_tlv(raw_data)

            if not decoded_data:
                continue

                
            message = decoded_data.split('|')
            #print(f"[Recv] {message}")
            handling.handle_response(parse_message=message, gui_log=gui_log)
        
        except asyncio.TimeoutError:
            continue
    
    
        except Exception as e:
            
            #print(f"[Eroare Listener] {e}")
            gui_log(f"[System Error] {e}")
            await asyncio.sleep(0.1) 




async def pooling_manager(socket, gui_log):
    '''
    Functie prin care gestionam modul de pooling,
    
    :param socket: socket-ul prin care se primesc mesagele de tip pdu
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    global  pooling_enabled
    while not stop_pooling.is_set():
        #await asyncio.sleep(0)
        #if agents:
        await asyncio.sleep(60)

        if not pooling_enabled or not handling.agents:
            continue

        for agent_name, addr_agent in handling.agents.items():
            message = await resolving_manager.resolve_get_next_request()
            print(message)
            await sent_pdu(
                        socket_manager=socket, 
                        ip_agent=addr_agent[0], 
                        port_agent=addr_agent[1], 
                        pdu_information=message
                    )
            gui_log(f"[Pooling] Sent Get-Next-Request to {addr_agent}")





async def manager_main_function(gui_log, update_dropdown):
    global manager_socket
    loop = asyncio.get_running_loop()
    stop_pooling = asyncio.Event()
    
    if len(sys.argv) != 2 :
        print("Cum se ruleaza agentul: python3 main.py <COMMUNITY_STRING> ")
        return

    constants.COMMUNITY_STRING = sys.argv[1]
    conexiune_pdu = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_pdu.setblocking(False)
    conexiune_pdu.bind((constants.IP_MANAGER, constants.PORT_MANAGER_PDU))

    manager_socket = conexiune_pdu

    conexiune_trap = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_trap.setblocking(False)
    conexiune_trap.bind((constants.IP_MANAGER, constants.PORT_MANAGER_TRAP))

    gui_log("[Manager] UDP sockets bind OK")

    t1 = loop.create_task(manager_udp_asincron(conexiune=conexiune_pdu, gui_log=gui_log))
    t2 = loop.create_task(handling.handle_trap(sock=conexiune_trap, gui_log=gui_log, update_dropdown=update_dropdown))
    t3 = loop.create_task(pooling_manager(socket=conexiune_pdu, gui_log=gui_log))
    try:
        await asyncio.gather(t1, t2, t3)
    except asyncio.CancelledError:
        pass