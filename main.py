import os
import importlib.util
from kernel import Vitrola, PluginBase

def carregar_modulos(vitrola: Vitrola, pasta: str):
    """Carrega dinamicamente os módulos (plugins) disponíveis."""
    for arquivo in os.listdir(pasta):
        if arquivo.endswith(".py"):
            caminho = os.path.join(pasta, arquivo)
            nome_modulo = f"plugins.{arquivo[:-3]}"
            spec = importlib.util.spec_from_file_location(nome_modulo, caminho)
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            if hasattr(modulo, "get_plugin"):
                plugin = modulo.get_plugin()
                vitrola.registrar_plugin(plugin)

def main():
    vitrola = Vitrola()
    carregar_modulos(vitrola, "plugins")

    vitrola.listar_modulos()
    print()

    vitrola.conectar_modulo("Disco de Vinil")
    vitrola.tocar()
    vitrola.ejetar()

    print()
    vitrola.conectar_modulo("Bluetooth")
    vitrola.tocar()
    vitrola.ejetar()

if __name__ == "__main__":
    main()
