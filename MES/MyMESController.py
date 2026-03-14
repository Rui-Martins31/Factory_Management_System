from MyOPCUAConnector import OPCUAConnector
from MyOrder import Order
from MyPiece import Piece
from MyMachine import Machine
from MyConveyor import Conveyor
from MyWarehouse import Warehouse
from opcua import ua
import time

class MESController:
    """Scheduler that processes orders."""

    def __init__(self, opcua_connector:OPCUAConnector, machines:list[Machine], conveyors:list[Conveyor], warehouses:list[Warehouse]):
        self.opcua = opcua_connector
        self.production_queue:list[Order] = []
        self.machines:list[Machine] = machines
        self.conveyors:list[Conveyor] = conveyors
        self.warehouses:list[Warehouse] = warehouses

    # --------------------
    def load_orders(self, orders: list[dict]) -> None:
        """Loads orders into the system"""
        for order in orders:
            self.production_queue.append(Order(order))
            print("Orders queued:", order)

    # --------------------
    # Coisas a implementar: neste momento as ordens são processadas em série.
    # Seria interessante implementar um modelo em paralelo
    def start_production(self) -> None:
        if not self.production_queue:
            print("No order to be processed.")
            return
        queueOrder = self.production_queue.pop(0)
        
        for order in queueOrder.order_orders:
            print("\n🔧 Processing order:", order)
            self.produce_order(order, queueOrder)

    # --------------------
    def produce_order(self, order:dict, queueOrder: Order):
        """Executes the production of an order"""

        final_type = order["type"]
        amount = order["quantity"]
        path, cost = queueOrder.most_efficient_path(order)

        # Generate initial pieces
        offset = 0
        startingPiece = path[0][0]
        print("Preparing base pieces...")
        for i in range(amount):
            # Write on CIN_WOUT var
            self.opcua.set_value("CIN_WOUT", offset, startingPiece, ua.VariantType.UInt16) # UInt16 is a Word
            time.sleep(1) # delay for 1s
            self.opcua.set_value("CIN_WOUT", offset, 0, ua.VariantType.UInt16)
            
            # Create piece and add to warehouse
            piece = Piece(queueOrder.order_id, startingPiece, final_type, path)
            self.warehouses[0].add_piece(piece)
            print(f"    + Piece {piece} added to warehouse {self.warehouses[0].id}.")

            offset = offset + 1 if offset < 3 else 0     # cycles through each CIN_WOUT

        # DEBUG
        #print("Warehouse 1 content:", self.warehouses[0].pieces)
        #print("Warehouse 2 content:", self.warehouses[1].pieces)

        # Distribute piece to the conveyors
        for index, iter in enumerate(path):
            if iter[0] == 1:    # This is just for testing purposes. It should be removed later on

                # Select pieces with the same order id
                piecesToDistribute = []
                for piece in self.warehouses[0].pieces:
                    if piece.order_id == queueOrder.order_id:
                        piecesToDistribute.append(piece)
                    
                self.distribute_pieces(piecesToDistribute, amount, iter[2], iter[3])
                
                # Add pieces to W2 - This section is for testing purposes. It should be removed later on
                print("\nAdding pieces to W2")
                for i in range(len(self.conveyors)):
                    for piece in self.conveyors[i].pieces:
                        self.warehouses[1].add_piece(piece)
                        print(f"    + Piece {piece} added to warehouse 2.")
                        #self.conveyors[i].remove_piece(piece)

                print("\nWaiting for pieces to be processed...")
                time.sleep(iter[3]) # Sleep until tools finish processing

                # Return to W1 after transformation or deliver order
                self.extract_from_W2(index==len(path)-1, amount, queueOrder.order_id)

        # Deliver order - This section is for testing purposes. It should be removed later on
        self.extract_from_W2(True, amount, queueOrder.order_id)


    # --------------------
    def distribute_pieces(self, pieces:list[Piece], amount:int, tool_in_need:str, time_in_tool:int):
        """Check which conveyors have the necessary tools
        Write on the ua vars to extract pieces from warehouse into the conveyor"""

        conv_id = 0
        machine_id = 0
        while amount != 0:
            #print(self.conveyors[conv_id].machines[machine_id].tools)
            #print(f"conv_id: {conv_id}; machine_id: {machine_id}")
            if tool_in_need in self.conveyors[conv_id].machines[machine_id].tools: # and not self.opcua.get_value("MACHINE_IS_WORKING", 2*conv_id+machine_id):
                # Check if tool is ready
                print("Checking if tool change is needed...")#, end=" ")
                #self.check_tool_change(tool_in_need, conv_id, machine_id)

                # Extract piece from W1 to conveyor
                time.sleep(1)
                self.opcua.set_value("AT_WOUT", int(conv_id), pieces[amount-1].current_type, ua.VariantType.UInt16)
                self.warehouses[0].remove_piece(pieces[amount-1])
                self.conveyors[conv_id].add_piece(pieces[amount-1])
                #self.opcua.set_value("T_TYPE", 2*conv_id+machine_id, time_in_tool, ua.VariantType.UInt16)
                amount -= 1

                time.sleep(1)
                self.opcua.set_value("AT_WOUT", int(conv_id), 0, ua.VariantType.UInt16)
                print(f"    - Piece {pieces[amount-1]} removed from warehouse 1.")
                print(f"    + Piece {pieces[amount-1]} added to conveyor {conv_id}.")

            machine_id += 1
            if machine_id == 2:
                machine_id = 0
                if conv_id < 5:
                    conv_id += 1
                else: 
                    conv_id = 0


    # --------------------
    def extract_from_W2(self, deliver:bool, amount:int, order_id:int):
        # Get pieces to deliver
        piecesToDeliver = []
        for piece in self.warehouses[1].pieces:
            if piece.order_id == order_id:
                piecesToDeliver.append(piece)

        offset = 7 if deliver else 6
        while amount != 0:
            time.sleep(1)
            self.opcua.set_value("AT_WOUT", int(offset), piecesToDeliver[amount-1].current_type, ua.VariantType.UInt16)
            self.warehouses[1].remove_piece(piecesToDeliver[amount-1])
            amount -= 1
            time.sleep(1)
            self.opcua.set_value("AT_WOUT", int(offset), 0, ua.VariantType.UInt16)

            if deliver:
                offset = offset + 1 if offset < 10 else 7     # cycles through each AT_WOUT

        time.sleep(5) # Wait for all the pieces to leave W2
    

    # --------------------
    def check_tool_change(self, tool_in_need:str, conv_id:int, machine_id:int):
        """
        Checks if the tool is the right one.
        """
        current_tool = self.conveyors[conv_id].machines[machine_id].current_tool
        if tool_in_need != current_tool:
            print("Rotating...")
            # Get direction
            rotate_direction, opcua_position = self.get_direction(current_tool, tool_in_need, conv_id, machine_id)
            
            # Change on MES
            self.conveyors[conv_id].machines[machine_id].rotate_tool(rotate_direction, tool_in_need)

            # Change on OPC UA
            # tool_t specifies the tool needed
            self.opcua.set_value("TOOL_T", 2*conv_id+machine_id, opcua_position, ua.VariantType.UInt16)

    
    # --------------------
    def get_direction(self, current_tool: str, tool_in_need: str, conv_id:int, machine_id: int) -> tuple[int, int]:
        """
        Determine the direction for tool change based on current tool and desired tool.
        Returns a tuple: (direction for rotate_tool, direction for OPC UA).
        - rotate_tool: 0 (left), 1 (right)
        - OPC UA: -1 (leftmost tool), 0 (middle tool), 1 (rightmost tool)
        """
        
        machine_tools = self.conveyors[conv_id].machines[machine_id]
    
        current_idx = machine_tools.index(current_tool)
        desired_idx = machine_tools.index(tool_in_need)
        
        rotate_direction = 1 if desired_idx > current_idx else 0  # 1 (right), 0 (left)
        
        opcua_position = -1 if desired_idx == 0 else (1 if desired_idx == 2 else 0) # -1 (leftmost), 0 (middle), 1 (rightmost)
        
        return (rotate_direction, opcua_position)


    # --------------------
    # Coisas a mudar: a lógica do método schedule_transformation, considera que após uma transformação,
    # a peça retorna para o W1 sem passar pelo W2, assim há-que mudar a lógica de forma a que as etapas sejam sequenciais.
    # Para além disso, entamos a incrementar o offset de CIN_WOUT sem motivo. Apenas faz com que 
    # estejamos a puxar peças para células diferentes

    #Lógica do MES:
    #
    # 1. Gera peças do tipo P1/P2 correspondente à quantidade total do pedido
    # 2. Verifica qual a sequência de máquinas/ferramentas que precisa para fazer uma peça final a partir de uma peça P1/P2
    # 3. Encaminha para a célula que tiver essas máquinas/ferramentas
    # 4. Vai mantendo controlo do W1 e W2 a partir de vetores 
    # 5. Verifica se as peças que estão em W2 são as finais:
    #    - Se sim, então espera pela hora marcada para entrega
    #    - Se não, retorna as peças ao W1 para continuarem a ser processadas
    #
    # Os vetores que representam o conteúdo de W1 e W2 são na realidade matrizes:
    #       |    Coluna 1    |   Coluna 2    |   Coluna 3    |
    #       |    Order ID    |   Current P   |    Final P    | 
    def schedule_transformation(self, order: dict) -> None:
        """Define e executa a sequência de transformações."""
        sequences = {
            5: [("T1", 20), ("T2", 20), ("T3", 45)],    # If we want to produce P5 we shall go through these steps
            6: [("T5", 30)],
            7: [("T6", 30)],
            9: [("T2", 20)],
        }
        final_type = order["type"]
        qty = order["quantity"]

        # Generate the necessary P1/P2 pieces to produce the final one
        count = 0
        P1 = 1
        P2 = 2
        print("Preparing base pieces...")
        for i in range(qty):
            self.opcua.set_value("CIN_WOUT", count, P1, ua.VariantType.UInt16) # UInt16 is a Word
            time.sleep(1) # delay for 1s
            self.opcua.set_value("CIN_WOUT", count, 0, ua.VariantType.UInt16)
            # Add one P1/P2 to the W1 array
            count = count + 1 if count < 3 else 0     # cycles through each CIN_WOUT


        # Confirms if it's possible to produce the final piece
        if final_type not in sequences:
            print(f"🛑 Final piece {final_type} not supported.")
            return

        sequence = sequences[final_type]

        # DEBUG
        #print("Sequence:", sequence)

        for idx, (tool, seconds) in enumerate(sequence):
            print(f"⏱  Passo {idx+1}/{len(sequence)} → {tool} ({seconds}s)")

            # Escreve parâmetros para o PLC
            self.opcua.set_value("CIN_WOUT", idx, final_type)      # peça de entrada
            self.opcua.set_value("T_TYPE", idx, seconds)          # tempo de proc.

            # Troca de ferramenta (exemplo)
            need_tool_change = idx != 0

            # DEBUG
            #print("need_tool_change:", need_tool_change)
            #print("idx:", idx)

            self.opcua.set_value(array_name="MORE_CHANGES_IN", index=idx, value=need_tool_change, var_type=ua.VariantType.Boolean)
            if need_tool_change:
                self.opcua.set_value("ROTATE_PLUS", idx, 1, ua.VariantType.Boolean)

            # Aguarda (simulação do tempo de máquina)
            time.sleep(seconds)

            # Marca saída
            self.opcua.set_value("AT_WOUT", idx, qty)

        print("✅ Pedido finalizado:", order)

    # --------------------
    # utilitário simples
    @staticmethod
    def is_tool_change_required(step_index: int) -> bool:
        return step_index != 0