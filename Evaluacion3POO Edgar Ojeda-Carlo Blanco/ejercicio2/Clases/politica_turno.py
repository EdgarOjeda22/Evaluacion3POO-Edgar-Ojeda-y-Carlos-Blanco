from abc import ABC, abstractmethod
from typing import List
from ejercicio2.Clases.turno_asignado import TurnoAsignado
from ejercicio2.Clases.colaborador import Colaborador

class PoliticaTurno(ABC):
    @abstractmethod
    def asignar(self, semana, colaboradores: List[Colaborador], franjas: List) -> List[TurnoAsignado]:
        pass

class TurnoFijo(PoliticaTurno):
    def __init__(self):
        self._titulares = {}
    
    def asignar(self, semana, colaboradores: List[Colaborador], franjas: List) -> List[TurnoAsignado]:
        turnos = []
        indice_colab = 0
        
        for franja in franjas:
            asignado = False
            intentos = 0
            
            while not asignado and intentos < len(colaboradores):
                colab = colaboradores[indice_colab]
                if self._puede_asignar(colab, franja, turnos):
                    turno = TurnoAsignado(franja, colab)
                    if not self._cumple_preferencia(colab, franja):
                        turno._marcado_forzado = True
                    turnos.append(turno)
                    asignado = True
                
                indice_colab = (indice_colab + 1) % len(colaboradores)
                intentos += 1
            
            if not asignado:
                turno = TurnoAsignado(franja, None)
                turnos.append(turno)
        
        return turnos
    
    def _puede_asignar(self, colaborador: Colaborador, franja, turnos_existentes) -> bool:
        horas_actuales = sum(t.duracion_horas for t in turnos_existentes 
                           if t.responsable and t.responsable.id_colaborador == colaborador.id_colaborador)
        return horas_actuales + franja.duracion_horas <= colaborador.horas_semana_max
    
    def _cumple_preferencia(self, colaborador: Colaborador, franja) -> bool:
        if colaborador.preferencia == "manana" and franja.hora_inicio.hour < 12:
            return True
        elif colaborador.preferencia == "tarde" and franja.hora_inicio.hour >= 12:
            return True
        elif colaborador.preferencia == "indistinto":
            return True
        return False

class TurnoRotativo(PoliticaTurno):
    def asignar(self, semana, colaboradores: List[Colaborador], franjas: List) -> List[TurnoAsignado]:
        turnos = []
        return turnos

class TurnoFlexible(PoliticaTurno):
    def asignar(self, semana, colaboradores: List[Colaborador], franjas: List) -> List[TurnoAsignado]:
        turnos = []
        return turnos