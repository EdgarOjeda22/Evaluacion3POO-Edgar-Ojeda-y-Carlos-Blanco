
from datetime import datetime
from typing import List, Tuple
from .calendario_cancha import CalendarioCancha

class Cancha:
    def __init__(self, id_cancha: str, nombre: str):
        if not id_cancha or not nombre:
            raise ValueError("ID y nombre de cancha no pueden estar vacíos")
        
        self._id_cancha = id_cancha
        self._nombre = nombre
        self._calendario = CalendarioCancha()
        self._historial_eventos: List[Tuple[datetime, str, str]] = []
        
        self._registrar_evento("cancha_creada", f"Cancha {nombre} creada")
    
    @property
    def id_cancha(self) -> str:
        return self._id_cancha
    
    @property
    def nombre(self) -> str:
        return self._nombre
    
    @property
    def calendario_mantencion(self) -> List[Tuple]:
        return self._calendario.mantenciones
    
    @property
    def historial_eventos(self) -> List[Tuple]:
        return self._historial_eventos.copy()
    
    def bloquear_mantencion(self, inicio: datetime, fin: datetime):
        self._calendario.agregar_mantencion(inicio, fin)
        self._registrar_evento("mantencion_bloqueada", f"Mantención programada: {inicio} a {fin}")
    
    def desbloquear_mantencion(self, inicio: datetime, fin: datetime):
        self._calendario.eliminar_mantencion(inicio, fin)
        self._registrar_evento("mantencion_desbloqueada", f"Mantención eliminada: {inicio} a {fin}")
    
    def en_mantencion(self, inicio: datetime, fin: datetime) -> bool:
        return self._calendario.intersecta_mantencion(inicio, fin)
    
    def _registrar_evento(self, tipo: str, detalle: str):
        evento = (datetime.now(), tipo, detalle)
        self._historial_eventos.append(evento)
    
    def __str__(self):
        return f"Cancha {self._id_cancha}: {self._nombre}"