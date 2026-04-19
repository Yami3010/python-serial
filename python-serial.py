import serial.tools.list_ports

def find_esp32() -> str:
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if "CP2102" in port.description or "CH340" in port.description:
            return port.device
    return None

esp_port = find_esp32()
if esp_port:
    print(f"Found the esp32 on port: {esp_port}")
else:
    print("Port no found!")