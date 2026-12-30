from clases.vehiculo import Vehiculo


class Moto(Vehiculo):
    """Clase hija que representa una motocicleta, hereda de Vehiculo."""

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
        tipoMoto: str,
        cilindradaMotor: float,
        tipoRefrigeracion: str,
        cantidadCilindros: int,
        tipoFreno: str,
        capacidadEstanque: float,
        alturaAsiento: float,
        pesoKg: float,
        tipoArranque: str,
        tieneABS: bool,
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
        self.__tipoMoto: str = tipoMoto
        self.__cilindradaMotor: float = cilindradaMotor
        self.__tipoRefrigeracion: str = tipoRefrigeracion
        self.__cantidadCilindros: int = cantidadCilindros
        self.__tipoFreno: str = tipoFreno
        self.__capacidadEstanque: float = capacidadEstanque
        self.__alturaAsiento: float = alturaAsiento
        self.__pesoKg: float = pesoKg
        self.__tipoArranque: str = tipoArranque
        self.__tieneABS: bool = tieneABS

    def calcularAutonomia(self) -> float:
        """Calcula y retorna la autonomía estimada en kilómetros según el estanque."""
        rendimiento_estimado = 25.0  # km/L referencial
        return self.__capacidadEstanque * rendimiento_estimado

    def activarPataSoporte(self) -> None:
        """Despliega la pata de apoyo lateral de la motocicleta."""
        print(f"Pata de soporte activada en la moto {self.obtenerDescripcion()}.")

    def mostrarCaracteristicas(self) -> None:
        """Muestra por consola las especificaciones técnicas de la motocicleta."""
        abs_texto = "Sí" if self.__tieneABS else "No"
        print(
            f"Moto: {self.obtenerDescripcion()} | Tipo: {self.__tipoMoto} | "
            f"Cilindrada: {self.__cilindradaMotor} cc | ABS: {abs_texto}"
        )
