from kernel import PluginBase

class CD:
    nome = "CD"

    def conectar(self):
        print("[CD] Inserido no compartimento. Lendo faixas...")

    def tocar(self):
        print("[CD] Reproduzindo áudio digital cristalino")

    def ejetar(self):
        print("[CD] Ejetando o CD...")

def get_plugin() -> PluginBase:
    return CD()
