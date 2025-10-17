from datetime import datetime, timedelta

class Suscriptor:
    def __init__(self, id_suscriptor: str, direccion: str):
        self._id_suscriptor = id_suscriptor
        self._direccion = direccion
        self._saldo_puntos = 0
        self._estado = "habilitado"
        self._historial_eventos = []
        self._retiros_validados = []
    
    @property
    def id_suscriptor(self) -> str:
        return self._id_suscriptor
    
    @property
    def direccion(self) -> str:
        return self._direccion
    
    @property
    def saldo_puntos(self) -> float:
        return self._saldo_puntos
    
    @property
    def estado(self) -> str:
        return self._estado
    
    @property
    def historial_eventos(self) -> list:
        return self._historial_eventos.copy()
    
    @property
    def retiros_validados_semana(self) -> int:
        hoy = datetime.now()
        inicio_semana = hoy - timedelta(days=hoy.weekday())
        return len([r for r in self._retiros_validados if r >= inicio_semana])
    
    def acreditar_puntos(self, puntos: float):
        self._saldo_puntos += puntos
    
    def agregar_retiro_validado(self, fecha: datetime):
        self._retiros_validados.append(fecha)
    
    def _registrar_evento(self, tipo: str, detalle: str):
        self._historial_eventos.append((datetime.now(), tipo, detalle))