from MyPiece import Piece

class Warehouse:
    """
    Each warehouse should have an ID and a list of all the pieces in the warehouse.

    Each entry of this list should have this structure:
        pieces = [orderID, currentType, finalType, path]
    """

    def __init__(self, id:int):
        self.id:int = id
        self.pieces:list[Piece] = []

    def remove_piece(self, piece:Piece):
        """Removes a piece from the warehouse"""
        #orderID:int = piece.order_id
        #currentType:int = piece.current_type
        #finalType:int = piece.final_type
        #path:list = piece.path

        #piece:list = [orderID, currentType, finalType, path]
        self.pieces.remove(piece)

    def add_piece(self, piece:Piece):#orderID:int, currentType:int, finalType:int, path:list):
        """Adds a piece to the warehouse"""
        #orderID:int = piece.order_id
        #currentType:int = piece.current_type
        #finalType:int = piece.final_type
        #path:list = piece.path

        #piece:list = [orderID, currentType, finalType, path]
        self.pieces.append(piece)