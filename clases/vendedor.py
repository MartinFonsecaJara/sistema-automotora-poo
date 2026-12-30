class Vendedor:
    """Clase que representa a un vendedor de la automotora."""

    def __init__(self, idVendedor: int, nombre: str, rut: str, correo: str,
                 telefono: str, direccion: str, comision: float,
                 sueldoBase: float, disponible: bool):
        # Atributos privados (-)
        self.__idVendedor: int = idVendedor
        self.__rut: str = rut
        self.__comision: float = comision
        self.__sueldoBase: float = sueldoBase
        # Atributos públicos (+)
        self.nombre: str = nombre
        self.correo: str = correo
        self.telefono: str = telefono
        # Atributos protegidos (# y ~)
        self._direccion: str = direccion
        self._disponible: bool = disponible
        # Relaciones: atiende 1..* Cliente y registra 0..* Venta
        self.clientes_atendidos: list = []
        self.ventas: list = []

    def registrarVenta(self, venta) -> int:
        """Agrega una venta a la lista del vendedor y retorna el total registrado."""
        self.ventas.append(venta)
        return len(self.ventas)

    def consultarDisponibilidad(self, idVehiculo: int) -> bool:
        """Consulta y retorna si el vendedor/vehículo está disponible."""
        return self._disponible
