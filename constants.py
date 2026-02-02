from enum import Enum
from collections import namedtuple
import sys
'''OID prin care idnetificam  fiecare resursa a calculatorului'''
class OID(Enum):
    '''OID - OBJECT IDENTIFIER'''
    
    
    SYSNAME_OID = '1.3.6.1.1.1.0'

    TEMPERATURE_CELSIUS_OID = '1.3.6.1.1.1.1.0'
    TEMPERATURE_KELVIN_OID = '1.3.6.1.1.1.1.1'
    TEMPERATURE_FAHRENHEIT_OID = '1.3.6.1.1.1.1.2'

    CPU_OID = '1.3.6.1.1.1.2'

    RAM_OID = '1.3.6.1.1.1.3'

    MEMORY_OID = '1.3.6.1.1.1.4'

    BATTERY_OID = '1.3.6.1.1.1.5'

    UPTIME_OID = '1.3.6.1.1.1.6'

    NO_SUCH_NAME_OID = '1.3.6.1.1.1.7'



'''Valori pentru limitele de actvare pentru TRAP-URI'''
class INDEX_TRAP(Enum):
    RED_LOW_TEMPERATURE = 0
    RED_HIGH_TEMPERATURE = 1
    
    
    RED_CPU_USAGE = 0

    
    RED_RAM_USAGE = 0

    
    RED_MEMORY_USAGE = 0

    
    RED_BATTERY = 0



'''Indecsi pentru fiecare tip de oid in lista agentului'''
class INDEX_OID(Enum):
    NAME_INDEX = 0

    TEMPERATURE_INDEX = 1
    CELSIUS_INDEX = 0
    KELVIN_INDEX = 1
    FAHRENHEIT_INDEX = 2

    CPU_INDEX = 2

    RAM_INDEX = 3

    MEMORY_INDEX = 4

    BATTERY_INDEX = 5

    UPTIME_INDEX = 6



'''Indecsi pentru fiecare tip de eroare a unui oid'''
class Error(Enum):
    noError = 0 # facut

    tooBig = 1 # de facut 

    noSuchName = 2 # facut 

    badValue = 3 # de facut



'''PDU ID prin care identificam ce operatie vrem sa facem'''
class PDU_ID(Enum):
    
    GET_REQUEST_ID = 0xA0

    GET_NEXT_REQUEST_ID = 0xA1
    
    RESPONSE_ID = 0xA2

    SET_REQUEST_ID = 0xA3
    
    EXIT = 0


'''Indecsi prin care identificam cand  parcurgem lista de temperaturi din lista oids'''
class TEMPERATURES(Enum):
    CELSIUS = 0
    KELVIN = 1
    FAHRENHEIT = 2



'''Indecsi pe care ii folosim sa identificam ce vrem in pachetul pdu trimis'''
class INDEX_PDU_PACKET(Enum):
    VERSION = 0
    COMMUNITY_STRING = 1
    PDU_TYPE = 2
    REQUEST_ID = 3
    ERROR_STATUS = 4      
    ERROR_INDEX = 5       
    VALUE = 6
    

class TAG(Enum):
    INTEGER = 0X02
    OCTET = 0X04
    NULL = 0X05
    OID = 0x06
    SEQUENCE = 0X30



SNMP_VERSION = '0000'
COMMUNITY_STRING = "PUBLIC"




IP_MANAGER = '10.119.200.39'
IP_AGENT = '10.119.200.199'
PORT_MANAGER_PDU = 161
PORT_MANAGER_TRAP = 162


class TRAP_KINDS(Enum):
    TRAP_COLD_START = 0 # facut
    TRAP_LINK_DOWN = 1 # facut 
    TRAP_LINK_UP = 2 # facut
    TRAP_AUTH_FAILURE = 3 # facut 
    TRAP_ENTERPRISE_SPECIFIC = 4 # facut 
 
SPECIFIC_TRAP_CODES = {
    OID.TEMPERATURE_CELSIUS_OID.value: 101,
    OID.CPU_OID.value: 102,
    OID.RAM_OID.value: 103,
    OID.MEMORY_OID.value: 104,
    OID.BATTERY_OID.value: 105
}

TRAP_TYPE_NAMES = {
    "0": "COLD START (0)", # facut 
    "1": "LINK DOWN (1)", # facut
    "2": "LINK UP (2)", # facut
    "3": "AUTH_FAILURE (3)", # facut
    "4": "ENTERPRISE SPECIFIC (4)" # facut  
}


'''Valori pentru limitele de actvare pentru TRAP-URI'''

BOUNDARIES_PARAMETERS_AGENT = {
    OID.SYSNAME_OID.value: ["laptop", "mihai"],
    OID.TEMPERATURE_CELSIUS_OID.value: [10, 95],
    OID.CPU_OID.value: [70],
    OID.RAM_OID.value: [75],
    OID.MEMORY_OID.value: [80],
    OID.BATTERY_OID.value: [15]
}

class BOUNDARY_TRAP(Enum):
    RED_LOW_TEMPERATURE = 10
    RED_HIGH_TEMPERATURE = 95
    YELLOW_LOW_TEMPERATURE = 15
    YELLOW_HIGH_TEMPERATURE = 65

    YELLOW_RAM_USAGE = 75
    RED_RAM_USAGE = 90

    YELLOW_CPU_USAGE = 70
    RED_CPU_USAGE = 80

    RED_MEMORY_USAGE = 90
    YELLOW_MEMORY_USAGE = 80

    YELLOW_BATTERY = 30
    RED_BATTERY = 15

MIB = namedtuple('OID', ['SYNTAX', 'ACCES', 'STATUS', 'UPPER_LIMIT_TRAP', "LOWER_LIMIT_TRAP", 'DESCRIPTION']) #MIB structure

'''Informatiile esentiale pentru fiecare'''

GENERAL_INFORMATION_OID ={
    OID.SYSNAME_OID.value:
        MIB(    'DISPLAY STRING',
                'READ-WRITE VALUE',
                'MANDATORY',
                'IS NOT HAVING a UPPER_LIMT_TRAP',
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'THE NAME OF THE AGENT'
                                    ),
    OID.TEMPERATURE_CELSIUS_OID.value:
        MIB(    'DISPLAY STRING',
                'READ-WRITE VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE TEMPERATURE OF THE AGENT (CELSIUS)'
                                    ),
    OID.TEMPERATURE_KELVIN_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE TEMPERATURE OF THE AGENT (KELVIN)'
                                    ),

    OID.TEMPERATURE_FAHRENHEIT_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE TEMPERATURE OF THE AGENT (FAHRENHEIT)'
                                    ),
    OID.CPU_OID.value:
         MIB(   'DISPLAY STRING',
                'READ-WRITE VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE CPU USAGE OF THE AGENT'
                                    ),
    OID.RAM_OID.value:
        MIB(    'DISPLAY STRING',
                'READ-WRITE VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_RAM_USAGE.value,
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'THE RAM USAGE OF THE AGENT'
                                    ),

    OID.MEMORY_OID.value:
        MIB(    'DISPLAY STRING',
                'READ-WRITE VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_MEMORY_USAGE.value,
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'THE DISK MEMORY USAGE OF THE AGENT'
                                    ),
    OID.BATTERY_OID.value:
        MIB(    'DISPLAY STRING',
                'READ-WRITE VALUE',
                'MANDATORY',
                'IS NOT HAVING a UPPER_LIMT_TRAP',
                BOUNDARY_TRAP.RED_BATTERY.value,
                'THE BATTERY OF THE AGENT'
                                    ),

    OID.UPTIME_OID.value:
        MIB(    'DISPLAY STRING',
                'READ-ONLY VALUE',
                'MANDATORY',
                'IS NOT HAVING a UPPER_LIMT_TRAP',
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'UPTIME  OF THE AGENT'
                                    )

}

