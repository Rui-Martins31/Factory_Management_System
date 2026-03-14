from opcua import Client, ua


class OPCUAConnector:
    """Thin wrapper that caches Node objects and provides get / set helpers."""

    def __init__(self, server_url: str):
        self.server_url = server_url
        self.client = Client(server_url)
        self.nodes: dict[str, list] = {}

    # ------------------------------------------------
    # Connection & node initialisation
    # ------------------------------------------------
    def connect(self) -> None:
        self.client.connect()
        print("Conecting to OPC‑UA:", self.server_url)

        # Cache OPC‑UA nodes (adjust array length if needed)
        gvl = "CODESYS Control Win V3 x64.Application.GVL_ARRAYS"
        self.nodes["AT_WOUT"] = [
            self.client.get_node(f"ns=4;s=|var|{gvl}.AT_WOUT[{i}]") for i in range(11)
        ]
        self.nodes["CIN_WOUT"] = [
            self.client.get_node(f"ns=4;s=|var|{gvl}.CIN_WOUT[{i}]") for i in range(4)
        ]
        self.nodes["MORE_CHANGES_IN"] = [
            self.client.get_node(f"ns=4;s=|var|{gvl}.MORE_CHANGES_IN[{i}]") for i in range(12)
        ]
        self.nodes["ROTATE_PLUS"] = [
            self.client.get_node(f"ns=4;s=|var|{gvl}.ROTATE_PLUS[{i}]") for i in range(12)
        ]
        self.nodes["TOOL_T"] = [
            self.client.get_node(f"ns=4;s=|var|{gvl}.TOOL_T[{i}]") for i in range(12)
        ]
        self.nodes["T_TYPE"] = [
            self.client.get_node(f"ns=4;s=|var|{gvl}.T_TYPE[{i}]") for i in range(12)
        ]
        self.nodes["MACHINE_IS_WORKING"] = [
            self.client.get_node(f"ns=4;s=|var|{gvl}.MACHINE_IS_WORKING_BOT[{i}]") for i in range(12)
        ]

    def disconnect(self) -> None:
        self.client.disconnect()
        print("Disconnecting from OPC‑UA Server")

    # ------------------------------------------------
    # Convenience wrappers
    # ------------------------------------------------
    def set_value(
        self,
        array_name: str,
        index: int,
        value,
        var_type: ua.VariantType = ua.VariantType.UInt16,
    ) -> None:
        try:
            self.nodes[array_name][index].set_value(ua.Variant(value, var_type))
            print(f"Writing to  {array_name}[{index}] ← {value}")
        except Exception as exc:  # noqa: BLE001
            print(f"ERROR WHILE WRITING {array_name}[{index}]: {exc}")

    def get_value(self, array_name: str, index: int):
        try:
            val = self.nodes[array_name][index].get_value()
            print(f"Reading from {array_name}[{index}] = {val}")
            return val
        except Exception as exc:  # noqa: BLE001
            print(f"ERROR WHILE READING {array_name}[{index}]: {exc}")
            return None