#Importacion de librerias necesarias para el proyecto.
from tkinter import *
from tkinter import ttk
import logging as lg
import datetime as dt

#Logs
lg.basicConfig(
    filename="errores_sistema.log",
    level=lg.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Variables globales para mostrar resultados en la interfaz
resultados_validacion = ""

def agregar_resultado(texto):
    """Agrega texto a los resultados de validación"""
    global resultados_validacion
    resultados_validacion += texto + "\n"
    text_resultados.delete(1.0, END)
    text_resultados.insert(END, resultados_validacion)

# Clase Cliente
class cliente:
    def __init__(self, id_cliente, nombre, email):
        global resultados_validacion
        agregar_resultado(f"\n--- Validando Cliente: {nombre} ---")
        
        # Validacion ID
        try:
            if id_cliente < 0:
                agregar_resultado(" Error: ID debe ser positivo")
        except TypeError:
            agregar_resultado(f" Error: ID inválido (debe ser número, recibido: {type(id_cliente).__name__})")
        else:
            agregar_resultado(" ID válido")
        finally:
            agregar_resultado("Validación de ID terminada")
        
        # Validacion de nombre
        try:
            if len(nombre) < 3:
                agregar_resultado(" Error: nombre demasiado corto (mínimo 3 caracteres)")
        except:
            agregar_resultado(" Error inesperado con nombre")
        else:
            agregar_resultado("Nombre válido")
        finally:
            agregar_resultado("Validación de nombre terminada")

        # Validacion de email
        try:
            if "@" not in email:
                agregar_resultado(" Error: email inválido (debe contener @)")
        except:
            agregar_resultado(" Error inesperado con email")
        else:
            agregar_resultado(" Email válido")
        finally:
            agregar_resultado("Validación de email terminada")
        
        # Atributos
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.email = email
        agregar_resultado(f" Cliente creado: {id_cliente} - {nombre}")

# Clase Servicio
class servicio:
    def __init__(self, nombre, precio_base):
        agregar_resultado(f"\n--- Validando Servicio: {nombre} ---")
        
        # Validación de nombre
        try:
            if len(nombre) < 3:
                agregar_resultado(" Error: nombre demasiado corto (mínimo 3 caracteres)")
        except:
            agregar_resultado(" Error inesperado con nombre")
        else:
            agregar_resultado(" Nombre válido")
        finally:
            agregar_resultado("Validación de nombre terminada")

        # Validación de precio_base
        try:
            if precio_base <= 0:
                agregar_resultado(" Error: precio inválido (debe ser mayor a 0)")
        except:
            agregar_resultado(" Error inesperado con precio")
        else:
            agregar_resultado(f" Precio válido: ${precio_base}")
        finally:
            agregar_resultado("Validación de precio terminada")

        self.nombre = nombre
        self.precio_base = precio_base
        agregar_resultado(f" Servicio creado: {nombre} - ${precio_base}")

class ReservaSala(servicio):
    def calcular_costo(self, horas):
        return self.precio_base * horas
    def descripcion(self):
        return "Reserva de sala por horas"

class AlquilerEquipo(servicio):
    def calcular_costo(self, horas):
        return (self.precio_base * horas) * 1.1
    def descripcion(self):
        return "Alquiler de equipos tecnológicos"

class Asesoria(servicio):
    def calcular_costo(self, horas):
        if horas < 1:
            return self.precio_base * horas * 1.2
        return self.precio_base * horas
    def descripcion(self):
        return "Asesoría especializada"

class reserva:
    def __init__(self, cliente, servicio, duracion, estado):
        agregar_resultado(f"\n--- Validando Reserva ---")
        
        # Validación de duración
        try:
            if duracion <= 0:
                agregar_resultado(" Error: duración inválida (debe ser mayor a 0)")
        except:
            agregar_resultado(" Error inesperado con duración")
        else:
            agregar_resultado(f"Duración válida: {duracion} horas")
        finally:
            agregar_resultado("Validación de duración terminada")

        # Validación de estado
        try:
            if estado not in ["activa", "pendiente", "cancelada"]:
                agregar_resultado(f" Error: estado inválido ({estado})")
        except:
            agregar_resultado(" Error inesperado con estado")
        else:
            agregar_resultado(f" Estado válido: {estado}")
        finally:
            agregar_resultado("Validación de estado terminada")

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = estado
        agregar_resultado(f" Reserva creada exitosamente")

def ejecutar_validaciones():
    """Ejecuta todas las validaciones al presionar el botón"""
    global resultados_validacion
    resultados_validacion = ""
    text_resultados.delete(1.0, END)
    
    agregar_resultado("=" * 50)
    agregar_resultado("INICIANDO VALIDACIONES DEL SISTEMA")
    agregar_resultado("=" * 50)
    
    # Crear clientes (algunos con errores para validar)
    agregar_resultado("\n" + "=" * 50)
    agregar_resultado("CREANDO CLIENTES")
    agregar_resultado("=" * 50)
    
    cliente1 = cliente("C01", "Andrés Gomez", "andres@mail.com")
    cliente2 = cliente("C02", "Ana Soto", "ana@mail.com")
    cliente3 = cliente("ID#99", "Error ID", "mail@mail.com")  # ID incorrecto (string en lugar de número)
    cliente4 = cliente("C03", "Jo", "jo@mail.com")  # Nombre corto
    cliente5 = cliente("C04", "Luis Paez", "luis_sin_arroba")  # Email inválido
    cliente6 = cliente("C05", "Marta Ruiz", "marta@mail.com")
    cliente7 = cliente("C06", "Pedro Gil", "pedro@mail.com")
    cliente8 = cliente("C07", "", "vacio@mail.com")  # Nombre vacío
    cliente9 = cliente("C08", "Raul Noa", "raul@mail.com")
    cliente10 = cliente("C09", "Sara Luz", "sara@mail.com")
    
    # Crear servicios
    agregar_resultado("\n" + "=" * 50)
    agregar_resultado("CREANDO SERVICIOS")
    agregar_resultado("=" * 50)
    
    servicio1 = ReservaSala("Sala VIP", 100)
    servicio2 = AlquilerEquipo("PC", 50)
    servicio3 = Asesoria("Asesoria", 200)
    servicio4 = servicio("A", -10)  # Nombre corto y precio negativo (errores)
    
    # Crear reservas
    agregar_resultado("\n" + "=" * 50)
    agregar_resultado("CREANDO RESERVAS")
    agregar_resultado("=" * 50)
    
    reserva1 = reserva(cliente1, servicio1, 3, "activa")
    reserva2 = reserva(cliente2, servicio2, -2, "pendiente")  # Duración inválida
    reserva3 = reserva(cliente6, servicio3, 1, "estado_invalido")  # Estado inválido
    
    # Mostrar cálculos de costo
    agregar_resultado("\n" + "=" * 50)
    agregar_resultado("CÁLCULOS DE COSTOS")
    agregar_resultado("=" * 50)
    
    agregar_resultado(f"Reserva Sala (3 horas): ${servicio1.calcular_costo(3)}")
    agregar_resultado(f"Alquiler Equipo (2 horas): ${servicio2.calcular_costo(2)}")
    agregar_resultado(f"Asesoría (0.5 horas): ${servicio3.calcular_costo(0.5)}")
    
    agregar_resultado("\n" + "=" * 50)
    agregar_resultado("VALIDACIONES COMPLETADAS")
    agregar_resultado("=" * 50)

# Crear ventana principal
Tkinter_inicializador = Tk()
Tkinter_inicializador.title("Sistema de Validación - Software FJ")
Tkinter_inicializador.geometry("800x600")

# Frame principal
frm = ttk.Frame(Tkinter_inicializador, padding=10)
frm.grid()

# Título
ttk.Label(frm, text="SISTEMA DE VALIDACIÓN DE CLIENTES, SERVICIOS Y RESERVAS", 
          font=("Arial", 12, "bold")).grid(column=0, row=0, pady=10)

# Botón para ejecutar validaciones
ttk.Button(frm, text="Ejecutar Validaciones", command=ejecutar_validaciones).grid(column=0, row=1, pady=10)

# Área de texto para mostrar resultados
text_resultados = Text(frm, width=90, height=30, wrap=WORD)
text_resultados.grid(column=0, row=2, pady=10)

# Scrollbar para el texto
scrollbar = ttk.Scrollbar(frm, orient=VERTICAL, command=text_resultados.yview)
scrollbar.grid(column=1, row=2, sticky="ns")
text_resultados.config(yscrollcommand=scrollbar.set)

# Barra de estado
label_variable = ttk.Label(frm, text="Presione 'Ejecutar Validaciones' para comenzar", font=("Arial", 9))
label_variable.grid(column=0, row=3, pady=5)

# Ejecutar validaciones automáticamente al iniciar
ejecutar_validaciones()

Tkinter_inicializador.mainloop()