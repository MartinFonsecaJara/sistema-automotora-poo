from clases.vehiculo import Vehiculo


class Distribuidor:
    """Clase que representa a un proveedor/distribuidor de vehículos."""

    def __init__(
        self,
        idDistribuidor: int,
        nombreEmpresa: str,
        rutEmpresa: str,
        contacto: str,
        telefono: str,
        correo: str,
        direccion: str,
        ciudad: str,
        plazoEntrega: int,
        activo: bool,
    ):
        # Atributos privados (-)
        self.__idDistribuidor: int = idDistribuidor
        self.__rutEmpresa: str = rutEmpresa
        # Atributos públicos (+)
        self.nombreEmpresa: str = nombreEmpresa
        self.contacto: str = contacto
        self.telefono: str = telefono
        self.correo: str = correo
        self.ciudad: str = ciudad
        self.activo: bool = activo
        # Atributo protegido (# y ~)
        self._direccion: str = direccion
        self.__plazoEntrega: int = plazoEntrega
        # Relación: suministra 0..* Vehiculo
        self.vehiculos_suministrados: list[Vehiculo] = []

    def registrarVehiculo(self, vehiculo: Vehiculo = None) -> bool:
        """Registra un nuevo vehículo suministrado por el distribuidor."""
        if vehiculo is not None:
            self.vehiculos_suministrados.append(vehiculo)
        return True

    def actualizarStock(self) -> int:
        """Retorna la cantidad total de vehículos suministrados en inventario."""
        return len(self.vehiculos_suministrados)

    def informarEntrega(self) -> bool:
        """Notifica que la entrega del pedido se realizó dentro del plazo."""
        print(
            f"Entrega informada por {self.nombreEmpresa} (Plazo: {self.__plazoEntrega} días)."
        )
        return True
