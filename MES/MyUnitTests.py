from MyOrder import Order
from MyWarehouse import Warehouse
from MyConveyor import Conveyor
from MyPiece import Piece
from MyMachine import Machine

# -----------------------------------------------------------------------------
# Create some sample orders
# -----------------------------------------------------------------------------
def make_demo_orders():
    return [
        Order(type=5, quantity=1, DDate=3, Penalty=50),
        Order(type=7, quantity=2, DDate=2, Penalty=30),
        Order(type=9, quantity=1, DDate=1, Penalty=20),
    ]

# -----------------------------------------------------------------------------
# Debug entry‑point
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    print("----------------UNIT TESTS----------------")

    # MyOrder.py tests
    print("\n---------------------------------------")
    print("\nMyOrder.py TESTS:")
    TEST_ORDERS = [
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

    # Test all orders
    for test_order in TEST_ORDERS:
        print(f"------------------------------ Wants to produce P{test_order["orders"][0]["type"]} ")
        order4test = Order(test_order)
        path, total = order4test.most_efficient_path(order4test.order_orders[0])
        print("Best path (total", total, "s):")
        for src, dst, tool, t in path:
            print(f"  P{src} → P{dst} with {tool} ({t}s)")
        print("Path is of type:", type(path), "Path:", path)



    # MyPiece.py tests
    print("\n---------------------------------------")
    print("\nMyPiece.py TESTS:")
    piece4test = Piece(1, 1, 7, path)
    print(f"Piece: \n-Order ID: {piece4test.order_id} \n-Current Type: {piece4test.current_type} \n-Final Type: {piece4test.final_type} \n-Path: {piece4test.path}")



    # MyWarehouse.py tests
    print("\n---------------------------------------")
    print("\nMyWarehouse.py TESTS:")
    W4test = Warehouse(1)
    print("Initial stock:", W4test.pieces, "type", type(W4test.pieces))
    for test_order in TEST_ORDERS:
        print("Adding new piece to W4test...")
        order4test = Order(test_order)
        path, total = order4test.most_efficient_path(order4test.order_orders[0])
        piece4test = Piece(order4test.order_id, path[0][0], path[-1][1], path)
        W4test.add_piece(piece4test)
        print("W4test stock after update:", W4test.pieces, "type", type(W4test.pieces))
    
    print("Piece to be removed:")
    print(f"-Order ID: {piece4test.order_id} \n-Current Type: {piece4test.current_type} \n-Final Type: {piece4test.final_type} \n-Path: {piece4test.path}")
    print("Removing last piece...")
    W4test.remove_piece(piece4test)
    print("W4test stock after update:", W4test.pieces, "type", type(W4test.pieces))



    # MyMachine.py tests
    print("\n---------------------------------------")
    print("\nMyMachine.py TESTS:")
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
    machines4test = [Machine(name=machine[0], tools=machine[1]) for machine in MACHINES]
    for machine in machines4test:
        print(f"Machine {machine.name} has tools: {machine.tools}")



    # MyConveyor.py tests
    print("\n---------------------------------------")
    print("\nMyConveyor.py TESTS:")
    conveyors4test = [Conveyor(id=1, machine1=machines4test[i], machine2=machines4test[i+1]) for i in range(0, len(machines4test), 2)]

    for conveyor in conveyors4test:
        print(f"Conveyor {conveyor.id} has machines {conveyor.machines[0].name} (with tools: {conveyor.machines[0].tools}) and {conveyor.machines[1].name} (with tools: {conveyor.machines[1].tools})")

