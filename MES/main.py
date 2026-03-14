import time
from MyOPCUAConnector import OPCUAConnector
from MyMachine import Machine
from MyConveyor import Conveyor
from MyWarehouse import Warehouse
from MyMESController import MESController


# ──────────────────────────────────────────────
# Simulated orders
# ──────────────────────────────────────────────
# Structure of each order:
#    {
#        "name": string,
#        "NIF": number,
#        "OrderID": number,
#        "orders": [order, order, ...],
#    }
#   name – Name identifying the client
#   NIF – Name client’s Fiscal Identification Number
#   OrderID– order number (number given by the client)
#   type – work-piece type being ordered
#   quantity– quantity being ordered
#   DDate– Delivery Date (integer)
#   Penalty– penalty (value in €) incurred for each day of delay in delivering the order

SIMULATED_ORDERS = [
    {
        "name": "Cliente A",
        "NIF": 123456789,
        "OrderID": 1,
        "orders": [{"type": 5, "quantity": 10, "DDate": 3, "Penalty": 50}],
    },
    {
        "name": "Cliente B",
        "NIF": 987654321,
        "OrderID": 2,
        "orders": [{"type": 6, "quantity": 5, "DDate": 2, "Penalty": 60}],
    },
    {
        "name": "Cliente C",
        "NIF": 555444333,
        "OrderID": 3,
        "orders": [{"type": 7, "quantity": 7, "DDate": 4, "Penalty": 45}],
    },
]

MACHINES = [
    ["M1a", ["T1","T2","T3"]],
    ["M1b", ["T2","T3","T4"]],
    ["M2a", ["T2","T3","T4"]],
    ["M2b", ["T3","T4","T5"]],
    ["M3a", ["T3","T4","T5"]],
    ["M3b", ["T4","T5","T6"]],
    ["M4a", ["T4","T5","T6"]],
    ["M4b", ["T5","T6","T1"]],
    ["M5a", ["T5","T6","T1"]],
    ["M5b", ["T6","T1","T2"]],
    ["M6a", ["T6","T1","T2"]],
    ["M6b", ["T1","T2","T3"]]
]


# ──────────────────────────────────────────────
# Run program
# ──────────────────────────────────────────────
if __name__ == "__main__":
    # Connect to OPC UA COdesys's Server
    connector = OPCUAConnector("opc.tcp://localhost:4840")
    connector.connect()

    # Initialize plant floor components
    machines = [Machine(name=machine[0], tools=machine[1]) for machine in MACHINES]
    conveyors = [Conveyor(id=i/2, machine1=machines[i], machine2=machines[i+1]) for i in range(0, len(machines), 2)]
    warehouses = [Warehouse(1), Warehouse(2)]
    print("Machines, conveyors and warehouses initialized!")

    # DEBUG -------------------------------
    #pos = 0
    #connector.set_value("CIN_WOUT", pos, 1, ua.VariantType.UInt16) # UInt16 is a Word
    #connector.set_value("CIN_WOUT", pos, 0, ua.VariantType.UInt16)
    #connector.disconnect()
    #exit()
    # -------------------------------------

    # Initialize MES Controller
    mes = MESController(connector, machines, conveyors, warehouses)
    print("MES Controller initialized!\n")
    mes.load_orders(SIMULATED_ORDERS)

    try:
        while mes.production_queue:
            mes.start_production()
            time.sleep(2)  # small interval between orders
        print("⏹  Interrupted by the user.")
    finally:
        connector.disconnect()
