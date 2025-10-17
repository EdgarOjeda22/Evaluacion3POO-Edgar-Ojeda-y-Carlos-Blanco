from datetime import datetime
from typing import List, Tuple

class Colaborador:
    def __init__(self, id_colaborador: str, nombre: str, horas_semana_max: int, preferencia: str):
        self._id_colaborador = id_colaborador
        self._nombre = nombre
        self._horas_semana_max = horas_semana_max
        self._preferencia = preferencia
        self._no_disponible = []
        self._historial_eventos = []
    
    @property
    def id_colaborador(self) -> str:
        return self._id_colaborador
    
    @property
    def nombre(self) -> str:
        return self._nombre
    
    @property
    def horas_semana_max(self) -> int:
        return self._horas_semana_max
    
    @property
    def preferencia(self) -> str:
        return self._preferencia
    
    @property
    def no_disponible(self) -> List:
        return self._no_disponible.copy()
    
    @property
    def historial_eventos(self) -> List:
        return self._historial_eventos.copy()
    
    @property
    def horas_asignadas_semana(self) -> float:
        return 0.0