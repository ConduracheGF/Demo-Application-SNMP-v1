
import trap
import extractiong_oids as extracting
import sys
sys.path.append("..")
import agent_utilis
import constants

'''Fisier care cuprinde toate functiile de resolve pentru operatiile de tip PDU'''

'''Aceasta structura este pentru utilizarea MIBului in agent pentru transmiterea si primirea trapurilor'''
OID_ACCESS = {
    constants.OID.SYSNAME_OID.value: "READ-WRITE",
    constants.OID.TEMPERATURE_CELSIUS_OID.value: "READ-WRITE",
    constants.OID.TEMPERATURE_FAHRENHEIT_OID.value: "READ-ONLY",
    constants.OID.TEMPERATURE_KELVIN_OID.value: "READ-ONLY", 
    constants.OID.CPU_OID.value: "READ-WRITE",
    constants.OID.RAM_OID.value: "READ-WRITE",
    constants.OID.MEMORY_OID.value: "READ-WRITE",
    constants.OID.BATTERY_OID.value: "READ-WRITE",
    constants.OID.UPTIME_OID.value: "READ-ONLY"
}

current_index = 0 #pentru lista  oidurilor 
temperature_index = 0 #pentru temperaturile din oid

def resolve_request(oid: str)-> tuple| None:

    '''Trateaza fiecre oid pentru operatia pdu get_request'''

    '''Verificăm explicit OID-ul special pentru eroare'''
    if oid == constants.OID.NO_SUCH_NAME_OID.value:
        return (oid, "undefined")    
    elif oid == constants.OID.SYSNAME_OID.value:
        return (constants.OID.SYSNAME_OID.value, agent_utilis.oids[0])
    elif oid == constants.OID.TEMPERATURE_CELSIUS_OID.value:
        return (constants.OID.TEMPERATURE_CELSIUS_OID.value, str(extracting.extract_temperature_calculator(constants.TEMPERATURES.CELSIUS.value)) +" °C")
    elif oid == constants.OID.TEMPERATURE_KELVIN_OID.value:
        return (constants.OID.TEMPERATURE_KELVIN_OID.value, str(extracting.extract_temperature_calculator(constants.TEMPERATURES.KELVIN.value)) + " K")
    elif oid == constants.OID.TEMPERATURE_FAHRENHEIT_OID.value:
        return (constants.OID.TEMPERATURE_FAHRENHEIT_OID.value, str(extracting.extract_temperature_calculator(constants.TEMPERATURES.FAHRENHEIT.value)) + " °F")
    elif oid == constants.OID.CPU_OID.value:
        return (constants.OID.CPU_OID.value, str(extracting.extract_cpu_usage()) + " %")
    elif oid == constants.OID.RAM_OID.value:
        return (constants.OID.RAM_OID.value, str(extracting.extract_ram_usage()) + " %")
    elif oid == constants.OID.MEMORY_OID.value:
        return (constants.OID.MEMORY_OID.value, str(extracting.extract_memory_usage()) + " %")
    elif oid == constants.OID.BATTERY_OID.value:
        return (constants.OID.BATTERY_OID.value, str(extracting.extract_battery()) + " %")
    elif oid == constants.OID.UPTIME_OID.value:
        return (constants.OID.UPTIME_OID.value, str(extracting.extract_uptime()))
    else:
        return (oid, "undefined")



def resolve_next_request():

    '''Trateaza operatia de get_next_request'''

    global  current_index, temperature_index
    current_index += 1
    if current_index == 1: temperature_index += 1
    if temperature_index >= 3: temperature_index -= 3
    if current_index >= 7: current_index -= 7




def resolve_set_request(message: list):
    """
    Tratează operația SET_REQUEST.
    Deoarece pachetul este hibrid, datele (OID, Limite, Nume) sunt toate 
    în ultimul câmp al mesajului (VALUE), separate prin ';'.
    """

    
    
    payload_blob = message[constants.INDEX_PDU_PACKET.VALUE.value]
    
    
    parts = payload_blob.split(';')

    
    if len(parts) < 5:
        #print(f"[Error] Payload SET incomplet: {parts}")
        return

    
    oid          = parts[0]
    #value      = parts[1] 'undefined' sau 'value' la set (nu ne interesează)
    low_bound    = parts[2]
    high_bound   = parts[3]
    new_name     = parts[4]

    #print(f"[DEBUG SET] OID: {oid}, Low: {low_bound}, High: {high_bound}, Name: {new_name}")

    access = OID_ACCESS.get(oid, "READ-ONLY")
    if access != "READ-WRITE":
        #print("[SNMP] SET respins: OID READ-ONLY")
        return

    '''SYSNAME'''
    if oid == constants.OID.SYSNAME_OID.value:
        if new_name != 'undefined':
            #print(f"[Agent] Schimbare nume in: {new_name}")
            agent_utilis.oids[constants.INDEX_OID.NAME_INDEX.value] = new_name
        return

    '''TEMPERATURA'''
    if oid == constants.OID.TEMPERATURE_CELSIUS_OID.value:
        if low_bound != 'undefined':
            try:
                constants.BOUNDARIES_PARAMETERS_AGENT[oid][constants.INDEX_TRAP.RED_LOW_TEMPERATURE.value] = int(low_bound)
            except ValueError: pass

        if high_bound != 'undefined':
            try:
                constants.BOUNDARIES_PARAMETERS_AGENT[oid][constants.INDEX_TRAP.RED_HIGH_TEMPERATURE.value] = int(high_bound)
            except ValueError: pass
        return

    '''CPU, RAM, MEMORY, BATTERY (high)'''
    '''high_bound are boundaries cu 0'''
    
    if oid in constants.BOUNDARIES_PARAMETERS_AGENT:
        try:
            new_val = None
            if high_bound != 'undefined': new_val = int(high_bound)
            elif low_bound != 'undefined': new_val = int(low_bound)

            if new_val is not None:
                constants.BOUNDARIES_PARAMETERS_AGENT[oid][0] = new_val
                #print(f"[Agent] Limita actualizata pentru {oid}: {new_val}")
        except (ValueError, KeyError) as e:
            print(f"[Error SET Resource] {e}")
        return

    #print("OID necunoscut pentru SET_REQUEST:", oid)



def resolve_current_oid():

    """Trateaza operatia de current_oid """
    
    current_index, temperature_index

    oid_list = [
        constants.OID.SYSNAME_OID.value,
        [constants.OID.TEMPERATURE_CELSIUS_OID.value,
         constants.OID.TEMPERATURE_KELVIN_OID.value,
         constants.OID.TEMPERATURE_FAHRENHEIT_OID.value],
        constants.OID.CPU_OID.value,
        constants.OID.RAM_OID.value,
        constants.OID.MEMORY_OID.value,
        constants.OID.BATTERY_OID.value,
        constants.OID.UPTIME_OID.value
    ]

    if current_index == 1:
        oid = oid_list[current_index][temperature_index]
        value = agent_utilis.oids[current_index][temperature_index]
    else:
        oid = oid_list[current_index]
        value = agent_utilis.oids[current_index]

    return oid, value


