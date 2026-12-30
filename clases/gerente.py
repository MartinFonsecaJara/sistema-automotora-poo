from datetime import date


class Gerente:
    """Clase que representa al gerente encargado de supervisar vendedores."""

    def __init__(
        self,
        idGerente: int,
        nombre: str,
        rut: str,
        correo: str,
        telefono: str,
        direccion: str,
        fechaIngreso: date,
        sueldo: float,
        nivelAcceso: str,
        estado: bool,
    ):
        # Atributos privados (-)
        self.__idGerente: int = idGerente
        self.__rut: str = rut
        self.__sueldo: float = sueldo
        # Atributos públicos (+)
        self.nombre: str = nombre
        self.correo: str = correo
        self.telefono: str = telefono
        self.fechaIngreso: date = fechaIngreso
        # Atributos protegidos (# y ~)
        self._direccion: str = direccion
        self._nivelAcceso: str = nivelAcceso
        self._estado: bool = estado
        # Relación: supervisa 0..* Vendedor
        self.vendedores_supervisados: list = []

    def crearVendedor(self, vendedor=None) -> bool:
        """Crea o incorpora un nuevo vendedor al equipo supervisado."""
        if vendedor is not None:
            self.vendedores_supervisados.append(vendedor)
        return True

    def asignarVendedor(self) -> bool:
        """Asigna un vendedor disponible para atender a un cliente."""
        return len(self.vendedores_supervisados) > 0

    def calcularNomina(self) -> float:
        """Calcula y retorna el monto total de nómina del gerente y su equipo."""
        return self.__sueldo
