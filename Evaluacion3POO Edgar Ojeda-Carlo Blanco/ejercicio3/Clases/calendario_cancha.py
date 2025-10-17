from datetime import datetime
from typing import List, Tuple

class CalendarioCancha:
    def __init__(self):
        self._mantenciones: List[Tuple[datetime, datetime]] = []
    
    @property
    def mantenciones(self) -> List[Tuple]:
        return self._mantenciones.copy()
    
    def agregar_mantencion(self, inicio: datetime, fin: datetime):
        "Agrega intervalo de mantención validando no solape"
        if inicio >= fin:
            raise ValueError("La fecha de inicio debe ser anterior a la de fin")
        
        for mant_inicio, mant_fin in self._mantenciones:
            if (inicio < mant_fin and mant_inicio < fin):
                raise ValueError("El intervalo de mantención se solapa con uno existente")
        
        self._mantenciones.append((inicio, fin))
    
    def eliminar_mantencion(self, inicio: datetime, fin: datetime):
        "Elimina intervalo de mantención específico"
        if (inicio, fin) in self._mantenciones:
            self._mantenciones.remove((inicio, fin))
    
    def intersecta_mantencion(self, inicio: datetime, fin: datetime) -> bool:
        "Verifica si el intervalo propuesto intersecta con mantención"
        for mant_inicio, mant_fin in self._mantenciones:
            if (inicio < mant_fin and mant_inicio < fin):
                return True
        return False
    
    def esta_disponible(self, inicio: datetime, fin: datetime) -> bool:
        "Verifica disponibilidad (no en mantención)"
        return not self.intersecta_mantencion(inicio, fin)