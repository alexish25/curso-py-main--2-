
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List
import sys

# Agregar la carpeta framework al path para poder importar
sys.path.insert(0, str(Path(__file__).parent.parent / "framework"))

# Importamos las clases del framework que YA ESTÁ LISTO
from database_framework import (
    Entidad,
    RepositorioJSON,
    SistemaGestion,
    validar_no_vacio,
    validar_positivo,
    validar_rango,
    mostrar_tabla
)


@dataclass
class Habitaciones(Entidad):
    """
    Entidad que representa la Habitaciones en un Hotel.

    Atributos:
        id_hab: Identificador único de la Habitaciones
        nombre: Nombre de la persona que Reserva las Habitaciones
        tipo: Si la habitacion es ("Simple", "Doble", "Suite")
        precio: Precio unitario de la Habitaciones
        stock: Si mantiene Habitaciones Disponible
    """
    id_hab:int
    tipo:str
    precio:float
    stock:int

    def obtener_id_hab(self) -> int:
        return self.id_hab
    
    @classmethod
    def desde_diccionario(cls, datos: Dict[str, Any]) -> Habitaciones:
        return cls(**datos)

    def validar(self) -> bool:
        """Valida que las Habitaciones tenga datos correctos."""
        if not validar_no_vacio(self.nombre, "nombre"):
            return False
        if not validar_no_vacio(self.tipo, "tipo"):
            return False
        if not validar_positivo(self.precio, "precio"):
            return False
        if self.stock < 0:
            print("❌ Error: El stock no puede ser negativo")
            return False
        return True
    
    def tiene_stock(self) -> bool:
        """Verifica si hay stock disponible."""
        return self.stock > 0

    def descontar_stock(self, cantidad: int) -> bool:
        """Descuenta stock si hay suficiente disponible."""
        if self.stock >= cantidad:
            self.stock -= cantidad
            return True
        return False
    

@dataclass
class Huespedes(Entidad):
    """
    Entidad que representa los Huespedes en un Hotel.

    Atributos:
        id_huespedes: Identificador único de los Huespedes en la Habitaciones
        nombre: Nombre del Huespede en las Habitaciones
        email: Correo electronico del Huespedes
        """      
    id_huespedes:int
    nombre:str
    email: str
    
    def obtener_id(self) -> int:
        return self.id_huespedes

    @classmethod
    def desde_diccionario(cls, datos: Dict[str, Any]) -> Huespedes:
        return cls(**datos)

    def validar(self) -> bool:
        """Valida que el cliente tenga datos correctos."""
        if not validar_no_vacio(self.nombre, "nombre"):
            return False
        if not validar_no_vacio(self.email, "email"):
            return False
        if "@" not in self.email:
            print("❌ Error: El email debe tener formato válido")
            return False
        return True


@dataclass
class Reservaciones(Entidad):
    """
    Entidad que representa las Reservas en un Hotel.

    Atributos:
        id_reserva: Identificador único de las Reserva en el Hotel
        fecha y hora: Numero donde va estar alojado en el hotel
        numeros_personas: Cantidad de personas en el Hotel
        """   
    
    id_reserva:str
    fecha_hora: str
    numero_personas:float

    @classmethod
    
    def obtener_id(self) -> int:
        return self.id_reserva

    @classmethod
    def desde_diccionario(cls, datos: Dict[str, Any]) -> Reservaciones:
        return cls(**datos)

    def validar(self) -> bool:
        """Valida que el cliente tenga datos correctos."""
        if not validar_no_vacio(self.fecha_hora, "Fecha y Hora"):
            return False
        if not validar_no_vacio(self.numero_personas, "Numero de Personas"):
            return False
        if "@" not in self.numero_personas:
            print("❌ Error: Los Numeros de Personas debe tener formato válido")
            return False
        return True

class SistemaHotel(SistemaGestion):
    """
    Sistema completo de gestion para un Hotel
    
    
    Este sistema te permite:
    
    """
    
    def __init__(self):
        super().__init__("SistemaHotel")
        
        
        self.habitaciones = RepositorioJSON(
            "habitaciones",  
            Habitaciones,       
            self.directorio_datos
        )

        self.huespedes = RepositorioJSON(
            "huespedes", 
            Huespedes,       
            self.directorio_datos
        )

        self.reservaciones = RepositorioJSON(
            "reservaciones", 
            Reservaciones,      
            self.directorio_datos
        )
        
        
    # TODO: Implementa métodos para agregar entidades
    

    def agregar_habitaciones(self, habitaciones: Habitaciones) -> bool:
        if not habitaciones.validar():
            return False
        return self.habitaciones.insertar(habitaciones)

    def agregar_huespedes(self, huespedes: Huespedes) -> bool:
        if not huespedes.validar():
            return False
        return self.huespedes.insertar(huespedes)

    
    def listar_habitaciones(self) -> List[Habitaciones]:
        return self.habitaciones.consultar_todos()

    def listar_huespedes(self) -> List[Huespedes]:
        return self.huespedes.consultar_todos()

    # TODO: Implementa métodos para buscar por ID
    def buscar_habitaciones(self, id: int) -> Habitaciones | None:
        return self.habitaciones.consultar_por_id(id)
    
    
    
    
    


