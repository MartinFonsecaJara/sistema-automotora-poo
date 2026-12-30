from datetime import date

from clases.cliente import Cliente
from clases.vehiculo import Vehiculo
from clases.vendedor import Vendedor


class Venta:
    """Clase que representa una transacción de venta de vehículo."""

    def __init__(
        self,
        idVenta: int,
        fechaVenta: date,
        precioVenta: float,
        descuento: float,
        metodoPago: str,
        estadoVenta: str,
        numeroCuotas: int,
        montoAbonado: float,
        saldoPendiente: float,
        observaciones: str,
        cliente: Cliente = None,
        vendedor: Vendedor = None,
        vehiculo: Vehiculo = None,
    ):
        # Atributos privados (-)
        self.__idVenta: int = idVenta
        self.__fechaVenta: date = fechaVenta
        self.__precioVenta: float = precioVenta
        self.__descuento: float = descuento
        self.__metodoPago: str = metodoPago
        self.__estadoVenta: str = estadoVenta
        self.__numeroCuotas: int = numeroCuotas
        self.__montoAbonado: float = montoAbonado
        self.__saldoPendiente: float = saldoPendiente
        self.__observaciones: str = observaciones
        # Relaciones: 1 Cliente, 1 Vendedor, 1 Vehiculo
        self.cliente: Cliente = cliente
        self.vendedor: Vendedor = vendedor
        self.vehiculo: Vehiculo = vehiculo

    def registrarVenta(self) -> None:
        """Registra la venta en el sistema y actualiza el estado del vehículo."""
        self.__estadoVenta = "Registrada"
        if self.vehiculo is not None and self.vehiculo.estaDisponible():
            self.vehiculo.cambiarEstado()

    def calcularTotal(self) -> float:
        """Calcula y retorna el valor total de la venta aplicando el descuento."""
        return self.__precioVenta - self.__descuento

    def aplicarDescuento(self) -> float:
        """Aplica el descuento al precio de venta y retorna el nuevo total."""
        total = self.calcularTotal()
        self.__saldoPendiente = total - self.__montoAbonado
        return total

    def calcularSaldo(self) -> float:
        """Calcula y retorna el saldo pendiente por pagar."""
        self.__saldoPendiente = self.calcularTotal() - self.__montoAbonado
        return self.__saldoPendiente

    def confirmarVenta(self) -> None:
        """Confirma definitivamente la operación de venta."""
        self.__estadoVenta = "Confirmada"

    def cancelarVenta(self) -> None:
        """Anula la venta y libera nuevamente el vehículo si corresponde."""
        self.__estadoVenta = "Cancelada"
        if self.vehiculo is not None and not self.vehiculo.estaDisponible():
            self.vehiculo.cambiarEstado()
