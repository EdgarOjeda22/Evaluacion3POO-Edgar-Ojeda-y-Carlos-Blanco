from datetime import datetime

class TurnoAsignado:
    def __init__(self, franja, responsable):
        self._franja = franja
        self._responsable = responsable
        self._marcado_forzado = False
        self._historial_eventos = []
    
    @property
    def franja(self):
        return self._franja
    
    @property
    def responsable(self):
        return self._responsable
    
    @property
    def marcado_forzado(self) -> bool:
        return self._marcado_forzado
    
    @property
    def historial_eventos(self) -> list:
        return self._historial_eventos.copy()
    
    @property
    def duracion_horas(self) -> float:
        return self._franja.duracion_horas