from typing import List

class PlanSemanal:
    def __init__(self, semana: str, franjas: List):
        self._semana = semana
        self._franjas = franjas
        self._turnos_asignados = []
        self._historial_eventos = []
    
    @property
    def semana(self) -> str:
        return self._semana
    
    @property
    def franjas(self) -> List:
        return self._franjas.copy()
    
    @property
    def turnos_asignados(self) -> List:
        return self._turnos_asignados.copy()
    
    @property
    def historial_eventos(self) -> List:
        return self._historial_eventos.copy()
    
    @property
    def cobertura_porcentaje(self) -> float:
        if not self._franjas:
            return 0.0
        return (len(self._turnos_asignados) / len(self._franjas)) * 100
    
    @property
    def valido(self) -> bool:
        return len(self._turnos_asignados) == len(self._franjas)