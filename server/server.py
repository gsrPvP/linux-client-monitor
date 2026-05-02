from flask import Flask, request, jsonify , render_template
import datetime
import os, json
import re
from werkzeug.middleware.proxy_fix import ProxyFix


app = Flask(__name__)

app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_prefix=1)


# armazenamento simples
hosts_data = {}
error_registry = {}

## carrega os hosts que ja se conectaram ao server
if os.path.exists("hosts"):
    for file in os.listdir("hosts"):
        if file.endswith(".json"):
            with open(f"hosts/{file}") as f:
                data = json.load(f)
                host = data.get("host")
                if host:
                    hosts_data[host] = data

if os.path.exists("logs"):
    for file in os.listdir("logs"):
        if file.endswith(".json"):
            host_name = file.replace(".json", "")
            with open(f"logs/{file}") as f:
                try:
                    error_registry[host_name] = json.load(f)
                except:
                    error_registry[host_name] = {}

def classify_log(log):
    log = log.lower()

    if "fail" in log or "error" in log:
        return "critical"
    elif "warn" in log:
        return "warning"
    else:
        return "info"


def normalize_log(log):
    log = re.sub(r'^\w+\s+\d+\s+\d+:\d+:\d+\s+', '', log)

    parts = log.split(" ", 1)
    if len(parts) > 1:
        log = parts[1]

    return log.strip()


## SERVER PART        

@app.route("/data", methods=["POST"], strict_slashes=False)
def receive():
    data = request.json
    host = data.get("host")

    hosts_data[host] = data

    os.makedirs("hosts", exist_ok=True)
    with open(f"hosts/{host}.json", "w") as f:
        json.dump(data, f)

    logsys = data.get("data", {}).get("logsys",{})
    host_errors = error_registry.setdefault(host, {})
    logfile = (f"logs/{host}.log")
    if logsys.get("errors_found"):
        for log in logsys.get("logs", []):
            normalized = normalize_log(log)
            level = classify_log(normalized)
            
            if normalized not in host_errors:
                host_errors[normalized]={
                    "count":1,
                    "level": level,
                    "last_seen": str(datetime.datetime.now())
                }
            else:
                host_errors[normalized]["count"] +=1
                host_errors[normalized]["last_seen"] = str(datetime.datetime.now())
            
    with open(f"logs/{host}.json", "w") as f:
        json.dump(host_errors,f,indent=2)

    return {"status": "ok"}

@app.route("/hosts", methods=["GET"],strict_slashes=False)
def get_hosts():
    response = {}

    for host,data in hosts_data.items():
        errors = error_registry.get(host,{})

        critical_count = sum(
            e["count"] for e in errors.values() if e["level"] == "critical"
        )
        response[host] = {
            "data": data.get("data", {}),
            "timestamp": data.get("timestamp"),
            "critical_errors": critical_count,
            "total_errors": sum(e["count"] for e in errors.values())
        }
    return jsonify(response)

@app.route("/logs/<host>")
def get_logs(host):
    try:
        with open(f"logs/{host}.json") as f:
            return f.read()
    except:
        return "{}"

@app.route("/clear_logs/<host>", methods=["POST"], strict_slashes=False)
def clear_logs(host):
    # 1. Limpa o registro em memória
    if host in error_registry:
        error_registry[host] = {}
    
    # 2. Sobrescreve o arquivo JSON com um conteúdo vazio
    try:
        os.makedirs("logs", exist_ok=True)
        with open(f"logs/{host}.json", "w") as f:
            json.dump({}, f)
        return jsonify({"status": "success", "message": f"Logs de {host} limpos."})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/")
def index():
    return render_template("index.html")
    

app.run(host="127.0.0.1", port=8000)
