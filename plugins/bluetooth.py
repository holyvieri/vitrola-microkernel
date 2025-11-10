from kernel import PluginBase

class Bluetooth:
    nome = "Bluetooth"

    def conectar(self):
        print("[Bluetooth] Conectando ao celular...")

    def tocar(self):
        print("[Bluetooth] Transmitindo música sem fio")

    def ejetar(self):
        print("[Bluetooth] Desconectando do dispositivo")

def get_plugin() -> PluginBase:
    return Bluetooth()
