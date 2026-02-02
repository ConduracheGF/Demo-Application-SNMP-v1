import socket
import asyncio
import sys
sys.path.append("..")
import constants
import common_functions
from colorama import Fore
from agent.extractiong_oids import convert_temperature
stop_listening_trap = asyncio.Event()

agents = dict()

#funcție pentru afișarea mesajelor în GUI
def handle_handshake(parts):
    return parts[constants.INDEX_PDU_PACKET.COMMUNITY_STRING.value]



def handle_response(parse_message, gui_log):
    """
    Parsează formatul hibrid:
    Header: [Ver, Comm, Type, ReqID, Err, ErrIdx] (split prin |)
    Payload: "OID;Value;Low;High;Name" (split prin ;) care se află în ultimul element.
    """

    if not parse_message:
        gui_log("[Error] Pachet gol primit.\n")
        return

    
    fields_header = list(filter(lambda x: x != '', parse_message))
    
    #print(f"[DEBUG] Header Fields: {fields_header}")

    
    if len(fields_header) < 7:
        #print(len(fields_header))
        gui_log(f"[Error] Pachet invalid (Headers incomplete): {fields_header}")
        return
    #print(fields_header)

    
    version          = fields_header[constants.INDEX_PDU_PACKET.VERSION.value]
    community        = fields_header[constants.INDEX_PDU_PACKET.COMMUNITY_STRING.value]
    pdu_type         = fields_header[constants.INDEX_PDU_PACKET.PDU_TYPE.value]
    request_id       = fields_header[constants.INDEX_PDU_PACKET.REQUEST_ID.value]
    error_status     = fields_header[constants.INDEX_PDU_PACKET.ERROR_STATUS.value]
    error_index      = fields_header[constants.INDEX_PDU_PACKET.ERROR_INDEX.value]
    
    
    
    
    payload_raw = fields_header[6] 
    payload_data = payload_raw.split(';')

    
    
    if len(payload_data) < 5:
        gui_log(f"[Error] Payload invalid (lipsesc campuri ;): {payload_data}")
        
        while len(payload_data) < 5:
            payload_data.append("undefined")

    oid         = payload_data[0]
    value       = payload_data[1]
    low_bound   = payload_data[2]
    high_bound  = payload_data[3]
    new_name    = payload_data[4]

    
    gui_log("\n================= RĂSPUNS DE LA AGENT =================")
    gui_log(f"Version of SNMP     {version}")
    gui_log(f"Community           {community}")
    gui_log(f"Request ID:         {request_id}")
    gui_log(f"PDU Type:           {pdu_type}")
    
    if oid != "undefined":
        gui_log(f"OID:                {oid}")

    if value != "undefined" and value != "value":
        gui_log(f"Value:              {value}")

    if low_bound != "undefined":
        gui_log(f"Lower Boundary:     {low_bound}")
    elif oid == constants.OID.TEMPERATURE_CELSIUS_OID.value:
        gui_log(f"Lower Boundary:     {constants.BOUNDARIES_PARAMETERS_AGENT[oid][0]}")
    elif oid == constants.OID.TEMPERATURE_FAHRENHEIT_OID.value:
        gui_log(f"Lower Boundary:     {convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][0],2)}")
    elif oid == constants.OID.TEMPERATURE_KELVIN_OID.value:
        gui_log(f"Lower Boundary:     {convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][0], 1)}")

    if high_bound != "undefined":
        gui_log(f"Upper Boundary:     {high_bound}")
    elif oid == constants.OID.TEMPERATURE_CELSIUS_OID.value:
        gui_log(f"Upper Boundary:     {constants.BOUNDARIES_PARAMETERS_AGENT[oid][1]}")
    elif oid == constants.OID.TEMPERATURE_FAHRENHEIT_OID.value:
        gui_log(f"Upper Boundary:     {convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][1], 2)}")
    elif oid == constants.OID.TEMPERATURE_KELVIN_OID.value:
        gui_log(f"Upper Boundary:     {convert_temperature(constants.BOUNDARIES_PARAMETERS_AGENT[constants.OID.TEMPERATURE_CELSIUS_OID.value][1], 1)}")
    elif oid == constants.OID.CPU_OID.value:
        gui_log(f"Upper Boundary:     {constants.BOUNDARIES_PARAMETERS_AGENT[oid][0]}")
    elif oid == constants.OID.RAM_OID.value:
        gui_log(f"Upper Boundary:     {constants.BOUNDARIES_PARAMETERS_AGENT[oid][0]}")
    elif oid == constants.OID.MEMORY_OID.value:
        gui_log(f"Upper Boundary:     {constants.BOUNDARIES_PARAMETERS_AGENT[oid][0]}")
    elif oid == constants.OID.BATTERY_OID.value:
        gui_log(f"Upper Boundary:     {constants.BOUNDARIES_PARAMETERS_AGENT[oid][0]}")



    if new_name != "undefined":
        gui_log(f"New Name:           {new_name}")

    
    if error_status != str(constants.Error.noError.value) and error_status != '0':
        gui_log(f"Error Status:       {error_status}", color="red")
        gui_log(f"Error Index:        {error_index}", color="red")

    gui_log("=======================================================\n")



async def handle_trap(sock, gui_log, update_dropdown):
    """
    Ascultă pachetele TRAP pe portul 162/5001 și le afișează 
    formatat în GUI, similar cu handle_response.
    """
    loop = asyncio.get_running_loop()

    gui_log("[Manager] Trap Listener Started...")

    while True:
        try:
            
            data, addr = await loop.sock_recvfrom(sock, 1024)
            text = common_functions.decode_trap_tlv(data)
            #text = data.decode().strip()

            
            if "|" not in text:
                gui_log(f"[Error] Trap format invalid de la {addr}: '{text}'")
                continue

            fields = text.split("|")

            
            
            if len(fields) < 7:
                gui_log(f"[Error] Trap incomplet (doar {len(fields)} câmpuri) de la {addr}")
                continue

            
            enterprise    = fields[0]
            agent_addr_ip = fields[1]
            generic_trap  = fields[2]
            specific_trap = fields[3]
            timestamp     = fields[4]
            oid           = fields[5]
            value_str     = fields[6]

            
            trap_name = constants.TRAP_TYPE_NAMES.get(generic_trap, f"UNKNOWN ({generic_trap})")


            if trap_name == "COLD START (0)":
                gui_log("\n================= NOTIFICARE TRAP (NOU AGENT) =================", color = "blue")
                gui_log(f"Source IP:          {addr[0]} (Internal: {agent_addr_ip})", color = "blue")
                gui_log(f"Enterprise OID:     {enterprise}", color = "blue")
                gui_log(f"Uptime:             {timestamp}", color = "blue")
                gui_log(f"Trap Type:          {trap_name}", color = "blue")
                gui_log("-" * 55, color = "blue") #separator
                new_connection = value_str
                gui_log(f"S-a conectat agentul {new_connection} cu urmatoarele date {addr}", color= "blue")
                gui_log("===========================================================\n", color = "blue")



                #### atentie se face buleala aici fiti atenti





                new_addr = (addr[0], addr[1] - 1)
                agents[new_connection] = new_addr
                if update_dropdown:
                    gui_log(f"[DEBUG] Updating agent dropdown")
                    update_dropdown()
                print(agents)

                
            elif trap_name == "LINK DOWN (1)":
                gui_log("\n================= NOTIFICARE TRAP (AGENT OFFLINE) =================", color = "orange")
                gui_log(f"Source IP:          {addr[0]} (Internal: {agent_addr_ip})", color = "orange")
                gui_log(f"Enterprise OID:     {enterprise}", color = "orange")
                gui_log(f"Uptime:             {timestamp}", color = "orange")
                gui_log(f"Trap Type:          {trap_name}", color = "orange")
                gui_log("-" * 55, color = "orange") # Separator
                lost_connection = value_str
                gui_log(f"Routerul cu adresa IP {agent_addr_ip}, avnad numele {value_str} s-a deconectat de la retea.", color= "orange")
                gui_log("===========================================================\n", color = "orange")

                
                del agents[lost_connection] 
                if update_dropdown:
                    gui_log(f"[DEBUG] Updating agent dropdown")
                    update_dropdown()
                print(agents)

                



            elif trap_name == "LINK UP (2)":
                gui_log("\n================= NOTIFICARE TRAP (AGENT ONLINE DIN NOU) =================", color = "purple")
                gui_log(f"Source IP:          {addr[0]} (Internal: {agent_addr_ip})", color = "purple")
                gui_log(f"Enterprise OID:     {enterprise}", color = "purple")
                gui_log(f"Uptime:             {timestamp}", color = "purple")
                gui_log(f"Trap Type:          {trap_name}", color = "purple")
                gui_log("-" * 55, color = "purple") #separator
                new_connection = value_str
                gui_log(f"Routerul cu adresa {agent_addr_ip}, avand numele {value_str} s-a conectat la retea din nou", color= "purple")
                gui_log("===========================================================\n", color = "purple")

                new_addr = (addr[0], addr[1] - 1)
                agents[new_connection] = new_addr
                if update_dropdown:
                    gui_log(f"[DEBUG] Updating agent dropdown")
                    update_dropdown()
                print(agents)


            elif trap_name == "AUTH_FAILURE (3)":
                gui_log("\n================= NOTIFICARE TRAP (ESEC DE AUTENTIFICARE) =================", color = "yellow")
                gui_log(f"Source IP:          {addr[0]} (Internal: {agent_addr_ip})", color = "yellow")
                gui_log(f"Enterprise OID:     {enterprise}", color = "yellow")
                gui_log(f"Uptime:             {timestamp}", color = "yellow")
                gui_log(f"Trap Type:          {trap_name}", color = "yellow")
                gui_log("-" * 55, color = "yellow") #separator
                gui_log(f"Cineva a dorit sa se conecteze la router {agent_addr_ip} cu sysName {value_str}", color= "yellow")
                gui_log("===========================================================\n", color = "yellow")


            elif trap_name == "ENTERPRISE SPECIFIC (4)":
                gui_log("\n================= NOTIFICARE TRAP (ALARMĂ) =================", color = "red")
                gui_log(f"Source IP:          {addr[0]} (Internal: {agent_addr_ip})", color = "red")
                gui_log(f"Enterprise OID:     {enterprise}", color = "red")
                gui_log(f"Uptime:             {timestamp}", color = "red")
                gui_log(f"Trap Type:          {trap_name}", color = "red")
            
            
                if generic_trap == "4":
                    gui_log(f"Specific Code:      {specific_trap}", color = "red")

                gui_log("-" * 55, color = "red") #separator

                formatted_msg = f"{oid} -> {value_str}"
            
                if oid == constants.OID.TEMPERATURE_CELSIUS_OID.value:
                    gui_log(f" [CRITICAL] TEMPERATURĂ RIDICATĂ: {value_str}°C", color = "red")
            
                elif oid == constants.OID.BATTERY_OID.value:
                    gui_log(f" [WARNING] BATERIE SCĂZUTĂ: {value_str}%", color = "red")
            
                elif oid == constants.OID.CPU_OID.value:
                    gui_log(f" [ALERT] CPU LOAD: {value_str}%", color = "red")
            
                elif oid == constants.OID.RAM_OID.value:
                    gui_log(f" [ALERT] RAM LOAD: {value_str}%", color = "red")
            
                elif oid == constants.OID.MEMORY_OID.value:
                    gui_log(f" [ALERT] DISK LOAD: {value_str}%", color = "red")
            
                else:
                
                    gui_log(f"Payload:            {formatted_msg}", color = "red")

                gui_log("===========================================================\n", color = "red" )

            
            
        except Exception as e:
            print(f"[Trap Error] {e}")
            gui_log(f"[System Error] Eroare în procesarea TRAP: {e}")