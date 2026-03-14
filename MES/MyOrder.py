import heapq

class Order:
    """Structure of each order:
        {
            "name": <string>,
            "NIF": <number>,
            "OrderID": <number>,
            "orders": [<order>, <order>, ...],
        }

        <order> -> {"type": <number>, "quantity": <number>, "DDate": <number>, "Penalty": <number>}

        name – Name identifying the client
        NIF – Name client’s Fiscal Identification Number
        OrderID – order number (number given by the client)
        type – work-piece type being ordered
        quantity – quantity being ordered
        DDate – Delivery Date (integer)
        Penalty – penalty (value in €) incurred for each day of delay in delivering the order"""
    
    def __init__(self, order: dict):
        self.client_name:str = order["name"]
        self.client_nif:int = order["NIF"]
        self.order_id:int = order["OrderID"]
        self.order_orders = order["orders"]

    #--------------------------------------------
    # Graph
    #--------------------------------------------
    
    def most_efficient_path(self, order: dict):
        """
        Computes the most efficient transformation path to order['type']
        starting from P1 and from P2, and returns the best one.
        Returns: (best_path, best_cost)
          best_path = [ (src, dst, tool, time), … ]
          best_cost = total_time
        """
        final_piece = order["type"]

        # SEQUENCES -> (start piece, end piece, tool, seconds)
        SEQUENCES = [
            [1,  3,  "T1", 20],
            [3,  4,  "T2", 20],
            [4,  5,  "T3", 45],
            [4,  9,  "T2", 20],
            [5,  7,  "T6", 30],
            [5,  8,  "T4", 45],
            [8,  6,  "T5", 30],
            [2,  9,  "T6", 15],
            [9, 10,  "T5", 20],
            [9, 11,  "T1", 30],
        ]
        adj: dict[int, list[tuple[int,str,int]]] = {}   # Adjacency list
        for src, dst, tool, t in SEQUENCES:
            adj.setdefault(src, []).append((dst, tool, t))

        # Dijkstra algorithm
        def dijkstra(start: int):
            # heap entries: (cost_so_far, node, path_so_far)
            heap: list[tuple[int,int,list]] = [(0, start, [])]
            seen: dict[int,int] = {}
            while heap:
                cost, node, path = heapq.heappop(heap)
                if node == final_piece:
                    return path, cost
                if node in seen and seen[node] <= cost:
                    continue
                seen[node] = cost

                for (nbr, tool, wt) in adj.get(node, []):
                    new_cost = cost + wt
                    new_path = path + [(node, nbr, tool, wt)]
                    heapq.heappush(heap, (new_cost, nbr, new_path))

            # unreachable
            return [], float("inf")

        # Run for both starting pieces
        path1, cost1 = dijkstra(1)  # Starting from piece 1
        path2, cost2 = dijkstra(2)  # Starting from piece 2

        if cost1 <= cost2:
            return path1, cost1
        else:
            return path2, cost2


                        

        
