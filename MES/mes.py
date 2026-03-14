from opcua import Client, ua

# Conecta ao servidor OPC-UA do CoDeSys
# Pedro Lobão -> "opc.tcp://lobao:4840"
# Rui Martins -> "opc.tcp://LAPTOP-C1VAV7D5:4840"
client = Client("opc.tcp://172.21.224.1:4840")

try:
    print("Trying to connect to OPC UA Client...")
    client.connect()
    print("✅ Ligado ao servidor OPC UA do CoDeSys")

    # Acede ao NodeId da variável AT_WOUT[0]
    node = client.get_node("ns=4;s=|var|CODESYS Control Win V3 x64.Application.GVL_ARRAYS.AT_WOUT[0]")

    # Ler o valor atual
    valor_atual = node.get_value()
    print(f"📥 Valor atual de AT_WOUT[0]: {valor_atual}")

    # Altera o valor (exemplo: inverter 0/1)
    novo_valor = 0 if valor_atual == 1 else 1
    node.set_value(ua.Variant(novo_valor, ua.VariantType.UInt16))
    print(f"✍️ Valor alterado para: {novo_valor}")

finally:
    client.disconnect()
    print("🔌 Desligado do servidor OPC UA")
