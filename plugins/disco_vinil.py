from kernel import PluginBase

class DiscoVinil:
    nome = "Disco de Vinil"

    def conectar(self):
        print("[Vinil] Colocado no prato. Preparando agulha...")

    def tocar(self):
        print("[Vinil] Tocando música com chiado nostálgico...")

    def ejetar(self):
        print("[Vinil] Removido cuidadosamente do prato.")

def get_plugin() -> PluginBase:
    return DiscoVinil()
