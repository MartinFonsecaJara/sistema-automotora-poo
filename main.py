import tkinter as tk
from datetime import date, timedelta
from tkinter import messagebox, ttk

from clases.auto import Auto
from clases.cliente import Cliente
from clases.moto import Moto
from clases.reserva import Reserva
from clases.vendedor import Vendedor
from clases.venta import Venta


class SistemaAutomotoraApp:
    """Interfaz gráfica principal en Tkinter para el Sistema de Automotora."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Sistema de Gestión Automotora - POO")
        self.root.geometry("760x540")
        self.root.resizable(False, False)

        # Listas en memoria para almacenar objetos creados
        self.vehiculos: list = []
        self.reservas: list[Reserva] = []
        self.ventas: list[Venta] = []

        # Vendedor base de ejemplo para registrar ventas
        self.vendedor_default = Vendedor(
            1,
            "Carlos Soto",
            "15.678.901-2",
            "carlos@empresa.cl",
            "+56933333333",
            "Av. Central 123",
            0.05,
            800000.0,
            True,
        )

        self._construir_interfaz()

    def _construir_interfaz(self) -> None:
        """Crea las pestañas y widgets principales de la ventana."""
        titulo = tk.Label(
            self.root,
            text="Gestión de Automotora (POO + Tkinter)",
            font=("Arial", 15, "bold"),
            pady=10,
        )
        titulo.pack()

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=15, pady=10)

        # Pestañas
        self.tab_vehiculos = ttk.Frame(notebook)
        self.tab_reservas = ttk.Frame(notebook)
        self.tab_ventas = ttk.Frame(notebook)

        notebook.add(self.tab_vehiculos, text="1. Registrar Vehículo (Auto/Moto)")
        notebook.add(self.tab_reservas, text="2. Crear Reserva (Herencia Múltiple)")
        notebook.add(self.tab_ventas, text="3. Registrar Venta")

        self._armar_tab_vehiculos()
        self._armar_tab_reservas()
        self._armar_tab_ventas()

    # ---------------- PESTAÑA 1: VEHÍCULOS ----------------
    def _armar_tab_vehiculos(self) -> None:
        """Construye el formulario de registro de Autos y Motos."""
        frame = ttk.LabelFrame(
            self.tab_vehiculos, text="Datos del Vehículo", padding=15
        )
        frame.pack(fill="x", padx=15, pady=10)

        self.tipo_vehiculo_var = tk.StringVar(value="Auto")
        tk.Label(frame, text="Tipo:").grid(row=0, column=0, sticky="w", pady=4)
        ttk.Radiobutton(
            frame, text="Auto", variable=self.tipo_vehiculo_var, value="Auto"
        ).grid(row=0, column=1, sticky="w")
        ttk.Radiobutton(
            frame, text="Moto", variable=self.tipo_vehiculo_var, value="Moto"
        ).grid(row=0, column=2, sticky="w")

        tk.Label(frame, text="Marca:").grid(row=1, column=0, sticky="w", pady=4)
        self.entry_marca = ttk.Entry(frame, width=25)
        self.entry_marca.grid(row=1, column=1, padx=5)

        tk.Label(frame, text="Modelo:").grid(row=1, column=2, sticky="w", pady=4)
        self.entry_modelo = ttk.Entry(frame, width=25)
        self.entry_modelo.grid(row=1, column=3, padx=5)

        tk.Label(frame, text="Año:").grid(row=2, column=0, sticky="w", pady=4)
        self.entry_anio = ttk.Entry(frame, width=25)
        self.entry_anio.grid(row=2, column=1, padx=5)

        tk.Label(frame, text="Precio ($):").grid(row=2, column=2, sticky="w", pady=4)
        self.entry_precio = ttk.Entry(frame, width=25)
        self.entry_precio.grid(row=2, column=3, padx=5)

        tk.Label(frame, text="Patente:").grid(row=3, column=0, sticky="w", pady=4)
        self.entry_patente = ttk.Entry(frame, width=25)
        self.entry_patente.grid(row=3, column=1, padx=5)

        ttk.Button(frame, text="Guardar Vehículo", command=self._guardar_vehiculo).grid(
            row=4, column=0, columnspan=4, pady=10
        )

        self.lista_vehiculos = tk.Listbox(self.tab_vehiculos, height=10)
        self.lista_vehiculos.pack(fill="both", expand=True, padx=15, pady=5)

    def _guardar_vehiculo(self) -> None:
        """Valida los campos e instancia un objeto Auto o Moto."""
        marca = self.entry_marca.get().strip()
        modelo = self.entry_modelo.get().strip()
        anio_txt = self.entry_anio.get().strip()
        precio_txt = self.entry_precio.get().strip()
        patente = self.entry_patente.get().strip()

        if not (marca and modelo and anio_txt and precio_txt and patente):
            messagebox.showwarning(
                "Faltan datos", "Por favor completa todos los campos del vehículo."
            )
            return

        try:
            anio = int(anio_txt)
            precio = float(precio_txt)
        except ValueError:
            messagebox.showerror(
                "Error de tipo", "El año debe ser entero y el precio numérico."
            )
            return

        nuevo_id = len(self.vehiculos) + 1
        if self.tipo_vehiculo_var.get() == "Auto":
            vehiculo = Auto(
                nuevo_id,
                marca,
                modelo,
                anio,
                precio,
                "Blanco",
                0.0,
                patente,
                True,
                4,
                4,
                "Sedán",
                "Automática",
                1.8,
                450.0,
                6,
                "Delantera",
                14.0,
                18.0,
                5,
            )
        else:
            vehiculo = Moto(
                nuevo_id,
                marca,
                modelo,
                anio,
                precio,
                "Negro",
                0.0,
                patente,
                True,
                2,
                "Naked",
                300.0,
                "Líquida",
                2,
                "Disco",
                14.0,
                780.0,
                165.0,
                "Eléctrico",
                True,
            )

        self.vehiculos.append(vehiculo)
        self._refrescar_listas()
        messagebox.showinfo(
            "Éxito",
            f"{self.tipo_vehiculo_var.get()} {marca} {modelo} registrado correctamente.",
        )

        for entry in (
            self.entry_marca,
            self.entry_modelo,
            self.entry_anio,
            self.entry_precio,
            self.entry_patente,
        ):
            entry.delete(0, tk.END)

    # ---------------- PESTAÑA 2: RESERVAS ----------------
    def _armar_tab_reservas(self) -> None:
        """Construye el formulario para crear reservas (hereda de Cliente y Vehiculo)."""
        frame = ttk.LabelFrame(self.tab_reservas, text="Nueva Reserva", padding=15)
        frame.pack(fill="x", padx=15, pady=10)

        tk.Label(frame, text="Nombre Cliente:").grid(
            row=0, column=0, sticky="w", pady=4
        )
        self.entry_cli_nombre = ttk.Entry(frame, width=25)
        self.entry_cli_nombre.grid(row=0, column=1, padx=5)

        tk.Label(frame, text="RUT Cliente:").grid(row=0, column=2, sticky="w", pady=4)
        self.entry_cli_rut = ttk.Entry(frame, width=25)
        self.entry_cli_rut.grid(row=0, column=3, padx=5)

        tk.Label(frame, text="Monto Abono ($):").grid(
            row=1, column=0, sticky="w", pady=4
        )
        self.entry_abono = ttk.Entry(frame, width=25)
        self.entry_abono.grid(row=1, column=1, padx=5)

        tk.Label(frame, text="Vehículo:").grid(row=1, column=2, sticky="w", pady=4)
        self.combo_vehiculo_res = ttk.Combobox(frame, state="readonly", width=23)
        self.combo_vehiculo_res.grid(row=1, column=3, padx=5)

        ttk.Button(frame, text="Confirmar Reserva", command=self._guardar_reserva).grid(
            row=2, column=0, columnspan=4, pady=10
        )

        self.lista_reservas = tk.Listbox(self.tab_reservas, height=10)
        self.lista_reservas.pack(fill="both", expand=True, padx=15, pady=5)

    def _guardar_reserva(self) -> None:
        """Instancia una Reserva aplicando herencia múltiple de Cliente y Vehiculo."""
        nombre = self.entry_cli_nombre.get().strip()
        rut = self.entry_cli_rut.get().strip()
        abono_txt = self.entry_abono.get().strip()
        idx_veh = self.combo_vehiculo_res.current()

        if not (nombre and rut and abono_txt) or idx_veh == -1:
            messagebox.showwarning(
                "Faltan datos",
                "Completa los datos del cliente, abono y selecciona un vehículo.",
            )
            return

        try:
            abono = float(abono_txt)
        except ValueError:
            messagebox.showerror("Error de tipo", "El abono debe ser un número válido.")
            return

        veh = self.vehiculos[idx_veh]
        id_res = len(self.reservas) + 1

        reserva = Reserva(
            id_res,
            date.today(),
            date.today() + timedelta(days=7),
            abono,
            "Confirmada",
            f"RES-00{id_res}",
            "Presencial",
            "Reserva desde Tkinter",
            False,
            1,
            # Datos heredados de Cliente
            id_res,
            nombre,
            rut,
            "+56900000000",
            "cliente@correo.cl",
            "Sin dirección",
            date.today(),
            20000000.0,
            "Particular",
            True,
            # Datos heredados de Vehiculo
            veh.idVehiculo,
            veh.obtenerDescripcion().split()[0],
            " ".join(veh.obtenerDescripcion().split()[1:]),
            2024,
            veh.obtenerPrecio(),
            "Blanco",
            0.0,
            "XXYY11",
            veh.estaDisponible(),
            4,
        )
        self.reservas.append(reserva)
        self.lista_reservas.insert(tk.END, reserva.mostrarDetalle())
        messagebox.showinfo("Reserva Creada", "Reserva registrada exitosamente.")

    # ---------------- PESTAÑA 3: VENTAS ----------------
    def _armar_tab_ventas(self) -> None:
        """Construye el formulario para concretar ventas y cambiar estado del vehículo."""
        frame = ttk.LabelFrame(self.tab_ventas, text="Registrar Venta", padding=15)
        frame.pack(fill="x", padx=15, pady=10)

        tk.Label(frame, text="Cliente:").grid(row=0, column=0, sticky="w", pady=4)
        self.entry_venta_cli = ttk.Entry(frame, width=25)
        self.entry_venta_cli.grid(row=0, column=1, padx=5)

        tk.Label(frame, text="Descuento ($):").grid(row=0, column=2, sticky="w", pady=4)
        self.entry_descuento = ttk.Entry(frame, width=25)
        self.entry_descuento.insert(0, "0")
        self.entry_descuento.grid(row=0, column=3, padx=5)

        tk.Label(frame, text="Vehículo:").grid(row=1, column=0, sticky="w", pady=4)
        self.combo_vehiculo_ven = ttk.Combobox(frame, state="readonly", width=23)
        self.combo_vehiculo_ven.grid(row=1, column=1, padx=5)

        ttk.Button(frame, text="Concretar Venta", command=self._guardar_venta).grid(
            row=2, column=0, columnspan=4, pady=10
        )

        self.lista_ventas = tk.Listbox(self.tab_ventas, height=10)
        self.lista_ventas.pack(fill="both", expand=True, padx=15, pady=5)

    def _guardar_venta(self) -> None:
        """Registra una venta, calcula el total con descuento y marca el vehículo como vendido."""
        nombre_cli = self.entry_venta_cli.get().strip()
        desc_txt = self.entry_descuento.get().strip()
        idx_veh = self.combo_vehiculo_ven.current()

        if not nombre_cli or idx_veh == -1:
            messagebox.showwarning(
                "Faltan datos",
                "Ingresa el nombre del cliente y selecciona un vehículo.",
            )
            return

        veh = self.vehiculos[idx_veh]
        if not veh.estaDisponible():
            messagebox.showerror("No disponible", "Este vehículo ya fue vendido.")
            return

        try:
            descuento = float(desc_txt)
        except ValueError:
            messagebox.showerror("Error de tipo", "El descuento debe ser numérico.")
            return

        cliente = Cliente(
            1,
            nombre_cli,
            "11.111.111-1",
            "+56912345678",
            "correo@cli.cl",
            "Dirección",
            date.today(),
            30000000.0,
            "Particular",
            True,
        )
        id_venta = len(self.ventas) + 1
        venta = Venta(
            id_venta,
            date.today(),
            veh.obtenerPrecio(),
            descuento,
            "Transferencia",
            "En proceso",
            1,
            veh.obtenerPrecio() - descuento,
            0.0,
            "Venta desde Tkinter",
            cliente,
            self.vendedor_default,
            veh,
        )
        venta.registrarVenta()
        venta.confirmarVenta()
        self.vendedor_default.registrarVenta(venta)
        self.ventas.append(venta)

        total_final = venta.calcularTotal()
        self.lista_ventas.insert(
            tk.END,
            f"Venta #{id_venta} | Cliente: {nombre_cli} | Vehículo: {veh.obtenerDescripcion()} | Total: ${total_final:,.0f}",
        )
        self._refrescar_listas()
        messagebox.showinfo(
            "Venta Exitosa",
            f"Venta registrada por ${total_final:,.0f}. El vehículo pasó a estado 'Vendido'.",
        )

    def _refrescar_listas(self) -> None:
        """Actualiza el Listbox de vehículos y los Combobox en las otras pestañas."""
        self.lista_vehiculos.delete(0, tk.END)
        opciones_combo = []
        for v in self.vehiculos:
            estado_txt = "Disponible" if v.estaDisponible() else "Vendido"
            linea = f"[{v.idVehiculo}] {v.obtenerDescripcion()} - ${v.obtenerPrecio():,.0f} ({estado_txt})"
            self.lista_vehiculos.insert(tk.END, linea)
            opciones_combo.append(linea)

        self.combo_vehiculo_res["values"] = opciones_combo
        self.combo_vehiculo_ven["values"] = opciones_combo


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaAutomotoraApp(root)
    root.mainloop()
