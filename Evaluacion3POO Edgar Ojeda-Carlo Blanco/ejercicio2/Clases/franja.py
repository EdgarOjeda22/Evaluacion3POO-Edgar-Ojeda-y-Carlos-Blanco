from datetime import time

class Franja:
    def __init__(self, dia: str, hora_inicio: time, hora_fin: time):
        self._dia = dia
        self._hora_inicio = hora_inicio
        self._hora_fin = hora_fin
    
    @property
    def dia(self) -> str:
        return self._dia
    
    @property
    def hora_inicio(self) -> time:
        return self._hora_inicio
    
    @property
    def hora_fin(self) -> time:
        return self._hora_fin
    
    @property
    def duracion_horas(self) -> float:
        return (self._hora_fin.hour - self._hora_inicio.hour) + (self._hora_fin.minute - self._hora_inicio.minute) / 60