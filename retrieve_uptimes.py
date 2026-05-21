from netmiko import ConnectHandler

# List of devices
devices = [
    {
        "device_type": "cisco_ios",
        "host": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    },
    {
        "device_type": "cisco_ios",
        "host": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "port": 22,
    }
]

# Connect to each device and display uptime
for device in devices:
    try:
        # Establish SSH connection
        net_connect = ConnectHandler(**device)

        # Run command
        output = net_connect.send_command("show version")

        # Disconnect session
        net_connect.disconnect()

        # Extract uptime information
        result = output.find("uptime is")

        if result != -1:
            begin = result
            end = output.find("\n", begin)

            uptime_info = output[begin:end]

            print(f"{device['host']} => {uptime_info}")
        else:
            print(f"{device['host']} => Uptime information not found")

    except Exception as e:
        print(f"Connection failed for {device['host']} : {e}")
