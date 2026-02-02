import tkinter as tk
import asyncio
from typing import Optional, Dict
import manager_utils
import constants
from handling import agents

root = tk.Tk()
menu = tk.Frame(root, width=300, bg="#333")
frame = tk.Frame(root, bg="#222")
terminal = tk.Frame(frame, bg="black", highlightbackground="#888", highlightthickness=2)
text = tk.Text(terminal, bg="#111", fg="green", font=("Consolas", 12))

flag: int = 0
agents_interface =  agents
oid_options_for_get_request = [
                constants.OID.SYSNAME_OID, 
                constants.OID.TEMPERATURE_CELSIUS_OID, 
                constants.OID.TEMPERATURE_KELVIN_OID,
                constants.OID.TEMPERATURE_FAHRENHEIT_OID,
                constants.OID.CPU_OID, 
                constants.OID.RAM_OID, 
                constants.OID.MEMORY_OID, 
                constants.OID.BATTERY_OID, 
                constants.OID.NO_SUCH_NAME_OID
            ]
oid_options_for_set_request = [
                constants.OID.SYSNAME_OID, 
                constants.OID.TEMPERATURE_CELSIUS_OID, 
                constants.OID.CPU_OID, 
                constants.OID.RAM_OID, 
                constants.OID.MEMORY_OID, 
                constants.OID.BATTERY_OID
            ]
selected_agent = tk.StringVar()
selected_option = tk.StringVar()
agent_dropdown = None
option_dropdown = None
input_subframe = None
loop = None
manager_task = None
agent_trace_id = None



def gui_log(msg: str, color: str = "green"):
    '''
    Funcție care afișează mesaje în interfață cu o culoare specifică.
    
    :param msg: mesajul de afișat
    :param color: culoarea textului (ex: "red", "white", "#FF0000"). Default: "green".
    '''
    text.tag_config(color, foreground=color)

    text.insert("end", msg + "\n", color)
    
    text.see("end")



def config():
    '''
    Functie care se ocupa cu configurarea interfetei noastre
    '''
    root.geometry("1000x700")
    root.config(bg="#444")
    root.title("SNMP Manager")
    menu.pack(side=tk.LEFT, fill=tk.Y)
    menu.pack_propagate(False)
    frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
    frame.grid_rowconfigure(0, weight=1)
    frame.grid_columnconfigure(0, weight=1)
    terminal.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
    terminal.grid_rowconfigure(0, weight=1)
    terminal.grid_columnconfigure(0, weight=1)
    text.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)



def create_agent_dropdown():
    '''
    Functie care creaza butonul de dropdown a aplicatiei prin care alegem agentul 
    caruia sa ii cerem informatiile care ne intereseaza despre el
    '''
    global agent_dropdown, agent_trace_id
    if agent_dropdown:
        return
    selected_agent.set("Choose agent")
    if agent_trace_id is None:
        agent_trace_id = selected_agent.trace_add("write", switch_option)
    agent_dropdown = tk.OptionMenu(menu, selected_agent, "Choose agent")
    agent_dropdown.config(bg="#444", fg="white", font=("Consolas", 12))
    agent_dropdown.pack(padx=20, pady=20)



def update_agent_dropdown():
    '''
    Functie care actualizeaza dropdown cu agenti din aplicatia noastra
    '''
    if agent_dropdown is None:
        create_agent_dropdown()
    menu_widget: tk.Menu = agent_dropdown["menu"]
    menu_widget.delete(0, "end")
    menu_widget.add_command(label="Choose agent", command=lambda: selected_agent.set("Choose agent"))
    for ag in agents_interface.keys():
        menu_widget.add_command(label=ag, command=lambda a=ag: selected_agent.set(a))
    if agents_interface:
        selected_agent.set(list(agents_interface.keys())[0])
        switch_option()
    else:
        selected_agent.set("Choose agent")



def destroy_agent_dropdown():
    '''
    Distruge agent_dropdown
    '''
    global agent_dropdown
    if agent_dropdown:
        agent_dropdown.destroy()
        agent_dropdown = None



def destroy_option_dropdown():
    '''
    Distruge optiunile pe care le avem asupra unui agent 
    '''
    global option_dropdown
    if option_dropdown:
        option_dropdown.destroy()
        option_dropdown = None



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
    #Get Request
    get_menu: tk.Menu = tk.Menu(option_menu, tearoff=0)
    for oid in oid_options_for_get_request:
        def get_cmd(oid_value = oid.value):
            destroy_input_subframe()
            selected_option.set("Choose Option")
            asyncio.run_coroutine_threadsafe(
                manager_utils.send_get_request(oid_value, selected_agent.get(), gui_log),
                loop
            )
        get_menu.add_command(
            label = oid.name,
            command = get_cmd
        )
    option_menu.add_cascade(label="Get Request", menu=get_menu)
    #Set Request
    
    set_menu: tk.Menu = tk.Menu(option_menu, tearoff=0)
    for oid in oid_options_for_set_request:
        set_menu.add_command(label=oid.name, command=lambda n=oid: set_option_selected(n.name))
    option_menu.add_cascade(label="Set Request", menu=set_menu)
    #Get Next Request
    def get_next_cmd():
        destroy_input_subframe()
        selected_option.set("Choose Option")
        asyncio.run_coroutine_threadsafe(
            manager_utils.send_get_next_request(selected_agent.get(), gui_log),
            loop
        )
    option_menu.add_command(
        label = "Get Next Request",
        command = get_next_cmd
    )



def switch_option(*_):
    '''
    Functie care modifica aspectul interfeti in funcite de optiunea 
    activa de pe choose agent
    
    '''
    manager_utils.current_selected_agent = selected_agent.get()

    if selected_agent.get() == "Choose agent":
        destroy_option_dropdown()
        destroy_input_subframe()
    else:
        create_option_dropdown()




def destroy_input_subframe():
    '''
    functie care distruge casuta de input pentru operatia de set_request
    '''
    global input_subframe
    if input_subframe:
        input_subframe.destroy()
        input_subframe = None




def set_option_selected(option: str):
    '''
    Functie prin care selectam oid pe care vrem sa il modificam,
    si noi parametri prin care modificam limitele de acticare a trap-ului.
    
    :param option: Description
    :type option: Tipul de optunea pe care il alegem
    (SYSNAME_OID, TEMPERATURE_CELSIUS_OID, CPU_OID, RAM_OID, MEMORY_OID, BATTERY_OID)
    '''
    global input_subframe

    selected_option.set(option)
    destroy_input_subframe()
    input_subframe = tk.Frame(menu, bg="#222")
    input_subframe.pack(pady=10)
    inner = tk.Frame(input_subframe, bg="#222")
    inner.pack()
    
    def button(cmd):
        tk.Button(inner, text="Set Value", command=cmd).pack(side=tk.LEFT, padx=5)
    
    if option == constants.OID.SYSNAME_OID.name:
        e = tk.Entry(inner, width=20)
        e.pack(side=tk.LEFT, padx=5)
    
        def set_name():
            try:
                value = e.get()
                
            except ValueError:
                gui_log("[Error] Empty name")
                return
            
            def succesful_change_of_name(new_name):
                destroy_input_subframe()

                selected_option.set("Choose Option")
                
                update_agent_dropdown()

                selected_agent.set(new_name)

                switch_option()

                
            asyncio.run_coroutine_threadsafe(
                manager_utils.send_set_request(
                    option,
                    selected_agent.get(), 
                    value1=value, 
                    gui_log=gui_log,
                    callback_function=succesful_change_of_name
                ), 
                loop
            )
            gui_log(f"[SET] {option} set to {value}")
            destroy_input_subframe()
            selected_option.set("Choose Option")
        button(set_name)
        return
    
    if option in [constants.OID.CPU_OID.name, constants.OID.RAM_OID.name, constants.OID.MEMORY_OID.name]:
        e = tk.Entry(inner, width=10)
        e.pack(side=tk.LEFT, padx=5)
    
        def set_numeric():
            try:
                value = int(e.get())
            except ValueError:
                gui_log("[Error] Invalid number\n")
                return

            asyncio.run_coroutine_threadsafe(
                manager_utils.send_set_request(
                    option, 
                    selected_agent.get(),
                    value2=value, 
                    gui_log=gui_log
                ), 
                loop
            )
            gui_log(f"[SET] {option} set to {value}")
            destroy_input_subframe()
            selected_option.set("Choose Option")
        button(set_numeric)
        return

    if option == constants.OID.BATTERY_OID.name:
        e = tk.Entry(inner, width=10)
        e.pack(side=tk.LEFT, padx=5)
    
        def set_numeric():
            try:
                value = int(e.get())
            except ValueError:
                gui_log("[Error] Invalid number\n")
                return

            asyncio.run_coroutine_threadsafe(
                manager_utils.send_set_request(
                    option, 
                    selected_agent.get(),
                    value1=value, 
                    gui_log=gui_log
                ), 
                loop
            )
            gui_log(f"[SET] {option} set to {value}")
            destroy_input_subframe()
            selected_option.set("Choose Option")
        button(set_numeric)
        return

    e1 = tk.Entry(inner, width=10)
    e2 = tk.Entry(inner, width=10)
    e1.pack(side=tk.LEFT, padx=5)
    e2.pack(side=tk.LEFT, padx=5)

    def set_values():
        try:
            value1 = int(e1.get())
            value2 = int(e2.get())
        except ValueError:
            gui_log("[Error] Invalid numbers\n")
            return
        asyncio.run_coroutine_threadsafe(
            manager_utils.send_set_request(
                option, 
                selected_agent.get(),
                value1=value1, 
                value2=value2, 
                gui_log=gui_log
                ), 
            loop
        )
        gui_log(f"[SET] {option} set to {value1}, {value2}")
        destroy_input_subframe()
        selected_option.set("Choose Option")
    button(set_values)



def toggle_pooling():
    '''
    Functie prin care activam optiunea pooling.
    '''
    manager_utils.pooling_enabled = not manager_utils.pooling_enabled

    if manager_utils.pooling_enabled:
        gui_log("[Pooling] Enabled")
    else:
        gui_log("[Pooling] Disabled")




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

