from abc import ABC, abstractmethod
from typing import Dict

class PoliticaCancelacion(ABC):
    @abstractmethod
    def penalizacion(self, horas_previas: int, importe: float) -> Dict:
        pass

class CancelacionFlexible(PoliticaCancelacion):
    def penalizacion(self, horas_previas: int, importe: float) -> Dict:
        if horas_previas < 0 or importe < 0:
            raise ValueError("Horas previas e importe deben ser ≥ 0")
        
        if horas_previas >= 24:
            return {"monto_penalizacion": 0.0, "motivo": "Sin penalización (cancelación con ≥24h de anticipación)"}
        else:
            penalizacion = importe * 0.2
            return {"monto_penalizacion": round(penalizacion, 2), "motivo": "Penalización del 20% por cancelación con menos de 24h"}

class CancelacionEstricta(PoliticaCancelacion):
    def penalizacion(self, horas_previas: int, importe: float) -> Dict:
        if horas_previas < 0 or importe < 0:
            raise ValueError("Horas previas e importe deben ser ≥ 0")
        
        penalizacion = importe * 0.5
        return {"monto_penalizacion": round(penalizacion, 2), "motivo": "Penalización del 50% (política estricta)"}