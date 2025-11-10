from typing import Protocol, Dict

class PluginBase(Protocol):
    nome: str

    def conectar(self) -> None:
        ...

    def tocar(self) -> None:
        ...

    def ejetar(self) -> None:
        ...


class Vitrola:
    """Microkernel: gerencia e coordena plugins de reprodução."""
    def __init__(self):
        self._plugins: Dict[str, PluginBase] = {}
        self._ativo: PluginBase | None = None

    def registrar_plugin(self, plugin: PluginBase):
        print(f"[Vitrola] Registrando módulo: {plugin.nome}")
        self._plugins[plugin.nome] = plugin

    def listar_modulos(self):
        print(" Módulos disponíveis:", list(self._plugins.keys()))

    def conectar_modulo(self, nome: str):
        plugin = self._plugins.get(nome)
        if plugin:
            self._ativo = plugin
            plugin.conectar()
        else:
            print(f"[Vitrola] Módulo '{nome}' não encontrado.")

    def tocar(self):
        if not self._ativo:
            print("[Vitrola] Nenhum módulo conectado!")
            return
        self._ativo.tocar()

    def ejetar(self):
        if not self._ativo:
            print("[Vitrola] Nenhum módulo ativo para ejetar.")
            return
        self._ativo.ejetar()
        self._ativo = None
