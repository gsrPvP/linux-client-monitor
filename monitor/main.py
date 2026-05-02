import time
import socket
import random

from core.config import load_config
from core.manager import ModuleManager
from core.sender import send_data

def main():
    config = load_config("config.json")

    interval = random.randrange(5,7)
    server_url = config.get("server_url")

    manager = ModuleManager(config["enabled_modules"])

    print("Agent iniciado...")
    print("Host:", socket.gethostname())

    while True:
        try:
            payload = {
                "host": socket.gethostname(),
                "timestamp": time.time(),
                "data": manager.run_all(),
            }
            print(payload)
            send_data(server_url,payload=payload)
        except Exception as e:
            print("Erro no loop principal:", e)

        time.sleep(interval)
        interval = random.randrange(10,15)


if __name__ == "__main__":
    main()