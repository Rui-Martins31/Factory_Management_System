class Piece:
    """
    Creates an object of type Piece
    """

    def __init__(self, order_id:int, current_type:int, final_type:int, path:list = []):
        self.order_id:int = order_id
        self.current_type:int = current_type
        self.final_type:int = final_type
        self.path:list = path

    def update(self, new_type:int):
        """Updates current type"""
        self.current_type = new_type
        self.path.pop(0)