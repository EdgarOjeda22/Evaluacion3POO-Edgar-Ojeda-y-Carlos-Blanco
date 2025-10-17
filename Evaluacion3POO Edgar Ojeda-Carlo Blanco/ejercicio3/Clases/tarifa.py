from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from typing import List, Dict

class Tarifa(ABC):
    @abstractmethod
    def calcular_importe(self, inicio: datetime, fin: datetime) -> Dict:
        pass

class TarifaDiurna(Tarifa):
    def calcular_importe(self, inicio: datetime, fin: datetime) -> Dict:
        if inicio >= fin:
            raise ValueError("La fecha de inicio debe ser anterior a la de fin")
        
        total_minutos = self._calcular_minutos_diurnos(inicio, fin)
        valor_hora = 5000  
        total = (total_minutos / 60) * valor_hora
        
        return {
            "total": round(total, 2),
            "desglose": [{
                "desde": inicio,
                "hasta": fin,
                "tipo_tarifa": "Diurna",
                "minutos": total_minutos,
                "valor_hora": valor_hora,
                "subtotal": round(total, 2)
            }]
        }
    
    def _calcular_minutos_diurnos(self, inicio: datetime, fin: datetime) -> int:
     
        return int((fin - inicio).total_seconds() / 60)

class TarifaNocturna(Tarifa):
    def calcular_importe(self, inicio: datetime, fin: datetime) -> Dict:
        if inicio >= fin:
            raise ValueError("La fecha de inicio debe ser anterior a la de fin")
        
        total_minutos = int((fin - inicio).total_seconds() / 60)
        valor_hora = 7000  
        total = (total_minutos / 60) * valor_hora
        
        return {
            "total": round(total, 2),
            "desglose": [{
                "desde": inicio,
                "hasta": fin,
                "tipo_tarifa": "Nocturna",
                "minutos": total_minutos,
                "valor_hora": valor_hora,
                "subtotal": round(total, 2)
            }]
        }

class TarifaFinDeSemana(Tarifa):
    def calcular_importe(self, inicio: datetime, fin: datetime) -> Dict:
        if inicio >= fin:
            raise ValueError("La fecha de inicio debe ser anterior a la de fin")
        
        total_minutos = int((fin - inicio).total_seconds() / 60)
        valor_hora = 8000  
        total = (total_minutos / 60) * valor_hora
        
        return {
            "total": round(total, 2),
            "desglose": [{
                "desde": inicio,
                "hasta": fin,
                "tipo_tarifa": "Fin de Semana",
                "minutos": total_minutos,
                "valor_hora": valor_hora,
                "subtotal": round(total, 2)
            }]
        }