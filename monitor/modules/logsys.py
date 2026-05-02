import subprocess
from datetime import datetime, timedelta
from modules.base import BaseModule

class Logsys(BaseModule):
    name = "logsys"

    def __init__(self):
        self.last_check = datetime.now() - timedelta(minutes=1)

    def run(self):
        try:
            since_time = self.last_check.strftime("%Y-%m-%d %H:%M:%S")

            result = subprocess.run(
                [
                "journalctl",
                "-p", "err",
                "--since", since_time,
                "--no-pager"
                ],
                capture_output=True,
                text=True
            )
            self.last_check = datetime.now()

            logs = result.stdout.strip()

            if logs and logs != "-- No entries --":
                return {
                    "errors_found": True,
                    "logs": logs.split("\n")[-5:]
                }

            return {
                "errors_found": False
            }

        except Exception as e:
            return {"error": str(e)}