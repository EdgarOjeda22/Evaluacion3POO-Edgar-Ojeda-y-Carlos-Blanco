class Agenda:
    def __init__(self):
        self._citas = []

    @property
    def citas(self) -> list:
        return self._citas.copy()

    def agregar(self, cita):
        for c in self._citas:
            if c.id_cita == cita.id_cita:
                raise ValueError("ID de cita ya existe")
        self._citas.append(cita)

    def existe_solape(self, profesional: str, inicio, fin) -> bool:
        for cita in self._citas:
            if (cita.profesional == profesional and 
                cita.estado == "confirmada" and  
                self._intervalos_se_solapan(inicio, fin, cita.inicio, cita.fin)):
                return True
        return False

    def _intervalos_se_solapan(self, inicio1, fin1, inicio2, fin2) -> bool:
        return inicio1 < fin2 and inicio2 < fin1