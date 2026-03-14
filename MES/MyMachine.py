class Machine:
    """
    Class that defines a machine attributes.
    """

    def __init__(self, name:str, tools:list[str]):
        self.name:str = name
        self.tools:list[str] = tools
        self.current_tool:str = tools[0]

    def rotate_tool(self, direction:bool, desired_tool:str):
        """
        Rotates to a specific tool.

        Direction -> Positive=True; Negative=False
        """
        stop = False
        while not stop:
            # Rotates machine in a given direction
            if direction:
                self.current_tool = self.tools[self.tools.index(self.current_tool) + 1]
            else:
                self.current_tool = self.tools[self.tools.index(self.current_tool) - 1]

            # Checks if the new tool is the desired tool
            if self.current_tool == desired_tool:
                stop == True

        