from datetime import datetime, timedelta

class Cita:
    def __init__(self, id_cita: str, cliente: str, profesional: str, inicio: datetime):
        if inicio <= datetime.now():
            raise ValueError("El inicio debe ser una fecha futura")
        if not cliente or not profesional:
            raise ValueError("Cliente y profesional no pueden estar vacíos")
        
        self._id_cita = id_cita
        self._cliente = cliente
        self._profesional = profesional
        self._inicio = inicio
        self._duracion_min = 0
        self._estado = "creada"
        self._historial_eventos = []
        
        self._registrar_evento("cita creada", f"Cita {id_cita} creada")

    @property
    def id_cita(self) -> str:
        return self._id_cita

    @property
    def cliente(self) -> str:
        return self._cliente

    @property
    def profesional(self) -> str:
        return self._profesional

    @property
    def inicio(self) -> datetime:
        return self._inicio

    @property
    def duracion_min(self) -> int:
        return self._duracion_min

    @property
    def estado(self) -> str:
        return self._estado

    @property
    def historial_eventos(self) -> list:
        return self._historial_eventos.copy()

    @property
    def fin(self) -> datetime:
        if self._duracion_min > 0:
            return self._inicio + timedelta(minutes=self._duracion_min)
        return self._inicio

    def asignar_servicio(self, servicio):
        if self._estado != "creada":
            raise ValueError("Solo se puede asignar servicio a citas en estado 'creada'")
        
        self._duracion_min = servicio.duracion_min()
        self._registrar_evento("servicio asignado", f"Servicio {servicio.__class__.__name__} asignado")

    def confirmar(self, motivo: str, agenda):
        if self._estado != "creada":
            raise ValueError("Solo se puede confirmar citas en estado 'creada'")
        
        if self._duracion_min == 0:
            raise ValueError("Debe asignar un servicio antes de confirmar")
        
        if agenda.existe_solape(self._profesional, self.inicio, self.fin):
            raise ValueError("Existe solape con otra cita del mismo profesional")
        
        self._estado = "confirmada"
        self._registrar_evento("cita_confirmada", f"Cita confirmada: {motivo}")

    def cancelar(self, motivo: str):
        if self._estado not in ["creada", "confirmada"]:
            raise ValueError("Solo se puede cancelar citas en estado 'creada' o 'confirmada'")
        
        self._estado = "cancelada"
        self._registrar_evento("cita cancelada", f"Cita cancelada: {motivo}")

    def _registrar_evento(self, tipo: str, detalle: str):
        self._historial_eventos.append((datetime.now(), tipo, detalle))