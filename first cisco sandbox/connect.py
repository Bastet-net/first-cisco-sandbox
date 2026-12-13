from device import device
from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException,
    NetmikoAuthenticationException,
)

#try:
 #   with ConnectHandler(**device) as net_connect:
  #      output = net_connect.send_command("show running-config")
  #         print(output)
  #      hostname = net_connect.find_prompt()
#except (NetmikoTimeoutException, NetmikoAuthenticationException) as error:
#    print(f"Connection failed to {device['host']}:{error}")
#except Exception as error:
#    print(f"Unexpected error:{error}")

try:
    print("Connecting to device...", flush=True)
    with ConnectHandler(**device, conn_timeout=10, auth_timeout=10) as net_connect:
#        output = net_connect.send_command("show running-config")
#        print(output)
#        hostname = net_connect.find_prompt()
        output=net_connect.send_command("show ip interface brief")

except (NetmikoTimeoutException, NetmikoAuthenticationException) as error:
    print(f"Connection failed to {device['host']}:{error}")
except Exception as error:
    print(f"Unexpected error:{error}")