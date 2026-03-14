from MyMachine import Machine
from MyPiece import Piece

class Conveyor:
    """
    Each conveyor should have an ID, a list of the machines and a list of pieces currently on the conveyor.
    Each entry of this list should have this structure:
        pieces = [{ "orderID": <number>,
                    "currentType": <number>, 
                    "finalType": <number>,
                    "path": <list[dict]>
                    }]
    """

    def __init__(self, id:int, machine1:Machine, machine2:Machine):
        self.id:int = id
        self.machines:list = [machine1, machine2]
        self.pieces:list[Piece] = []

    def remove_piece(self, piece:Piece):
        """Removes a piece from the conveyor"""
        #orderID:int = piece.order_id
        #currentType:int = piece.current_type
        #finalType:int = piece.final_type
        #path:list = piece.path

        #piece:list = [orderID, currentType, finalType, path]
        self.pieces.remove(piece)

    def add_piece(self, piece:Piece):#orderID:int, currentType:int, finalType:int, path:list):
        """Adds a piece to the conveyor"""
        #orderID:int = piece.order_id
        #currentType:int = piece.current_type
        #finalType:int = piece.final_type
        #path:list = piece.path

        #piece:list = [orderID, currentType, finalType, path]
        self.pieces.append(piece)