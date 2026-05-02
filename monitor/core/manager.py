from time import sleep
import importlib
from core.config import load_config
from utils.logger import logger


class ModuleManager:
    def __init__(self,enabled_modules):
        self.modules = []

        for mod_name in enabled_modules:
            logger.info(f"buscando module: {mod_name}")
            try:
                module_path = f"modules.{mod_name}"
                module = importlib.import_module(module_path)

                class_name = mod_name.capitalize()
                mod_class = getattr(module,class_name)
                self.modules.append(mod_class())
                logger.info(f"Módulo carregado: {mod_name}")
            except Exception as e:
                logger.exception(f"Erro ao carregar módulo {mod_name}")
    def run_all(self):
        data = {}

        for module in self.modules:
            try:
                data[module.name] = module.run()
            except Exception as e:
                logger.exception(f"Erro no módulo {module.name}: {e}")

        return data
    

if __name__ == "__main__":
    config = load_config("config.json")
    print(config)
    manager = ModuleManager(config["enabled_modules"])
    while(True):
        manager.run_all()
        sleep(1)
        