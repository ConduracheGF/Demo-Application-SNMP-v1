import constants
import common_functions
import asyncio
import manager_utils
from typing import Optional



def validate_set_request(
        name: str = None,
        low_temperature: int = 10,
        high_temperature: int = 95,
        low_cpu: int = 0,
        high_cpu: int = None,
        low_ram: int = 0,
        high_ram: int = None,
        low_memory: int = 0,
        high_memory: int = None,
        low_battery: int = 0,
        high_battery: int = None
    ):

    '''Functia valideaza ca fiecare parametru pe care il voi seta pentru praguri sunt conforme pentru a le putea pune in pdu'''
    
    error_message = None
    if name is not None:
        if len(name) <= 0:
            error_message = "Name has length invalid!\n"
            code = constants.Error.badValue.value
    if low_temperature is not None:
        if low_temperature < 0:
            error_message = "Temperature negative!\n"
            code = constants.Error.badValue.value
        if low_temperature > high_temperature:
            error_message = "Lower doesn't must upper than High! The values will be the same with initial moment!\n"
            code = constants.Error.badValue.value
        if low_temperature == -1:
            error_message = "Input temperature low invalid!\n"
            code = constants.Error.badValue.value
    if high_temperature is not None:
        if high_temperature < 0:
            error_message = "Temperature negative\n"
            code = constants.Error.badValue.value
        if low_temperature > high_temperature:
            error_message = "Lower doesn't must upper than High! The values will be the same with initial moment!\n"
            code = constants.Error.badValue.value
        if high_temperature == -1:
            error_message = "Input temperature high invalid!\n"
            code = constants.Error.badValue.value
    if high_cpu is not None:
        if high_cpu < 0:
            error_message = "CPU negative invalid!\n"
            code = constants.Error.badValue.value
        if high_cpu == -1:
            error_message = "Input CPU invalid!\n"
            code = constants.Error.badValue.value
        if high_cpu < low_cpu:
            error_message = "Lower doesn't must upper than High! The values will be the same with initial moment!\n"
            code = constants.Error.badValue.value
    if high_ram is not None:
        if high_ram < 0:
            error_message = "RAM negative invalid!\n"
            code = constants.Error.badValue.value
        if high_ram == -1:
            error_message = "Input RAM invalid!\n"
            code = constants.Error.badValue.value
        if high_ram < low_ram:
            error_message = "Lower doesn't must upper than High! The values will be the same with initial moment!\n"
            code = constants.Error.badValue.value
    if high_memory is not None:
        if high_memory < 0:
            error_message = "Memory negative!\n"
            code = constants.Error.badValue.value
        if high_memory == -1:
            error_message = "Input Memory invalid!\n"
            code = constants.Error.badValue.value
        if high_memory < low_memory:
            error_message = "Lower doesn't must upper than High! The values will be the same with initial moment!\n"
            code = constants.Error.badValue.value
    if high_battery is not None:
        if high_battery < 0:
            error_message = "Battery negative!\n"
            code = constants.Error.badValue.value
        if high_battery == -1:
            error_message = "Input changes for battery invalid!\n"
            code = constants.Error.badValue.value
        if low_battery > high_battery:
            error_message = "Lower doesn't must upper than High! The values will be the same with initial moment!\n"
            code = constants.Error.badValue.value
    if error_message is None:
        code = constants.Error.noError.value
    return int(code), str(error_message)



async def resolve_get_request(oid_value, text_widget=None)->str:

    '''Functie pentru tratarea operatiiei de get_request:
    in aceasta functie se alege ce oid vrea sa inspecteze managerul'''

    packet: str

    mib = constants.GENERAL_INFORMATION_OID.get(oid_value)
    is_no_such_name_oid = (str(oid_value) == str(constants.OID.NO_SUCH_NAME_OID.value))
    if not mib and not is_no_such_name_oid:
        if text_widget:
            text_widget.insert("end", f"[Error] MIB not found for OID {oid_value}\n")
            text_widget.see("end")
        return None

    if text_widget:
        description = mib.DESCRIPTION if mib else "Simulare NO SUCH NAME"
        text_widget.insert("end", f"[GET] Requesting OID: {oid_value} ({description})\n")
        text_widget.see("end")

    packet = common_functions.prepare_PDU_packet(
        community_string=constants.COMMUNITY_STRING,
        pdu_id=constants.PDU_ID.GET_REQUEST_ID.value,
        oid=oid_value,
        error_status=str(constants.Error.noError.value)
    )

    packet_encode_asn1 = common_functions.encoder_tlv(packet)


    return packet_encode_asn1




async def resolve_set_request(option: str, value1=None, value2=None, text_widget: Optional[any] = None) -> Optional[str]:
    """
    Construiește PDU-ul SET conform opțiunii selectate în GUI:
    - option: "SysName", "Temperature", "CPU", "RAM", "Memory", "Battery"
    - value1, value2: valori introduse în GUI (pentru boundary-uri)
    """
    mib = constants.GENERAL_INFORMATION_OID.get(option)
    is_sysname = False

    if not mib:
        for oid_val, mib_val in constants.GENERAL_INFORMATION_OID.items():
            if option.upper() == constants.OID(oid_val).name:
                mib = mib_val
                is_sysname = (oid_val == constants.OID.SYSNAME_OID.value)
                option = oid_val
                break

    if not mib:
        if text_widget:
            text_widget.insert("end", f"[SET] Error: MIB not found for option {option}\n")
            text_widget.see("end")
        return None

    '''verificare ACCES'''
    if "READ-WRITE" not in mib.ACCES.upper():
        if text_widget:
            text_widget.insert("end", f"[SET] Error: OID {option} is read-only ({mib.ACCES})\n")
            text_widget.see("end")
        return common_functions.prepare_PDU_packet(
            community_string=constants.COMMUNITY_STRING,
            pdu_id=constants.PDU_ID.SET_REQUEST_ID.value,
            oid=option,
            error_status=str(constants.Error.noSuchName.value)
        )

    '''determinam limitele'''
    low = value1 if isinstance(mib.LOWER_LIMIT_TRAP, int) else None
    high = value2 if isinstance(mib.UPPER_LIMIT_TRAP, int) else None
    new_name = value1 if is_sysname else None

    '''verificam limitele'''
    error_status = constants.Error.noError.value
    if low is not None and mib.LOWER_LIMIT_TRAP is not None and low < mib.LOWER_LIMIT_TRAP:
        error_status = constants.Error.badValue.value
    if high is not None and mib.UPPER_LIMIT_TRAP is not None and high > mib.UPPER_LIMIT_TRAP:
        error_status = constants.Error.badValue.value
    if new_name is not None and len(new_name.strip()) == 0:
        error_status = constants.Error.badValue.value

    if text_widget:
        text_widget.insert(
            "end",
            f"[SET] Option: {option}, Low: {low}, High: {high}, Name: {new_name}, Error: {error_status}\n"
        )
        text_widget.see("end")

    '''pdu set'''
    packet = common_functions.prepare_PDU_packet(
        community_string=constants.COMMUNITY_STRING,
        pdu_id=constants.PDU_ID.SET_REQUEST_ID.value,
        oid=option,
        lowest_boundary=low,
        highest_boundary=high,
        new_name=new_name,
        error_status=str(error_status)
    )

    packet_asn1 = common_functions.encoder_tlv(packet)

    return packet_asn1



async def resolve_print_current_oid(text_widget=None) -> str:
    """Returneaza pdu la oid ul curent"""
    
    new_error_status = str(constants.Error.noError.value)
    
    if text_widget is not None:
        text_widget.insert("end", "[Current_oid] Solicitare afisare oid curent")
        text_widget.see("end")

    packet = common_functions.prepare_PDU_packet(
                                                    community_string=constants.COMMUNITY_STRING,
                                                    kind_of_message=constants.KIND_OF_PACKAGE.PDU_PACKAGE.value,
                                                    pdu_id=constants.PDU_ID.PRINT_THE_CURRENT_OID.value,
                                                    error_status=new_error_status
                                                )
    return packet



async def resolve_get_next_request(text_widget=None) -> str:
    "Functie care rezolva cererea PDU next_request"

    oid_value = list(constants.GENERAL_INFORMATION_OID.keys())[0]
    mib = constants.GENERAL_INFORMATION_OID[oid_value]

    if text_widget:
        text_widget.insert("end", f"[GET-NEXT] Requesting next OID: {oid_value}\n")
        text_widget.see("end")
    
    packet = common_functions.prepare_PDU_packet(
        community_string=constants.COMMUNITY_STRING,
        pdu_id=constants.PDU_ID.GET_NEXT_REQUEST_ID.value,
        oid=oid_value,
        error_status=str(constants.Error.noError.value)
    )

    packet_asn1 = common_functions.encoder_tlv(packet)
    return packet_asn1
    