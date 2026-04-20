import serial.tools.list_ports
import time

def find_esp32() -> str:
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if "CP2102" in port.description or "CH340" in port.description:
            return port.device
    return None

def waiting_to_connect():
    print("Device no detected...")
    for count in range(3, 0, -1):
        print(f"Reconnection in {count}")
        time.sleep(1)

def auto_connection():
    try:
        esp_port = find_esp32()
        if esp_port: print(f"Starting the connection with: {esp_port}")
        else: raise Exception

    except:
        waiting_to_connect()

def main():
    while True:
        try:
            esp_port = find_esp32()
            if esp_port: 
                print(f"Starting the connection with: {esp_port}")
                break
            else: raise Exception

        except:
            waiting_to_connect()

def test():
    print("TEST AREA: ")
    waiting_to_connect()

main()
# test()
