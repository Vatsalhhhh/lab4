import yaml
import logging
from jinja2 import Environment, FileSystemLoader
from netmiko import Netmiko

# Logging setup (REQUIRED for marks)
logging.basicConfig(
    filename="netmiko_lab.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Load YAML
data = yaml.load(open("lab_topology.yml"), Loader=yaml.SafeLoader)

# Jinja2 setup
env = Environment(loader=FileSystemLoader("."), trim_blocks=True)
template = env.get_template("lab_template.j2")

# Loop through devices
for device in data["devices"]:

    try:
        # assign loopback dynamically (simple rule)
        loop_ip = device["host"].split(".")[-1]
        loopback_ip = f"150.1.1.{loop_ip}"

        config = template.render(device={
            "name": device["name"],
            "loopback_ip": loopback_ip
        })

        net_connect = Netmiko(
            host=device["host"],
            username=device["username"],
            password=device["password"],
            port=device["port"],
            device_type=device["type"]
        )

        print(f"Connected to {device['name']}")

        output = net_connect.send_config_set(config.split("\n"))

        print(f"Configured {device['name']}")

        logging.info(f"Success on {device['name']}")

        net_connect.disconnect()

    except Exception as e:
        logging.error(f"Failed on {device['name']} : {e}")
        print(f"Error on {device['name']}")
