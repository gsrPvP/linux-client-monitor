import requests
from utils.logger import logger
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def send_data(url,payload):
    try:
        r =  requests.post(url, json=payload, timeout=5,verify=False)

        if r.status_code == 200:
            logger.info("Dados enviados com sucesso")
        else:
            logger.warning(f"Servidor respondeu: {r.status_code}")
    except Exception as e:
        logger.error(f"[ERRO ENVIO] {e}")
