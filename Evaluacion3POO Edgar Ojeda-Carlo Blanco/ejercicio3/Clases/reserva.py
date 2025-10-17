from datetime import datetime, timedelta
from typing import List, Dict, Tuple

from ejercicio3.Clases.politica_cancelacion import PoliticaCancelacion
from ejercicio3.Clases.tarifa import Tarifa
from ejercicio3.Clases.cancha import Cancha

class Reserva:
    def __init__(self, id_reserva: str, cancha: Cancha, cliente: str, inicio: datetime, fin: datetime):
        if not id_reserva or not cliente:
            raise ValueError("ID de reserva y cliente no pueden estar vacíos")
        if inicio >= fin:
            raise ValueError("La fecha de inicio debe ser anterior a la de fin")
        if inicio <= datetime.now():
            raise ValueError("La reserva debe ser en el futuro")
        
        self._id_reserva = id_reserva
        self._cancha = cancha
        self._cliente = cliente
        self._inicio = inicio
        self._fin = fin
        self._estado = "creada"
        self._importe = None
        self._desglose_tarifa = []
        self._historial_eventos: List[Tuple[datetime, str, str, float]] = []
        
        self._registrar_evento("reserva_creada", f"Reserva creada para {cliente}", None)
    
    @property
    def id_reserva(self) -> str:
        return self._id_reserva
    
    @property
    def cancha(self) -> Cancha:
        return self._cancha
    
    @property
    def cliente(self) -> str:
        return self._cliente
    
    @property
    def inicio(self) -> datetime:
        return self._inicio
    
    @property
    def fin(self) -> datetime:
        return self._fin
    
    @property
    def estado(self) -> str:
        return self._estado
    
    @property
    def importe(self) -> float:
        return self._importe
    
    @property
    def desglose_tarifa(self) -> List:
        return self._desglose_tarifa.copy()
    
    @property
    def historial_eventos(self) -> List:
        return self._historial_eventos.copy()
    
    def cotizar(self, tarifa: Tarifa):
        if self._estado != "creada":
            raise ValueError("Solo se puede cotizar reservas en estado 'creada'")
        
        resultado = tarifa.calcular_importe(self._inicio, self._fin)
        self._importe = resultado["total"]
        self._desglose_tarifa = resultado["desglose"]
        
        self._registrar_evento("cotizada", f"Reserva cotizada: ${self._importe}", self._importe)
    
    def confirmar(self, motivo: str):
        if self._estado != "creada":
            raise ValueError("Solo se puede confirmar reservas en estado 'creada'")
        
        if self._importe is None:
            raise ValueError("No se puede confirmar reserva sin cotización")
        
        if self._cancha.en_mantencion(self._inicio, self._fin):
            raise ValueError("No se puede reservar durante mantención programada")
        
        self._estado = "confirmada"
        self._registrar_evento("confirmada", f"Reserva confirmada. Motivo: {motivo}", self._importe)
    
    def cancelar(self, motivo: str, politica: PoliticaCancelacion):
        if self._estado not in ["creada", "confirmada"]:
            raise ValueError("Solo se puede cancelar reservas en estado 'creada' o 'confirmada'")
        
        horas_previas = max(0, int((self._inicio - datetime.now()).total_seconds() / 3600))
        
        if self._importe is not None:
            resultado_penalizacion = politica.penalizacion(horas_previas, self._importe)
            monto_penalizacion = resultado_penalizacion["monto_penalizacion"]
            motivo_penalizacion = resultado_penalizacion["motivo"]
        else:
            monto_penalizacion = 0
            motivo_penalizacion = "Sin importe definido"
        
        estado_anterior = self._estado
        self._estado = "cancelada"
        
        self._registrar_evento("cancelada", 
                             f"Reserva cancelada desde {estado_anterior}. {motivo_penalizacion}. Motivo: {motivo}", 
                             monto_penalizacion)
    
    def marcar_no_asistio(self, motivo: str):
        if self._estado != "confirmada":
            raise ValueError("Solo se puede marcar no asistió a reservas confirmadas")
        
        self._estado = "no_asistio"
        self._registrar_evento("no_asistio", f"Cliente no se presentó. Motivo: {motivo}", self._importe)
    
    def _registrar_evento(self, tipo: str, detalle: str, monto: float = None):
        evento = (datetime.now(), tipo, detalle, monto) if monto is not None else (datetime.now(), tipo, detalle, 0)
        self._historial_eventos.append(evento)
    
    def __str__(self):
        return f"Reserva {self._id_reserva}: {self._cliente} - {self._estado} - ${self._importe if self._importe else 'No cotizada'}"