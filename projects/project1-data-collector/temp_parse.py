# 模拟：解析一个 Modbus 温度数据帧
data_hex = "01 03 02 01 2A"  # 假设这是从设备读到的温度数据
data_bytes = bytes.fromhex(data_hex.replace(" ", ""))

# 解析：假设第3-4字节是温度值（大端）
temperature_raw = int.from_bytes(data_bytes[2:4], byteorder='big')
temperature = temperature_raw / 10.0  # 假设除以10才是实际温度

print(f"解析到的温度: {temperature} ℃")