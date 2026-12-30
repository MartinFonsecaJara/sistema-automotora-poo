class Vehiculo:
    """Clase base que representa un vehículo en el sistema."""

    def __init__(
        self,
        idVehiculo: int,
        marca: str,
        modelo: str,
        anio: int,
        precio: float,
        color: str,
        kilometraje: float,
        patente: str,
        estado: bool,
        cantidadRuedas: int,
    ):
        # Atributos privados (-)
        self.idVehiculo: int = idVehiculo
        self.__marca: str = marca
        self.__modelo: str = modelo
        self.__anio: int = anio
        self.__precio: float = precio
        self.__color: str = color
        self.__kilometraje: float = kilometraje
        self.__patente: str = patente
        self.__estado: bool = estado
        # Atributo protegido (#)
        self._cantidadRuedas: int = cantidadRuedas

    def acelerar(self) -> None:
        """Simula la acción de acelerar el vehículo."""
        print(f"El vehículo {self.__marca} {self.__modelo} está acelerando.")

    def frenar(self) -> None:
        """Simula la acción de frenar el vehículo."""
        print(f"El vehículo {self.__marca} {self.__modelo} está frenando.")

    def encender(self) -> bool:
        """Enciende el motor del vehículo y retorna True si tuvo éxito."""
        print(f"Encendiendo {self.__marca} {self.__modelo}...")
        return True

    def apagar(self) -> None:
        """Apaga el motor del vehículo."""
        print(f"Apagando {self.__marca} {self.__modelo}...")

    def cambiarEstado(self) -> None:
        """Alterna el estado de disponibilidad del vehículo."""
        self.__estado = not self.__estado

    def estaDisponible(self) -> bool:
        """Retorna True si el vehículo está disponible para venta o reserva."""
        return self.__estado

    def obtenerDescripcion(self) -> str:
        """Retorna marca y modelo del vehículo (auxiliar para clases hijas)."""
        return f"{self.__marca} {self.__modelo}"

    def obtenerPrecio(self) -> float:
        """Retorna el precio del vehículo."""
        return self.__precio
