from datetime import date

from clases.cliente import Cliente
from clases.vehiculo import Vehiculo


class Reserva(Cliente, Vehiculo):
    """Clase que representa una reserva, heredando datos de Cliente y Vehiculo."""

    def __init__(
        self,
        idReserva: int,
        fechaSolicitud: date,
        fechaVencimiento: date,
        montoAbono: float,
        estado: str,
        codigoReserva: str,
        medioContacto: str,
        observaciones: str,
        requiereFinanciamiento: bool,
        prioridad: int,
        # Datos heredados de Cliente
        idCliente: int,
        nombre: str,
        rut: str,
        telefono: str,
        correo: str,
        direccion: str,
        fechaRegistro: date,
        presupuesto: float,
        tipoCliente: str,
        activo: bool,
        # Datos heredados de Vehiculo
        idVehiculo: int,
        marca: str,
        modelo: str,
        anio: int,
        precio: float,
        color: str,
        kilometraje: float,
        patente: str,
        estadoVehiculo: bool,
        cantidadRuedas: int,
    ):
        # Inicialización explícita de ambas superclases (Herencia Múltiple)
        Cliente.__init__(
            self,
            idCliente,
            nombre,
            rut,
            telefono,
            correo,
            direccion,
            fechaRegistro,
            presupuesto,
            tipoCliente,
            activo,
        )
        Vehiculo.__init__(
            self,
            idVehiculo,
            marca,
            modelo,
            anio,
            precio,
            color,
            kilometraje,
            patente,
            estadoVehiculo,
            cantidadRuedas,
        )

        # Atributos propios privados (-)
        self.__idReserva: int = idReserva
        self.__fechaSolicitud: date = fechaSolicitud
        self.__fechaVencimiento: date = fechaVencimiento
        self.__montoAbono: float = montoAbono
        self.__estado: str = estado
        self.__codigoReserva: str = codigoReserva
        self.__medioContacto: str = medioContacto
        self.__observaciones: str = observaciones
        self.__requiereFinanciamiento: bool = requiereFinanciamiento
        # Atributo protegido (~)
        self._prioridad: int = prioridad

    def verificarVigencia(self) -> bool:
        """Verifica si la reserva sigue vigente según la fecha actual."""
        return date.today() <= self.__fechaVencimiento

    def confirmar(self) -> None:
        """Cambia el estado de la reserva a confirmada."""
        self.__estado = "Confirmada"

    def cancelar(self, motivo: str) -> None:
        """Cancela la reserva y registra el motivo en observaciones."""
        self.__estado = "Cancelada"
        self.__observaciones = f"Cancelada: {motivo}"

    def mostrarDetalle(self) -> str:
        """Retorna el detalle principal de la reserva usando atributos heredados."""
        return (
            f"Reserva #{self.__idReserva} ({self.__codigoReserva}) | "
            f"Cliente: {self.nombre} | Vehículo: {self.obtenerDescripcion()} | "
            f"Estado: {self.__estado} | Abono: ${self.__montoAbono:,.0f}"
        )
