from clases.vehiculo import Vehiculo


class Auto(Vehiculo):
    """Clase hija que representa un automóvil, hereda de Vehiculo."""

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
        cantidadPuertas: int,
        tipoCarroceria: str,
        transmision: str,
        cilindrada: float,
        capacidadMaletero: float,
        numeroAirbags: int,
        traccion: str,
        consumoCiudad: float,
        consumoCarretera: float,
        capacidadPasajeros: int,
    ):
        super().__init__(
            idVehiculo,
            marca,
            modelo,
            anio,
            precio,
            color,
            kilometraje,
            patente,
            estado,
            cantidadRuedas,
        )
        # Atributos privados (-)
        self.__cantidadPuertas: int = cantidadPuertas
        self.__tipoCarroceria: str = tipoCarroceria
        self.__transmision: str = transmision
        self.__cilindrada: float = cilindrada
        self.__capacidadMaletero: float = capacidadMaletero
        self.__numeroAirbags: int = numeroAirbags
        self.__traccion: str = traccion
        self.__consumoCiudad: float = consumoCiudad
        self.__consumoCarretera: float = consumoCarretera
        self.__capacidadPasajeros: int = capacidadPasajeros

    def abrirMaletero(self) -> None:
        """Abre el maletero del automóvil."""
        print(f"Abriendo maletero de capacidad {self.__capacidadMaletero} L.")

    def calcularConsumoPromedio(self) -> float:
        """Calcula y retorna el consumo promedio entre ciudad y carretera."""
        return (self.__consumoCiudad + self.__consumoCarretera) / 2

    def mostrarCaracteristicas(self) -> None:
        """Muestra por consola las especificaciones técnicas del auto."""
        print(
            f"Auto: {self.obtenerDescripcion()} | Carrocería: {self.__tipoCarroceria} | "
            f"Puertas: {self.__cantidadPuertas} | Transmisión: {self.__transmision} | "
            f"Pasajeros: {self.__capacidadPasajeros}"
        )
