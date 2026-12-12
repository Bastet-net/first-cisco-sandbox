from device import device
from netmiko import ConnectHandler

with ConnectHandler(**device) as net_connect:
    output=net_connect.send_command("show running-config")
    print(output)
    hostname=net_connect.find_prompt()

except Exception as error:
    print(f"Connection failed to {device}:{error}")