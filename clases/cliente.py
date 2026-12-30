class Cliente:
    """Clase que representa a un cliente de la automotora."""

    def __init__(self, idCliente: int, nombre: str, rut: str, telefono: str,
                 correo: str, direccion: str, fechaRegistro: str,
                 presupuesto: float, tipoCliente: str, activo: bool):
        # Atributos privados (-)
        self.__idCliente: int = idCliente
        self.__nombre: str = nombre
        self.__rut: str = rut
        # Atributos públicos (+)
        self.telefono: str = telefono
        self.correo: str = correo
        self.fechaRegistro: str = fechaRegistro
        self.presupuesto: float = presupuesto
        self.tipoCliente: str = tipoCliente
        self.activo: bool = activo
        # Atributo protegido (#)
        self._direccion: str = direccion
        # Relaciones: 0..* Reserva y 0..* Venta
        self.reservas: list = []
        self.ventas: list = []

    def actualizarDatos(self) -> bool:
        """Actualiza y valida la información de contacto del cliente."""
        print(f"Datos actualizados para el cliente {self.__nombre}.")
        return True

    def consultarAutos(self) -> list:
        """Retorna una lista con los vehículos disponibles consultados por el cliente."""
        return []

    def solicitarCompra(self) -> bool:
        """Inicia una solicitud de compra si el cliente se encuentra activo."""
        return self.activo
