from datetime import datetime

class Retiro:
    def __init__(self, id_retiro: str, suscriptor, material, kg: float, fecha: datetime):
        self._id_retiro = id_retiro
        self._suscriptor = suscriptor
        self._material = material
        self._kg = kg
        self._fecha = fecha
        self._estado = "registrado"
        self._puntos_calculados = 0
        self._historial_eventos = []
    
    @property
    def id_retiro(self) -> str:
        return self._id_retiro
    
    @property
    def suscriptor(self):
        return self._suscriptor
    
    @property
    def material(self):
        return self._material
    
    @property
    def kg(self) -> float:
        return self._kg
    
    @property
    def fecha(self) -> datetime:
        return self._fecha
    
    @property
    def estado(self) -> str:
        return self._estado
    
    @property
    def puntos_calculados(self) -> float:
        return self._puntos_calculados
    
    @property
    def historial_eventos(self) -> list:
        return self._historial_eventos.copy()
    
    @property
    def fecha_ultimo_cambio(self) -> datetime:
        return self._historial_eventos[-1][0] if self._historial_eventos else self._fecha
    
    def validar(self):
        if self._kg > self._material.max_kg_por_bolsa():
            self.rechazar(f"Excede peso máximo: {self._material.max_kg_por_bolsa()} kg")
            return
        
        self._puntos_calculados = self._material.puntos(self._kg)
        self._suscriptor.acreditar_puntos(self._puntos_calculados)
        self._suscriptor.agregar_retiro_validado(self._fecha)
        self._estado = "validado"
        self._registrar_evento("validado", f"Puntos: {self._puntos_calculados}")
    
    def rechazar(self, motivo: str):
        self._estado = "rechazado"
        self._registrar_evento("rechazado", motivo)
    
    def _registrar_evento(self, tipo: str, detalle: str):
        self._historial_eventos.append((datetime.now(), tipo, detalle))