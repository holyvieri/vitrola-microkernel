from kernel import PluginBase

class PenDrive:
    nome = "PenDrive"

    def conectar(self):
        print("[PenDrive] Conectado via USB. Carregando MP3s...")

    def tocar(self):
        print("[PenDrive] Tocando playlist de músicas digitais")

    def ejetar(self):
        print("[PenDrive] Removido com segurança")

def get_plugin() -> PluginBase:
    return PenDrive()
