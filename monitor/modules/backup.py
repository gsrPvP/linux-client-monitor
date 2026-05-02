from modules.base import BaseModule
import os
import time

class Backup(BaseModule):
    name = "backup"
    
    def run(self):
        path = "/var/tmp/cloud-rsync.status"

        if not os.path.exists(path):
            return {"status": "unknown"}
        data = {}
        with open(path , "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                key,value = line.split("=",1)
                data[key] = value
                
        age = int(time.time()) - int(data.get("timestamp", 0))
        return {
            "status": data.get("status", "unknown"),
            "timestamp": int(data.get("timestamp", 0)),
            "age": age
        }

        
