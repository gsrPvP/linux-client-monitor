import time
import socket
from core.config import load_config
from core.manager import ModuleManager
from core.sender import send_data

def get_hostname():
    return socket.gethostname()


def main():
    print("Iniciando")
    config = load_config()
    manager = ModuleManager(config["enabled_modules"])

    while True:
        payload = {
            "host": get_hostname(),
            "data": manager.run_all()
        }

        print(payload)

        send_data(config["server_url"],payload)

        time.sleep(config["interval"])

if __name__ == "__main__":
    main()