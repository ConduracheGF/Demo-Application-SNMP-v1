import psutil
from datetime import datetime
from math import floor
import sys
sys.path.append("..")
import constants

'''Fiseier in care se afla functiile de extragere oid pentru agentul nostru astfel.'''



def convert_temperature(temp: float, option)->float:
    
    '''Converteste temperatura
    0-> celsius
    1-> kelvin
    2-> fahrenheit'''

    temperature = temp
    if option == 1:
        temperature = temp + 273.15
    elif option == 2:
        temperature = temp * 1.8 + 32

    return temperature



def extract_temperature_calculator(option: int) -> float | str:
    
    '''Extrage temperatura agentului'''
    
    if  option != 0 and option != 1 and option != 2:
        return int(constants.Error.badValue.value)
    temp = psutil.sensors_temperatures().get('acpitz')[0].current
    return convert_temperature(temp, option)



def extract_cpu_usage()->float:

    '''Extrage cpu usage din agent'''
    
    cpu_usage = psutil.cpu_percent()
    return cpu_usage



def extract_ram_usage() ->float:
    
    '''Extrage ram usage din agent'''
    
    ram_usage = psutil.virtual_memory().percent
    return ram_usage



def extract_memory_usage()->float:
    
    '''Extrage memory disk din agent'''
    
    memory_usage = psutil.disk_usage('/').percent
    return memory_usage



def extract_uptime()->datetime:
    
    '''Extrage timpul de cand este pornist agentul'''
    
    uptime = psutil.boot_time()
    usage = datetime.fromtimestamp(uptime)
    return usage



def extract_battery()->float:
    
    '''Extrage procentajul de baterie al agentului'''
    
    battery = psutil.sensors_battery().percent
    return floor(battery)
