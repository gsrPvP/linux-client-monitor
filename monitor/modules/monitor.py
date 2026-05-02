import psutil
from modules.base import BaseModule

class Monitor(BaseModule):
    name = "monitor"
    def run(self):
        return {
            "cpu": psutil.cpu_percent() ,
            "ram": psutil.virtual_memory().percent,
        }