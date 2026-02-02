# <a name="bookmark=id.gmbiihh396au"></a>**proiectrcp2025-link-leap**
# <a name="bookmark=id.lgz9r3sm6gyr"></a>**Implementare SNMP. Aplicatie demonstrativa.**

In contextul societatii moderne, schimbul rapid, sigur si structurat de informatii este esential pentru coordonarea proceselor si mentinerea stabilitatii infrastructurilor tehnologice. In acest sens, protocoalele de comunicare au un rol central in asigurarea transmisiei coerente a datelor, realizand astfel diverse standarde pentru transmisia informatiilor.

In cadrul acestei lucrari este analizat si demonstrat modul de functionare al protocolului *SNMP* **(Simple Network Management Protocol)**, prin realizarea unei aplicatii demonstrative.

## Cuprins

1. [Ce reprezinta SNMP](#1-ce-reprezinta-snmp)
2. [Arhitectura SNMP](#2-arhitectura-snmp)
   - [Scopul arhitecturii](#21-scopul-arhitecturii)
   - [Structura proiectului](#22-structura-proiectului)
   - [MIB](#23-mib)
   - [OID](#24-oid)
   - [Mod de transmitere a datelor](#25-mod-de-transmitere-a-datelor)
   - [Operatii SNMP](#26-operatii-snmp)
3. [ASN.1](#3-asn1)
   - [Ce reprezinta ASN.1](#31-ce-reprezinta-asn1)
   - [Utilizare in SNMP](#32-utilizare-in-snmp)
   - [Mod de implementare](#33-mod-de-implementare)
4. [Detalierea Operatiilor](#4-detalierea-operatiilor)
5. [Arhitectura aplicatiei demonstrative SNMP](#5-arhitectura-aplicatiei-demonstrative-snmp)
6. [Dezavantaje ale protocolului SNMP](#6-dezavantaje-ale-protocolului-snmp)
7. [Interfatare](#7-interfatare)
8. [Referinte bibliografice](#8-referinte-bibliografice)

   
# 1. Ce reprezinta SNMP?

SNMP (Simple Network Management Protocol) este un protocol **standard de internet** pentru **colectarea si organizarea informatiilor** despre dispozitivele pe **retele IP** si pentru modificarea informatiei pentru schimbarea comportamentului.

# 2. Arhitectura SNMP

![Screenshot of a comment on a GitHub issue showing an image, added in the Markdown, of an Octocat smiling and raising a tentacle.](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/65b41b9f01c419e1abaea4486aeb7c603c25d2b3/imagini_proiect/Screenshot%202025-11-01%20at%2021.33.53.png)
Arhitectura protocolului SNMP este formata dintr-o colecție de stagii de management   si element de rețea (de exemplu: *hosts*, *gateways*, *terminal servers* )

## 2.1 Scopul Arhitecturii

1\. Sa <ins>minimizeze si sa reducă complexitatea funcțiilor</ins> de administrare pe care agentul ar fi trebuit in mod normal sa le facă el:

   
**a. Este redus costul de întreținere software al agentului**

**b. Instrucțiunile de întreținere sunt ușor de înțeles fiind folosite de dezvoltatori sistemului de întreținere**

2\.Paradigma functionala de monitorizare si control a agentului  <ins>sa fie cât mai mai  predispusă</ins> la schimbări care pot surveni la modificările neașteptate ale rețelei.

3\.Protocolul sa fie cat mai <ins>independent de arhitectura agentilor</ins2>. Protocolul SNMP oferă o soluție asupra managementului de rețea sub următoarele idei:

**1\. scopul informațiilor transmise de către protocol**

**2\. reprezentarea informațiilor transmise de către protocol**

**3\. operatiile asupra informațiilor de către protocol**

**4\. cum este interpretat schimbul de operații intre entități aflate in rețea**

**5\. relațiile  administrative dintre entitățile de management**

**6\. Forma si sensul informațiilor de administrare**

## 2.2. Structura Proiectului

Protocolul SNMP prezinta urmatoarele componente aflate in corelatie:

1\. **Managerul SNMP** - trimite cereri si primeste raspunsuri de la agenti, poate modifica configurari daca agentul permite

2\. **Agentul SNMP** - stocheaza informatiile dispozitivului, raspunde la cererile managerului si poate trimite alerte de tip Trap

3\. **MIB** - baza de date care contine variabile organizate ierarhic sub forma de arbore

4\. **OID** - fiecare variabila din MIB are un identificator unic (OID)

5\. **PDU** - mesajele protocolului de transmitere a datelor

![](Aspose.Words.d1dfe182-e627-4d5e-9a19-e1f1e4298eef.001.png)
![Screenshot of a comment on a GitHub issue showing an image, added in the Markdown, of an Octocat smiling and raising a tentacle.](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/65b41b9f01c419e1abaea4486aeb7c603c25d2b3/imagini_proiect/WhatsApp%20Image%202025-11-01%20at%2021.14.06.jpeg)
## Definirea Relațiilor administrative 
**Arhitectura SNMP (Simple Network Management Protocol)** definește relațiile administrative dintre entitățile de management și dispozitivele de rețea. Entitățile aplicație și agenții SNMP comunică în cadrul unor comunități identificate prin nume de comunitate, iar autentificarea mesajelor este realizată prin servicii de autentificare specifice. Accesul la obiectele din baza de date MIB este controlat prin profiluri de comunitate, care asociază moduri de acces (READ-ONLY, READ-WRITE) cu vizualizări MIB (MIB views). Politicile de acces SNMP stabilesc drepturile fiecărei comunități asupra obiectelor MIB, iar politicile de tip proxy permit agenților să gestioneze dispozitive neaccesibile direct sau să aplice mecanisme complexe de control al accesului.


## 2.3. MIB

 <ins>Management Information Base (MIB)</ins> este o baza de date care stocheaza informatii despre dispozitivele de retea, organizate intr-o <ins>structura ierarhica</ins>. Este utilizata pentru a permite sistemelor de gestionare a retelei sa <ins>monitorizeze si sa controleze dispozitivele</ins>.

Fiecare informatie este identificata printr-un <ins>identificator de obiect (OID) unic</ins>, iar <ins>MIB traduce aceste date intr-un format lizibil de catre administratorii de retea</ins>. Structurat ierarhic ca un arbore, MIB-ul are mai multe ramuri, unde fiecare dintre acestea reprezinta o componenta a dispozitivului de retea, iar fiecare frunza este o variabila specifica sau o portiune de date. Astfel, MIB-urile descriu proprietatile fiecarui obiect despre care un dispozitiv poate raporta numele, tipul de date sau permisiunile de acces.
```python
MIB = namedtuple('OID', ['SYNTAX', 'ACCES', 'STATUS', 'UPPER_LIMIT_TRAP', "LOWER_LIMIT_TRAP", 'DESCRIPTION']) #MIB structure

'''Informatiile esentiale pentru fiecare'''

GENERAL_INFORMATION_OID ={
    constants.OID.SYSNAME_OID.value:
        MIB(    'DISPLAY STRING',
                'READ-WRITE VALUE',
                'MANDATORY',
                'IS NOT HAVING a UPPER_LIMT_TRAP',
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'THE NAME OF THE AGENT'
                                    ),
    constants.OID.TEMPERATURE_CELSIUS_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE TEMPERATURE OF THE AGENT (CELSIUS)'
                                    ),
    constants.OID.TEMPERATURE_KELVIN_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE TEMPERATURE OF THE AGENT (KELVIN)'
                                    ),

   constants.OID.TEMPERATURE_FAHRENHEIT_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE TEMPERATURE OF THE AGENT (FAHRENHEIT)'
                                    ),
    constants.OID.CPU_OID.value:
         MIB(   'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_HIGH_TEMPERATURE.value,
                BOUNDARY_TRAP.RED_LOW_TEMPERATURE.value,
                'THE CPU USAGE OF THE AGENT'
                                    ),
    constants.OID.RAM_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_RAM_USAGE.value,
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'THE RAM USAGE OF THE AGENT'
                                    ),

   constants.OID.MEMORY_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                BOUNDARY_TRAP.RED_MEMORY_USAGE.value,
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'THE DISK MEMORY USAGE OF THE AGENT'
                                    ),
    constants.OID.BATTERY_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                'IS NOT HAVING a UPPER_LIMT_TRAP',
                BOUNDARY_TRAP.RED_BATTERY.value,
                'THE BATTERY OF THE AGENT'
                                    ),

   constants.OID.UPTIME_OID.value:
        MIB(    'DISPLAY STRING',
                'READ VALUE',
                'MANDATORY',
                'IS NOT HAVING a UPPER_LIMT_TRAP',
                'IS NOT HAVING a LOWER_LIMT_TRAP',
                'UPTIME  OF THE AGENT'
                                    )

}

```

![Implementarea unui MIB in protocolul SNMP](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/fa050eda09e211eda61c47273ffd4a779b8df3d5/imagini_proiect/snmpmibobjects.png)

## 2.4. OID

Fiecare OID este reprezentat unic in structura MIB astfel acesta sa nu existe mai multe instantieri pentru resursa agenților.

Identificarea OID-urilor:

Fiecare instanță a unui obiect definit în **MIB (Management Information Base)** este identificată în operațiile SNMP printr-un nume unic numit **nume de variabilă**. Acest nume este un **OBJECT IDENTIFIER (OID)** de forma <ins>*x.y*</ins>, unde <ins>*x*</ins> reprezintă obiectul definit în MIB, iar <ins>*y*</ins> identifică instanța specifică a acelui obiect.

Această strategie de denumire permite utilizarea eficientă a operației **GetNextRequest**, deoarece variabilele înrudite sunt organizate într-o ordine lexicografică continuă în cadrul MIB-ului.

Pentru obiectele fără convenții speciale, identificatorul instanței este *x.0*, unde *x* este numele obiectului din MIB. De exemplu, variabila **sysName** este identificată prin OID-ul <ins>*1.3.6.1.2.1.1.1.0*</ins>.

## 2.5. Mod de transmitere a datelor

Specificatiile protocolului: 

Comunicarea între entitățile de protocol SNMP se realizează prin **mesaje** transmise sub formă de **datagrame UDP**, codificate conform regulilor <ins>ASN.1.</ins> Fiecare mesaj SNMP conține **versiunea protocolului**, **numele comunității SNMP** și o **unitate de date de protocol (PDU)**.

Mesajele sunt recepționate, în mod implicit, pe **portul UDP 161**, cu excepția mesajelor de tip **Trap**, care sunt primite pe **portul UDP 162** pentru procesare suplimentară.

Implementările SNMP trebuie să poată gestiona mesaje de până la **484 octeți**, însă se recomandă suportul pentru datagrame mai mari atunci când este posibil, pentru a asigura o comunicare mai eficientă.

![Un pachet PDU in protocolul SNMP](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/fa050eda09e211eda61c47273ffd4a779b8df3d5/imagini_proiect/snmpv1pduformat.png)

Elementele de Procedura 

Actiunile top-level ale protocolului care generează un mesaj sunt următoare:

**1.Se construieste operatia PDU specifica** 
```python 
def create_option_dropdown():
    '''
    Functie de pe pe interfata care selecteaza optiunea pe care o doreste 
    managerul(Get_Request, Set_Request, Get_Next_Request), dar si pe care 
    o executa managerul nostru trimitand pachet PDU catre agentul 
    respectiv pe care il selecteaza
    '''
    global option_dropdown
    destroy_option_dropdown()
    selected_option.set("Choose Option")
    mb = tk.Menubutton(menu, textvariable=selected_option, bg="#444", fg="white", font=("Consolas", 12))
    mb.pack(padx=20, pady=20)
    option_dropdown = mb
    option_menu: tk.Menu = tk.Menu(mb, tearoff=0)
    mb["menu"] = option_menu
    # Get Requests
    get_menu: tk.Menu = tk.Menu(option_menu, tearoff=0)
    for oid in oid_options_for_get_request:
        get_menu.add_command(
            label=oid.name,
            command=lambda oid_value=oid.value: asyncio.run_coroutine_threadsafe(manager_utils.send_get_request(oid_value, selected_agent.get(), gui_log), loop)
        )
    option_menu.add_cascade(label="Get Request", menu=get_menu)
    # Set Requests
    set_menu: tk.Menu = tk.Menu(option_menu, tearoff=0)
    for oid in oid_options_for_set_request:
        set_menu.add_command(label=oid.name, command=lambda n=oid: set_option_selected(n.name))
    option_menu.add_cascade(label="Set Request", menu=set_menu)
    # Get Next Request
    option_menu.add_command(
        label="Get Next Request",
        command=lambda: asyncio.run_coroutine_threadsafe(
            manager_utils.send_get_next_request(selected_agent.get(), gui_log), 
            loop
        )
    )

```

**2\. Se trimite o cerere cu un OID specifica codificat prin ASN.1 împreună cu o adresa sursa si cu adresa destinație** 
```python
async def send_pdu_to_agent(pdu, agent_name, gui_log=None):
    '''
    Functie prin care trimitem pachetul catre manager
    
    :param pdu: pachetul pe care il trimitem catre agnet
    :param agent_name: numele agentului 
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    if not agent_name or agent_name not in agents:
        if gui_log:
            gui_log("[Error] No valid agent selected")
        return

    addr = agents[agent_name]

    await sent_pdu(
        socket_manager=manager_socket,
        ip_agent=addr[0],
        port_agent=addr[1],
        pdu_information=pdu
    )

    if gui_log:
        gui_log(f"[Send] PDU sent to {agent_name} -> {addr}")
```

**3\. Se realizează cererea data si se trimite OID cerut**
```python
async def sent_to_manager(message: str, socket_agent: socket.socket, ip_manager:str, port_manager: str):
    
    '''Functia care inglobeaza logica de transmitere a mesajelor de tip PDU catre manager.'''

    loop = asyncio.get_running_loop()

    bytes_transmit = message.encode()
    await loop.sock_sendto(socket_agent, bytes_transmit, (ip_manager, port_manager))

```

**4\.Se serializeaza obiectul dat si se obtiunea informația data prin OID-ul cerut** 
```python
def handle_response(parse_message, gui_log):
    """Primește și afișează într-un format clar răspunsul PDU de la agent."""
    #loop = asyncio.get_event_loop()
    # Așteptăm un pachet
    #data, addr = await loop.sock_recvfrom(socket_manager, 1024)
    #decoded = data.decode().strip()

   # print(parse_message)  # debug print

    if not parse_message:
        gui_log("[Error] Pachet gol primit de la agent.\n")
        return

    # PDU-urile sunt separate prin |
    #fields = decoded.split("|")
    fields = list(filter(lambda x: x!='', parse_message))
    #fields = parse_message
   # print(fields)          # debug print
   # print(len(fields))     # debug print
    print("[DEBUG] parse_message:", parse_message)

    # Un PDU corect are exact 10 câmpuri conform INDEX_PDU_PACKET
    if len(fields) != 10:
        gui_log(f"[Error] PDU primit invalid: {fields}")
        return

    
    version          = fields[constants.INDEX_PDU_PACKET.VERSION.value]
    community        = fields[constants.INDEX_PDU_PACKET.COMMUNITY_STRING.value]
    kind_msg         = fields[constants.INDEX_PDU_PACKET.KIND_OF_MESSAGE.value]
    pdu_id           = fields[constants.INDEX_PDU_PACKET.PDU_TYPE.value]
    oid              = fields[constants.INDEX_PDU_PACKET.OID.value]
    value            = fields[constants.INDEX_PDU_PACKET.VALUE.value]
    error_status     = fields[constants.INDEX_PDU_PACKET.ERROR.value]
    low_bound        = fields[constants.INDEX_PDU_PACKET.LOWER_BOUNDARY.value]
    high_bound       = fields[constants.INDEX_PDU_PACKET.HIGHER_BOUNDARY.value]
    new_name         = fields[constants.INDEX_PDU_PACKET.NEW_NAME.value]


    if oid == constants.OID.UPTIME_OID.value and " " in value:
        pass

    gui_log("\n================= RĂSPUNS DE LA AGENT =================")
    gui_log(f"SNMP Version:       {version}")
    gui_log(f"Community String:   {community}")
    gui_log(f"Kind of Message:    {kind_msg}")
    gui_log(f"PDU ID:             {pdu_id}")

    if oid != "undefined":
        gui_log(f"OID:                {oid}")

    if value != "value":
        gui_log(f"Value:              {value}")

    if error_status != str(constants.Error.noError.value):
        gui_log(f"Error Status:       {error_status}")

    if low_bound != "undefined":
        gui_log(f"Lower Boundary:     {low_bound}")

    if high_bound != "undefined":
        gui_log(f"Upper Boundary:     {high_bound}")

    if new_name != "undefined":
        gui_log(f"New Name:           {new_name}")

    gui_log("=======================================================\n")

```

La primirea unui mesaj SNMP, entitatea de protocol urmează o serie de pași pentru validare și procesare:

**1. **Analiza inițială:** mesajul primit (datagrama UDP) este analizat pentru a reconstrui un obiect ASN.1 corespunzător structurii *Message*. Dacă analiza eșuează, mesajul este ignorat.
1. **Verificarea versiunii:** se validează numărul versiunii SNMP. În caz de neconcordanță, mesajul este respins.
1. **Autentificarea:** entitatea transmite numele comunității, datele utilizatorului și adresele sursă/destinație către serviciul de autentificare. Dacă autentificarea eșuează, mesajul este respins și se poate genera un *trap* de notificare.
1. **Procesarea PDU:** dacă autentificarea reușește, obiectul ASN.1 rezultat este analizat pentru a obține structura *PDU*. Dacă analiza reușește, se selectează profilul comunității corespunzător și se procesează PDU-ul. Dacă rezultă un mesaj de răspuns, acesta este transmis de la aceeași adresă de transport către care a fost trimis mesajul inițial.

## 2.6. Operatii SNMP

Este obligatoriu ca orice implementare de SNMP sa suporte cele cinci operații de baza:

**1\. GetRequest-PDU**:  GetRequest-PDU este generat de managerul SNMP atunci cand aplicatia solicita  o cerere a informatiilor necesare obiectelor din MIB, agentii din aplicatia de transmisie.
```python
async def send_get_request(oid_value, agent_name, gui_log=None):
    '''
    Functie prin care gestionam un pachet de tip get_request
    
    :param oid_value: valoare oid-ului care ne intereseaza
    :param agent_name: agentul care ne intereseaza
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    pdu = await resolving_manager.resolve_get_request(oid_value, text_widget=None)
    
    await send_pdu_to_agent(pdu, agent_name, gui_log)

    if gui_log: gui_log(f"[GET] Sent PDU: {pdu}")
  
```

**2\. GetNextRequest-PDU**: GetNextRequest-PDU, generat de manager, este utilizat pentru parcurgerea secventiala a MIB-ului. Acesta solicita urmatorul obiect din MIB fata de cel indicat.
```python 
async def send_get_next_request(agent_name, gui_log=None):
    '''
    Functie prin care gestionam operatia get_next_request
    
    :param agent_name: numele agentului 
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    pdu = await resolving_manager.resolve_get_next_request()
    
    await send_pdu_to_agent(pdu, agent_name, gui_log)

    if gui_log: gui_log(f"[GET-NEXT] Sent PDU: {pdu}")

```

**3\. GetResponse-PDU**: GetResponse-PDU este generat de agentul care primeste solicitarea si va trimite raspunsul solicitat, iar in cazul in care OID-ul este inexistent in MIB, dimensiunea ar depasi spatiul in generarea unui raspuns sau nu se poate intoarce un raspuns direct, atunci aceasta va intoarce un index care reprezinta OID-ul unde s-a creat eroarea si tipul erorii.
```python
def handle_response(parse_message, gui_log):
    """Primește și afișează într-un format clar răspunsul PDU de la agent."""
    #loop = asyncio.get_event_loop()
    # Așteptăm un pachet
    #data, addr = await loop.sock_recvfrom(socket_manager, 1024)
    #decoded = data.decode().strip()

   # print(parse_message)  # debug print

    if not parse_message:
        gui_log("[Error] Pachet gol primit de la agent.\n")
        return

    # PDU-urile sunt separate prin |
    #fields = decoded.split("|")
    fields = list(filter(lambda x: x!='', parse_message))
    #fields = parse_message
   # print(fields)          # debug print
   # print(len(fields))     # debug print
    print("[DEBUG] parse_message:", parse_message)

    # Un PDU corect are exact 10 câmpuri conform INDEX_PDU_PACKET
    if len(fields) != 10:
        gui_log(f"[Error] PDU primit invalid: {fields}")
        return

    
    version          = fields[constants.INDEX_PDU_PACKET.VERSION.value]
    community        = fields[constants.INDEX_PDU_PACKET.COMMUNITY_STRING.value]
    kind_msg         = fields[constants.INDEX_PDU_PACKET.KIND_OF_MESSAGE.value]
    pdu_id           = fields[constants.INDEX_PDU_PACKET.PDU_TYPE.value]
    oid              = fields[constants.INDEX_PDU_PACKET.OID.value]
    value            = fields[constants.INDEX_PDU_PACKET.VALUE.value]
    error_status     = fields[constants.INDEX_PDU_PACKET.ERROR.value]
    low_bound        = fields[constants.INDEX_PDU_PACKET.LOWER_BOUNDARY.value]
    high_bound       = fields[constants.INDEX_PDU_PACKET.HIGHER_BOUNDARY.value]
    new_name         = fields[constants.INDEX_PDU_PACKET.NEW_NAME.value]


    if oid == constants.OID.UPTIME_OID.value and " " in value:
        pass

    gui_log("\n================= RĂSPUNS DE LA AGENT =================")
    gui_log(f"SNMP Version:       {version}")
    gui_log(f"Community String:   {community}")
    gui_log(f"Kind of Message:    {kind_msg}")
    gui_log(f"PDU ID:             {pdu_id}")

    if oid != "undefined":
        gui_log(f"OID:                {oid}")

    if value != "value":
        gui_log(f"Value:              {value}")

    if error_status != str(constants.Error.noError.value):
        gui_log(f"Error Status:       {error_status}")

    if low_bound != "undefined":
        gui_log(f"Lower Boundary:     {low_bound}")

    if high_bound != "undefined":
        gui_log(f"Upper Boundary:     {high_bound}")

    if new_name != "undefined":
        gui_log(f"New Name:           {new_name}")

    gui_log("=======================================================\n")

``` 


**4\. SetRequest-PDU**: SetRequest-PDU este trimis de catre manager catre unul dintre agenti. Acesta poate configura unui OID din MIB, daca agentul permite.
```python
async def send_set_request(option, agent_name, value1=None, value2=None, gui_log=None):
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
        value2=value2,
        text_widget=None
    )
    await send_pdu_to_agent(pdu, agent_name, gui_log)
    
    gui_log("Trimis!")    
    if not pdu:
        if gui_log:
            gui_log("[Error] Invalid set request\n")
    if gui_log: gui_log(f"[SET] Sent PDU: {pdu}")


```

**5\. Trap-PDU.**: Trap-PDU este trimis de unul dintre agenti catre manager, ca mesaj de alarma despre un eveniment, fara solicitarea managerului.
```python
def prepare_trap_packet(oid: str, **kwargs) -> str:
    """
    Construiește un TRAP curat și standardizat.
    Doar câmpurile relevante apar în pachet.
    """
    fields = [oid]

    
    for key, value in kwargs.items():
        if value is not None:
            fields.append(str(value))

    
    return "|".join(fields)


async def check_for_trap(socket: socket.socket, ip_manager: str, port_manager: int):
    """
    Loop care verifică periodic resursele și trimite TRAP-uri
    dacă valorile ies din limitele permise.
    """

    while True:
        await asyncio.sleep(10)
        temperature = extracting.extract_temperature_calculator(0)
        cpu_usage = extracting.extract_cpu_usage()
        ram_usage = extracting.extract_ram_usage()
        disk_usage = extracting.extract_memory_usage()
        battery_usage = extracting.extract_battery()

        # Trimitem TRAP-uri
        await check_oids(socket, ip_manager, port_manager, constants.OID.TEMPERATURE_CELSIUS_OID.value, temperature)
        await check_oids(socket, ip_manager, port_manager, constants.OID.CPU_OID.value, cpu_usage)
        await check_oids(socket, ip_manager, port_manager, constants.OID.RAM_OID.value, ram_usage)
        await check_oids(socket, ip_manager, port_manager, constants.OID.MEMORY_OID.value, disk_usage)
        await check_oids(socket, ip_manager, port_manager, constants.OID.BATTERY_OID.value, battery_usage)

        # Actualizare OIDS interne
        update_agent_oids(temperature, cpu_usage, ram_usage, disk_usage, battery_usage)

        
async def check_oids(sock: socket.socket, ip: str, port: int, oid: str, value: int):
    
    limit = BOUNDARIES_PARAMETERS_AGENT[oid][0]

    loop = asyncio.get_running_loop()

    # TRAP logic
    need_trap = False

    if oid == constants.OID.TEMPERATURE_CELSIUS_OID.value:
        low, high = BOUNDARIES_PARAMETERS_AGENT[oid]
        need_trap = value < low or value > high
    elif oid == constants.OID.BATTERY_OID.value:
        need_trap = value < limit
    else:
        need_trap = value > limit

    if not need_trap:
        return

    # Construim pachetul TRAP
    packet = prepare_trap_packet(oid, value=value).encode()
    #print("TRAP:", packet)

    # Trimitem TRAP-ul
    await loop.sock_sendto(sock, packet, (ip, port))


```






Trap-PDU este trimis de unul dintre agenti catre manager, ca mesaj de alarma despre un eveniment, fara solicitarea managerului.

# 3. ASN.1

## 3.1. Ce reprezinta ASN.1?

**Standardul ASN.1 (Abstract Syntax Notation One)** este un limbaj standardizat folosit pentru descrierea si codificarea  datelor transmise prin protocoale de telecomunicatii (ex: protocolul SNMP). Acesta este independent de implementarea limbajului si de fizica de transmisie a datelor, fiind utilizat in telecomunicatii sau alte domenii, pentru a defini structurile si codificarea mesajelor, acolo unde latimea de banda este redusa, iar costurile tranzactiilor trebuie sa fie reduse.

## 3.2. Utilizare in SNMP

Protocolul SNMP utilizeaza <ins>standardul ASN.1</ins> pentru a defini si codifica tipuri de date pentru mesajele de gestionare a retelei, asigurand interoperabilitatea intre manager si cei doi agenti SNMP, pe care ii ofera aplicatia prezentata. 

Abstract Syntax Notation One ofera un limbaj universal pentru definirea structurilor de date distincte, specificand modul in care aceste tipuri ar trebui reprezentate, independent de limbajul utilizat. Acest proces complex este redat prin utilizarea regulilor de codare de baza, numit <ins>BER (Basic Encoding Rules)</ins>.

BER utilizeaza un format <ins>Tag-Length-Value (TLV)</ins> pentru codificarea informatiilor. Astfel, formatul ofera prin standardul sau, tipul de date, lungimea si valoarea, continutul informatiilor. Fiecare valoare poate consta dintr-una sau mai multe valori codificate TLV, fiecare cu propriul identificator, lungime si continut.


1. Desi TLV cresc numarul de octeti transferati, faciliteaza introducerea de noi campuri in mesaje, care pot fi gestionate si de implementari vechi.
2. Predictibilitatea codificarii faciliteaza depanarea. 

## 3.3. Mod de implementare

In implementarea SNMP, standardul ASN.1 defineste ca si tip de date utilizate in mesaje, OBJECT IDENTIFIER(OID) avand ca scop definirea de obiecte precum SetRequest, GetRequest si altele.

Desi ASN.1 defineste aspectul datelor, are nevoie si de o modalitate de a le reprezenta ca un flux de octeti. SNMP utilizeaza BER pentru a specifica modul in care este codificat fiecare tip de date, asigurand un format consistent pentru transmiterea prin retea.

Fisierele Management Information Base(MIB), care definesc structura datelor de gestionare, sunt scrise folosind sintaxa ASN.1. Un dispozitiv SNMP utilizeaza acest MIB pentru a gestiona elemente specifice, iar tipurile de date ASN.1 definesc tipul fiecarui atribut din cadrul MIB.

ASN.1 este utilizat pentru a defini structura protocolului SNMP în sine. Tipurile de date precum GetRequest, SetRequest și GetResponse(SNMP PDU-uri) sunt definite folosind ASN.1 și apoi codificate folosind BER pentru a fi trimise în corpul mesajului PDU-ului.

**Functie care codifica pachetul <ins>PDU</ins> in format <ins>ASN.1</ins>**

```python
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

```

**Functie care decodifica pachetul <ins>PDU</ins> primit din format <ins>ASN.1</ins>**

```python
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


```

# 4. Detalierea Operatiilor

## 4.1\. Structura comuna pentru PDU
   ```
   RequestID ::=
                          INTEGER

                  ErrorStatus ::=
                          INTEGER {
                              noError(0),
                              tooBig(1),
                              noSuchName(2),
                              badValue(3),
                              readOnly(4)
                              genErr(5)
                          }

                  ErrorIndex ::=
                          INTEGER


                  -- variable bindings

                  VarBind ::=
                          SEQUENCE {
                              name
                                  ObjectName,

                              value
                                  ObjectSyntax
                          }

                  VarBindList ::=
                          SEQUENCE OF
                              VarBind
   ```

4.1.1\. **RequestID** – un număr întreg folosit pentru a identifica fiecare cerere SNMP și pentru a corela răspunsurile primite cu cererile corespunzătoare. În cazul transmisiilor prin servicii nesigure (ex. UDP), ajută și la detectarea mesajelor duplicate.

4.1.2\. **ErrorStatus** – un cod numeric care indică dacă a apărut o eroare în procesarea cererii (ex. valori precum noError, tooBig, noSuchName, badValue, readOnly, genErr).

4.1.3\. **ErrorIndex** – arată poziția variabilei care a cauzat eroarea, dacă există una.

4.1.4\.**VarBind** reprezintă o asociere între numele unei variabile (un obiect gestionat din rețea) și valoarea sa.

4.1.5\.**VarBindList** este o listă de astfel de asocieri.
Unele mesaje SNMP (de exemplu, GetRequest-PDU) folosesc doar numele variabilelor, nu și valorile acestora. Totuși, valoarea trebuie să respecte sintaxa ASN.1, iar de obicei se folosește valoarea NULL.

4.2\. **GetRequest-PDU**
   ```
   GetRequest-PDU ::=
                      
                          IMPLICIT SEQUENCE {
                              request-id
                                  RequestID,

                              error-status        -- always 0
                                  ErrorStatus,

                              error-index         -- always 0
                                  ErrorIndex,

                              variable-bindings
                                  VarBindList
                          }


   ```
**GetRequest-PDU** este un tip de mesaj SNMP generat de o entitate de protocol la cererea unei aplicații SNMP. Scopul său este de a solicita valorile unor obiecte gestionate (din MIB – Management Information Base) de la un agent de rețea.

Structura mesajului GetRequest-PDU conține următoarele câmpuri:

4.2.1\.**request-id** – identifică cererea și permite corelarea cu răspunsul;

4.2.2\.**error-status** – are valoarea 0 (fără eroare);

4.2.3\.**error-index** – are valoarea 0;

4.2.4\.**variable-bindings** – lista obiectelor (nume de variabile) pentru care se solicită valorile.

După primirea unui **GetRequest-PDU**, entitatea de protocol care îl recepționează reacționează conform următoarelor reguli:

Dacă un obiect solicitat nu există în MIB-ul vizibil pentru entitate, se trimite un GetResponse-PDU cu error-status = **noSuchName** și error-index corespunzător obiectului lipsă.

Dacă un obiect solicitat este de tip agregat (nu poate fi returnat direct), se trimite un GetResponse-PDU cu aceleași valori de eroare **(noSuchName, error-index corespunzător)**.

Dacă dimensiunea răspunsului ar depăși limita locală, se trimite un GetResponse-PDU cu error-status = **tooBig** și error-index = 0.

Dacă valoarea unui obiect nu poate fi obținută din alte motive, se trimite un GetResponse-PDU cu error-status = **genErr** și error-index corespunzător obiectului problematic.

Dacă niciuna dintre aceste condiții nu este încălcată, agentul trimite un GetResponse-PDU care conține numele și valorile tuturor variabilelor solicitate. În acest caz, error-status = **noError** și error-index = 0, iar request-id este același ca în cererea originală.

![Ce se intampla in momentul unui getRequest](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/fa050eda09e211eda61c47273ffd4a779b8df3d5/imagini_proiect/snmpget.png)

4.3\. **GetNextRequest-PDU**
   ```
    GetNextRequest-PDU ::=
                      [1]
                          IMPLICIT SEQUENCE {
                              request-id
                                  RequestID,

                              error-status        -- always 0
                                  ErrorStatus,

                              error-index         -- always 0
                                  ErrorIndex,

                              variable-bindings
                                  VarBindList
                          }
   ```
**GetNextRequest-PDU** are o structură identică cu GetRequest-PDU, diferența fiind doar tipul PDU-ului indicat. Acest mesaj este generat de o entitate de protocol SNMP la cererea aplicației sale și are rolul de a obține următorul obiect, în ordine lexicografică, din baza de informații de management (MIB).

Structura sa conține câmpurile:

4.3.1\.**request-id** – identifică cererea curentă;

4.3.2\.**error-status** – setat la 0 (fără eroare);

4.3.3\.**error-index** – setat la 0;

4.3.4\.**variable-bindings** – lista de variabile pentru care se solicită obiectele următoare din MIB.

După primirea unui GetNextRequest-PDU, entitatea de protocol care îl recepționează aplică următoarele reguli:

Dacă un nume de obiect din listă nu are un succesor lexicografic în MIB-ul disponibil, se trimite un GetResponse-PDU cu **error-status = noSuchName** și error-index corespunzător obiectului problematic.

Dacă răspunsul ar depăși dimensiunea maximă admisă local, se trimite un GetResponse-PDU cu **error-status = tooBig** și error-index = 0.

Dacă valoarea succesorului lexicografic al unui obiect nu poate fi obținută din alte motive, se trimite un GetResponse-PDU cu **error-status = genErr** și error-index corespunzător.

4.4\. **GetResponse-PDU**
   ```
      GetResponse-PDU ::=
                      [2]
                          IMPLICIT SEQUENCE {
                              request-id
                                  RequestID,


                              error-status
                                  ErrorStatus,

                              error-index
                                  ErrorIndex,

                              variable-bindings
                                  VarBindList
                          }
   ```

**GetResponse-PDU** are o structură identică cu GetRequest-PDU, diferența constând doar în tipul PDU-ului specificat. Acest mesaj este folosit pentru a transmite răspunsurile la cererile SNMP de tip GetRequest, GetNextRequest sau SetRequest.
Structura mesajului include:

4.4.1\.**request-id** – identifică cererea la care se răspunde, permițând corelarea dintre cerere și răspuns;

4.4.2\.**error-status** – indică dacă s-a produs o eroare în procesarea cererii (de exemplu: noError, tooBig, noSuchName, genErr etc.);

4.4.3\.**error-index** – arată poziția variabilei care a cauzat eroarea, dacă este cazul;

4.4.4\.**variable-bindings** – lista de perechi (nume–valoare) corespunzătoare obiectelor gestionate din MIB.

GetResponse-PDU este generat exclusiv ca răspuns la una dintre cererile menționate, conform regulilor definite pentru fiecare tip de PDU.

La primirea unui astfel de mesaj, entitatea de protocol destinatară transmite conținutul către aplicația SNMP locală pentru procesare și afișare.
4.5\. **SetRequest-PDU**
   ```
      SetRequest-PDU ::=
                      [3]
                          IMPLICIT SEQUENCE {
                              request-id
                                  RequestID,

                              error-status        -- always 0
                                  ErrorStatus,

                              error-index         -- always 0
                                  ErrorIndex,

                              variable-bindings
                                  VarBindList
                          }
   ```
**SetRequest-PDU** are o structură identică cu GetRequest-PDU, diferența fiind doar tipul PDU-ului specificat. Acest mesaj este folosit de o aplicație SNMP pentru a solicita modificarea valorilor unor obiecte gestionate din baza de informații MIB (Management Information Base).

Structura mesajului include:

4.5.1\.**request-id** – identificatorul unic al cererii;

4.5.2\.**error-status** – setat la 0 (fără eroare la momentul trimiterii);

4.5.3\.**error-index** – setat la 0;

4.5.4\.**variable-bindings** – lista obiectelor și noile valori care se doresc a fi setate.

După primirea unui SetRequest-PDU, entitatea de protocol care îl recepționează aplică următoarele reguli:

Dacă un obiect nu este disponibil pentru operații de tip set în MIB, se trimite un GetResponse-PDU cu **error-status = noSuchName** și error-index corespunzător obiectului respectiv.

Dacă valoarea transmisă nu respectă tipul, lungimea sau formatul cerut de obiectul respectiv, se trimite un GetResponse-PDU cu **error-status = badValue** și error-index corespunzător.

Dacă dimensiunea mesajului de răspuns ar depăși limita locală, se trimite un GetResponse-PDU cu **error-status = tooBig** și error-index = 0.

Dacă valoarea unui obiect nu poate fi modificată din alte motive, se trimite un GetResponse-PDU cu **error-status = genErr** și error-index corespunzător obiectului.

Dacă niciuna dintre aceste condiții de eroare nu este întâlnită, valorile specificate în lista de variabile sunt actualizate simultan în MIB, ca parte a aceleiași operații.

Entitatea destinatară trimite apoi un GetResponse-PDU cu **error-status = noError** și error-index = 0, confirmând executarea cu succes a operației.
![Ce se intampla in momentul unui setRequest](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/fa050eda09e211eda61c47273ffd4a779b8df3d5/imagini_proiect/snmpset.png)
4.6\. Trap-PDU
   ```
    Trap-PDU ::=
         [4]

              IMPLICIT SEQUENCE {
                 enterprise          -- type of object generating
                                     -- trap, see sysObjectID in [5]
                     OBJECT IDENTIFIER,

                 agent-addr          -- address of object generating
                     NetworkAddress, -- trap

                 generic-trap        -- generic trap type
                     INTEGER {
                         coldStart(0),
                         warmStart(1),
                         linkDown(2),
                         linkUp(3),
                         authenticationFailure(4),
                         egpNeighborLoss(5),
                         enterpriseSpecific(6)
                     },

                 specific-trap     -- specific code, present even
                     INTEGER,      -- if generic-trap is not
                                   -- enterpriseSpecific

                 time-stamp        -- time elapsed between the last
                   TimeTicks,      -- (re)initialization of the network
                                   -- entity and the generation of the
                                      trap

                 variable-bindings   -- "interesting" information
                      VarBindList
             }

 
   ```

![Cum arata un pachet TRAP in protocolul SNMP](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/fa050eda09e211eda61c47273ffd4a779b8df3d5/imagini_proiect/snmpv1trappduformat.png)

**Trap-PDU** este un tip special de mesaj SNMP utilizat pentru notificarea evenimentelor apărute la nivelul unei entități de rețea, fără a fi nevoie de o cerere prealabilă din partea managerului. Cu alte cuvinte, un agent SNMP trimite un Trap-PDU din proprie inițiativă atunci când detectează o situație semnificativă în rețea.

Structura mesajului Trap-PDU conține:

4.6.1\.**enterprise** – identificatorul obiectului (sau organizației) care generează trap-ul (de exemplu, sysObjectID din MIB);

4.6.2\.**agent-addr** – adresa rețelei a agentului care trimite trap-ul;

4.6.3\.**generic-trap** – tipul general al evenimentului, cu valori posibile:

>a\.coldStart(0) – agentul SNMP a fost repornit, iar configurația poate fi modificată;

>b\.warmStart(1) – agentul a fost repornit fără modificarea configurației;

>c\.linkDown(2) – a apărut o defecțiune pe una dintre legăturile de
comunicație;

>d\.linkUp(3) – o legătură de comunicație a fost restabilită;

>e\.authenticationFailure(4) – s-a primit un mesaj SNMP fără autentificare corectă;

>f\.egpNeighborLoss(5) – un vecin EGP (Exterior Gateway Protocol) a fost pierdut;
4.6.4\.specific-trap – un cod numeric care identifică evenimentul particular, folosit mai ales în cazul tipului enterpriseSpecific;

4.6.5\.enterpriseSpecific(6) – a avut loc un eveniment specific organizației, identificat prin câmpul specific-trap;


4.6.6\.time-stamp – timpul scurs de la ultima inițializare a entității de rețea până la apariția evenimentului;

4.6.7\.**variable-bindings** – lista de perechi (nume–valoare) care conțin informații suplimentare despre evenimentul raportat (interpretarea acestui câmp depinde de implementare).

Trap-PDU este generat de o entitate SNMP doar la cererea aplicației sale, iar modul de alegere a destinației (managerul care primește notificarea) depinde de implementare.

La primirea unui Trap-PDU, entitatea de protocol destinatară prezintă conținutul mesajului aplicației SNMP corespunzătoare pentru analiză sau jurnalizare.
# 5. Arhitectura aplicatiei demonstrative SNMP
In vederea realizarii acestei aplicatii demonstrative  protocolului SNMP, s-a ales o abordare **asincrona**, cu ajutorul modului asyncio, ca sa evitam numarul de resurse consumate la crearea unui thread cand se realizeaza crearea unei **noi conexiuni manager si agent** in cazul in care dorim sa conectam mai multi de doi agenti in reteaua noastra snmp.
Aplicatia a fost proiectata, avand 3 parti componente:

5.1\. **Interfata grafica** care va fi realizata cu modulul tkinter, va rula in event loop-ul principal , fiind separata de manager care va lucra pe un event loop.
```python
def create_interface():
    '''
    Functie prin care initializam interfata managerului.
    '''
    global loop
    config()
    create_agent_dropdown()
    tk.Button(menu, text="Pooling", command=toggle_pooling, bg="#444", fg="white", font=("Consolas", 12)).pack(side=tk.BOTTOM, pady=20)
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    loop.create_task(
        manager_utils.manager_main_function(
            gui_log=gui_log,
            update_dropdown=update_agent_dropdown
        )
    )

    def poll_loop():
        loop.call_soon(loop.stop)
        loop.run_forever()
        root.after(50, poll_loop)

    def on_close():
        gui_log("[Manager] Shut down\n")

        manager_utils.stop_pooling.set()

        if manager_utils.manager_socket:
            manager_utils.manager_socket.close()

        try:
            loop = asyncio.get_running_loop()
            for task in asyncio.all_tasks(loop):
                if not task.done():
                    task.cancel()
            loop.stop()
        except RuntimeError:
            pass

        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_close)

    root.after(50, poll_loop)
    root.mainloop()


```

5.2\.**Managerul** se va conecta cu un agent in printr-un pachet de tip **trap (coldStart)** pe care il va trimte agentul cand se va porni. In urma acestui prim pachet trimis se vor obtine datele necesate  conexiuni dintre manager si agent se de care vor fi ca sa realizeze operatiile de request, set, response si trap. In contextul programarii asincrone aceste operatii vor fi realizate ca niste task-uri pe care agentii vor fi nevoiti sa le faca si sa le transmita managerului. 
```python
async def manager_main_function(gui_log, update_dropdown):
    global manager_socket
    loop = asyncio.get_running_loop()
    stop_pooling = asyncio.Event()
    
    conexiune_pdu = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_pdu.setblocking(False)
    conexiune_pdu.bind(('127.0.0.1', 5000))

    manager_socket = conexiune_pdu

    conexiune_trap = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_trap.setblocking(False)
    conexiune_trap.bind(('127.0.0.1', 5001))

    gui_log("[Manager] UDP sockets bind OK")

    t1 = loop.create_task(manager_udp_asincron(conexiune=conexiune_pdu, gui_log=gui_log, update_dropdown=update_dropdown))
    t2 = loop.create_task(handling.handle_trap(sock=conexiune_trap, gui_log=gui_log))
    t3 = loop.create_task(pooling_manager(socket=conexiune_pdu, gui_log=gui_log))
    try:
        await asyncio.gather(t1, t2, t3)
    except asyncio.CancelledError:
        pass
```

5.3\. **Agentul** va fi un proces cu totul separat de interfata grafica si manager, iar cu cel din urma va comunica prin intermediul socket-urilor, realizand cu acesta o comunincatie asincrona. Acesta va furniza informatiile necesare managerului, prin intermediului opeartii de pooling sau prin trap.
```python
async def agent_main_function():
    '''doar momentan pana ne dam seman cum putem rula mai multe procese pe un singur port'''
    print("am pornit")
    init_oids(sys.argv[1])
    port_udp = int(sys.argv[2])
    port_trap = int(sys.argv[3])
    conexiune_pdu = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_pdu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_pdu.setblocking(False)
    conexiune_pdu.bind(('127.0.0.1', port_udp))
    conexiune_trap = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    conexiune_trap.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    conexiune_trap.bind(('127.0.0.1', port_trap))
    current_loop = asyncio.get_running_loop()
    t1 = current_loop.create_task(agent_udp_asincron(conexiune_pdu))
    t2 = current_loop.create_task(trap.check_for_trap(socket = conexiune_trap, ip_manager= '127.0.0.1', port_manager = 5001 ))

    await t1
    await t2 
    

```


5.4.1\. **Pooling** la o anumita perioada de timp managerul va trimite o cerere pentru un anumit oid, iar agentul va fi nevoita sa ii trimita inforamtia pe care a cerut-o.
```python
async def pooling_manager(socket, gui_log):
    '''
    Functie prin care gestionam modul de pooling,
    
    :param socket: socket-ul prin care se primesc mesagele de tip pdu
    :param gui_log: pe ce interfata dorim sa sciriem mesajul nostru
    '''
    global agents, pooling_enabled
    while not stop_pooling.is_set():
        #await asyncio.sleep(0)
        #if agents:
        await asyncio.sleep(60)

        if not pooling_enabled or not agents:
            continue

        for agent_name, addr_agent in agents.items():
            message = await resolving_manager.resolve_get_next_request()
            await sent_pdu(
                        socket_manager=socket, 
                        ip_agent=addr_agent[0], 
                        port_agent=addr_agent[1], 
                        pdu_information=message
                    )
            gui_log(f"[Pooling] Sent Get-Next-Request to {addr_agent}")


```

5.4.2\. **Trap** daca o anumita resursa a agentului nu se mai afla in parametri normali de functionare, acesta va trimite un mesaj de instiitare managerului. 

Informatiile necesare fiecarui agent vor fi stocate intr-o structura de date tipica unui dictionar, avand cheia specifica id-ul procesului de agent.

In thread-ul managerului va exista o structura de date care va reprezinta MIB-ul protocolului nostru SNMP, care va detine toate informatiile necesare fiecarui OID al agentului, de exemplu ce fel de tip date este, daca este read-only. 


Principalele informatii pe care le vom include in aplicatia SNMP sunt :

1.numele agentului

2.procentul de cpu folosit

3.procentul de memorie ram folosita

4.memeoria hard-disk ocupata

5.temperatura care poate fi exprimata in grade Celsius, Kelvin, Fahrenheit

![Structura OID-ului in implementarea aplicataiei demonstrative SNMP](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/3bd524daf34f9332330902907375cbb8fc22895c/imagini_proiect/Blank%20diagram-6.png)


# 6. Dezavantaje ale protocolului SNMP
6.1\. **Securitate foarte slabă**: Autentificare prin *„community string”*, care este transmisă în clar (necriptat) prin rețea.
Oricine poate intercepta traficul SNMP și obține acces la informații de administrare.

6.2\.**Lipsa criptării**: Toate datele (inclusiv parolele și informațiile de sistem) sunt transmise fără criptare, deci pot fi interceptate ușor cu un sniffer (ex: Wireshark).

6.3\. **Funcționalitate limitată**: 

>6.3.1\.Setul de operații este minimal: Get, GetNext, Set și Trap;

>6.3.2\.Nu există suport pentru: Operații de tip „bulk” (colectare eficientă de date din tabele mari);

>6.3.3\.Transfer de fișiere MIB complexe;

>6.3.4\.Gestionarea erorilor avansată.

6.4\. **Lipsa mecanismelor de gestionare a erorilor**: SNMPv1 are mecanisme primitive de raportare a erorilor, doar câteva coduri generale (ex: tooBig, noSuchName, badValue).

6.5\.**Ineficiență în rețele mari**: Deoarece nu are operații de tip „bulk”, managerul trebuie să trimită multe cereri succesive pentru a colecta informații dintr-un tabel mare (ex: routing table).

6.6\.**Lipsa sincronizării și a fiabilității**:
Traps (notificările trimise de agenți) sunt trimise fără confirmare (unacknowledged) — dacă se pierd, managerul nu știe.
Nu există retransmisii sau confirmări ale mesajelor.
# 7. Interfatare
![Interfata grafica a aplicatiei demonstrative SNMP](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/main/imagini_proiect/WhatsApp%20Image%202025-12-27%20at%2015.36.45.jpeg)

Interfața grafică, destinată gestionării comunicației prin protocolul SNMPv1, a fost realizată utilizând biblioteca **Tkinter**, componentă standard a limbajului Python pentru dezvoltarea aplicațiilor cu interfață vizuală. Structura aplicației urmărește o organizare intuitivă, permițând utilizatorului să interacționeze rapid cu **agenții SNMP** monitorizați. Designul grafic adoptat reflectă principiile simplității și accesibilității, din modelul ilustrat în figura de mai jos.
Funcționalitatea interfeței a fost împărțită în trei elemente principale de control, fiecare având rolul de a gestiona o anumită operație specifică protocolului SNMPv1:



7.1\. **Butonul „Get”**:
La accesarea acestei opțiuni, aplicația afișează lista **agenților SNMP disponibili**. Utilizatorul selectează agentul dorit, iar sistemul inițiază o cerere de tip GET pentru a obține informațiile specifice din MIB-ul dispozitivului ales. Rezultatele sunt afișate în interfață sub forma unor mesaje sau tabele relevante.

7.2\. **Butonul „Set”**
Similar funcției „Get”, este prezentată lista agenților activi, iar după selectarea unuia dintre aceștia, utilizatorul are posibilitatea de a modifica o variabilă din MIB utilizând operația SET. Această acțiune permite administrarea directă a dispozitivului monitorizat, în limitele permisiunilor stabilite.
```python
def create_option_dropdown():
    '''
    Functie de pe pe interfata care selecteaza optiunea pe care o doreste 
    managerul(Get_Request, Set_Request, Get_Next_Request), dar si pe care 
    o executa managerul nostru trimitand pachet PDU catre agentul 
    respectiv pe care il selecteaza
    '''
    global option_dropdown
    destroy_option_dropdown()
    selected_option.set("Choose Option")
    mb = tk.Menubutton(menu, textvariable=selected_option, bg="#444", fg="white", font=("Consolas", 12))
    mb.pack(padx=20, pady=20)
    option_dropdown = mb
    option_menu: tk.Menu = tk.Menu(mb, tearoff=0)
    mb["menu"] = option_menu
    # Get Requests
    get_menu: tk.Menu = tk.Menu(option_menu, tearoff=0)
    for oid in oid_options_for_get_request:
        get_menu.add_command(
            label=oid.name,
            command=lambda oid_value=oid.value: asyncio.run_coroutine_threadsafe(manager_utils.send_get_request(oid_value, selected_agent.get(), gui_log), loop)
        )
    option_menu.add_cascade(label="Get Request", menu=get_menu)
    # Set Requests
    set_menu: tk.Menu = tk.Menu(option_menu, tearoff=0)
    for oid in oid_options_for_set_request:
        set_menu.add_command(label=oid.name, command=lambda n=oid: set_option_selected(n.name))
    option_menu.add_cascade(label="Set Request", menu=set_menu)
    # Get Next Request
    option_menu.add_command(
        label="Get Next Request",
        command=lambda: asyncio.run_coroutine_threadsafe(
            manager_utils.send_get_next_request(selected_agent.get(), gui_log), 
            loop
        )
    )
```
![Interfata grafica a aplicatiei demonstrative SNMP pentru optiunile GetRequest, SetRequest, GetNextRequest](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/3bd524daf34f9332330902907375cbb8fc22895c/imagini_proiect/Screenshot%202026-01-03%20at%2014.48.46.png)

![Interfata grafica pentru submeniul GetRequest](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/3bd524daf34f9332330902907375cbb8fc22895c/imagini_proiect/Screenshot%202026-01-03%20at%2014.48.53.png)

![Interfata grafica pentru submeniul SetRequest](https://github.com/TUIASI-AC-IoT/proiectrcp2025-link-leap/blob/3bd524daf34f9332330902907375cbb8fc22895c/imagini_proiect/Screenshot%202026-01-03%20at%2014.48.56.png)

Prin combinarea acestor funcții, interfața asigură o modalitate eficientă și accesibilă de monitorizare și configurare a agenților SNMP, facilitând procesul de administrare a rețelei într-un mod vizual și intuitiv.
# 8. Referinte bibliografice

1\. [RFC 1157](https://www.ietf.org/rfc/rfc1157.txt?number=1157$0)


2\.[Holger Grandy: ASN1-light: A Verified Message Encoding for Security Protocols](https://ieeexplore.ieee.org/document/4343936$0)



3\. [SNMP and Potential ASN.1 Vulnerabilities](https://sansorg.egnyte.com/dl/cXb3ymG9kmp9)



4\.[ASN.1 Abstract Syntax Notation One](https://www.oss.com/asn1/resources/asn1-made-simple/asn1-quick-reference/basic-encoding-rules.html)

