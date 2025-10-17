import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ejercicio1.Clases.cita import Cita
from ejercicio1.Clases.servicio import CorteCabello, Coloracion
from ejercicio1.Clases.agenda import Agenda
from datetime import datetime, timedelta

def main_ejercicio1():
    print("EJERCICIO 1")
    
    agenda = Agenda()
    corte = CorteCabello()
    color = Coloracion()
    
    ahora = datetime.now()

    cita1 = Cita("C001", "Cliente A", "Profesional X", ahora + timedelta(hours=1))
    cita2 = Cita("C002", "Cliente B", "Profesional Y", ahora + timedelta(hours=1)) 
    
    try:
        agenda.agregar(cita1)
        agenda.agregar(cita2)
        print("Citas agregadas")
        
        cita1.asignar_servicio(corte)
        cita2.asignar_servicio(color)
        print("Servicios asignados")
    
        cita1.confirmar("Confirmación", agenda)
        print("Cita 1 confirmada")
        
        cita2.confirmar("Confirmación", agenda)  
        print("Cita 2 confirmada")
        
        print(f"\nCita 1: {cita1.estado}, {cita1.duracion_min}min")
        print(f"Cita 2: {cita2.estado}, {cita2.duracion_min}min")
        
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main_ejercicio1()


import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ejercicio2.Clases.colaborador import Colaborador
from ejercicio2.Clases.franja import Franja
from ejercicio2.Clases.plan_semanal import PlanSemanal
from ejercicio2.Clases.politica_turno import TurnoFijo
from datetime import time

def main_ejercicio2():
    colaboradores = [
        Colaborador("C001", "Ana López", 20, "manana"),
        Colaborador("C002", "Carlos Ruiz", 15, "tarde")
    ]
    
    franjas = [
        Franja("Lunes", time(8, 0), time(12, 0)),
        Franja("Lunes", time(14, 0), time(18, 0))
    ]
    
    plan = PlanSemanal("2024-10-21", franjas)
    
    politica = TurnoFijo()
    turnos = politica.asignar(plan.semana, colaboradores, franjas)
    
    for turno in turnos:
        plan._turnos_asignados.append(turno)
    
    print("EJERCICIO 2 ")
    print("Asignaciones:")
    for turno in plan.turnos_asignados:
        if turno.responsable:
            forzado = " (FORZADO)" if turno.marcado_forzado else ""
            print(f"{turno.franja.dia} {turno.franja.hora_inicio}-{turno.franja.hora_fin}: {turno.responsable.nombre}{forzado}")
        else:
            print(f"{turno.franja.dia} {turno.franja.hora_inicio}-{turno.franja.hora_fin}: SIN ASIGNAR")
    
    print(f"\nCobertura: {plan.cobertura_porcentaje}%")
    
    print("\nEventos:")
    for evento in plan.historial_eventos:
        print(f"{evento[1]}: {evento[2]}")

if __name__ == "__main__":
    main_ejercicio2()




import sys
import os
directorio_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, directorio_raiz)
from ejercicio3.Clases.cancha import Cancha
from ejercicio3.Clases.reserva import Reserva
from ejercicio3.Clases.tarifa import TarifaDiurna, TarifaNocturna, TarifaFinDeSemana
from ejercicio3.Clases.politica_cancelacion import PoliticaCancelacion, CancelacionFlexible, CancelacionEstricta
from datetime import datetime, timedelta

def ejercicio3():
    print("EJERCICIO 3")
    
    try:

        cancha1 = Cancha("C1", "Cancha Central")
        print("Cancha creada:", cancha1)
        
        mant_inicio = datetime.now() + timedelta(days=2)
        mant_fin = mant_inicio + timedelta(hours=2)
        cancha1.bloquear_mantencion(mant_inicio, mant_fin)
        print("Mantención programada")

        reserva_inicio = datetime.now() + timedelta(days=1)
        reserva_fin = reserva_inicio + timedelta(hours=2)
        
        reserva1 = Reserva("R001", cancha1, "Juan Valdivia", reserva_inicio, reserva_fin)
        print("Reserva creada:", reserva1)
        
        print("\nCOTIZACIONES CON DIFERENTES TARIFAS")
        
      
        tarifa_diurna = TarifaDiurna()
        reserva1.cotizar(tarifa_diurna)
        print(f"Tarifa Diurna: ${reserva1.importe}")
        
      
        reserva_nocturna = Reserva("R002", cancha1, "Edgar Ojeda", 
                                 datetime.now() + timedelta(days=1, hours=20),
                                 datetime.now() + timedelta(days=1, hours=22))
        tarifa_nocturna = TarifaNocturna()
        reserva_nocturna.cotizar(tarifa_nocturna)
        print(f"Tarifa Nocturna: ${reserva_nocturna.importe}")
        
     
        reserva_finde = Reserva("R003", cancha1, "Carlos Blaco",
                              datetime.now() + timedelta(days=5),  
                              datetime.now() + timedelta(days=5, hours=2))
        tarifa_finde = TarifaFinDeSemana()
        reserva_finde.cotizar(tarifa_finde)
        print(f"Tarifa Fin de Semana: ${reserva_finde.importe}")
        
        print("\nCONFIRMACIÓN DE RESERVA")
        reserva1.confirmar("Cliente confirmo asistencia")
        print("Reserva confirmada")
        
        
        print("\nPOLITICAS DE CANCELACION")
        
        politica_flexible = CancelacionFlexible()
        politica_estricta = CancelacionEstricta()
        
        test_cases = [
            (30, 10000, "Flexible (30h antes)"),
            (12, 10000, "Flexible (12h antes)"), 
            (48, 10000, "Estricta (48h antes)"),
            (0, 10000, "Estricta (0h antes)")
        ]
        
        for horas, importe, descripcion in test_cases:
            if "Flexible" in descripcion:
                resultado = politica_flexible.penalizacion(horas, importe)
            else:
                resultado = politica_estricta.penalizacion(horas, importe)
            
            print(f"{descripcion}: {resultado['motivo']} - ${resultado['monto_penalizacion']}")
        
        print("\nCANCELACIÓN DE RESERVA ")
        reserva1.cancelar("Emergencia familiar", politica_flexible)
        print("Reserva cancelada con política flexible")
        
        print(f"\n-HISTORIAL COMPLETO DE {reserva1.id_reserva} ")
        for evento in reserva1.historial_eventos:
            if len(evento) == 4:
                timestamp, tipo, detalle, monto = evento
                monto_str = f" - Monto: ${monto}" if monto else ""
            else:
                timestamp, tipo, detalle = evento
                monto_str = ""
            print(f"  {timestamp.strftime('%H:%M')} - {tipo}: {detalle}{monto_str}")

        print("\n--- VERIFICACIÓN DE MANTENCIÓN ---")
        try:
            reserva_mantencion = Reserva("R004", cancha1, "Ana Silva", mant_inicio, mant_fin)
            reserva_mantencion.cotizar(tarifa_diurna)
            reserva_mantencion.confirmar("Reserva durante mantención")
            print(" ERROR:fallada al confirmar reserva durante mantención")
        except ValueError as e:
            print(f"Bloqueado por mantención: {e}")
        
      
        print(f"\n--- INFORMACIÓN DE {cancha1.nombre} ---")
        print(f"ID: {cancha1.id_cancha}")
        print(f"Mantenciones programadas: {len(cancha1.calendario_mantencion)}")
        print(f"Eventos registrados: {len(cancha1.historial_eventos)}")
        

    except Exception as e:
        print(f" Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    ejercicio3()




import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ejercicio4.Clases.material import Plastico, Vidrio, PapelCarton
from ejercicio4.Clases.suscriptor import Suscriptor
from ejercicio4.Clases.retiro import Retiro
from ejercicio4.Clases.gestor_bonos import GestorBonos
from datetime import datetime

def main():
    print(" EJERCICIO 4")
    
    plastico = Plastico()
    vidrio = Vidrio()
    papel = PapelCarton()
    
    suscriptor = Suscriptor("S1", "Calle Principal")
    print("Suscriptor creado")
    
    gestor_bonos = GestorBonos()
    
    print("\nRegistro y validación de retiros")
    retiro1 = Retiro("RET1", suscriptor, plastico, 5.0, datetime.now())
    retiro1.validar()
    print(f"Retiro 1: {retiro1.puntos_calculados} puntos")
    
    retiro2 = Retiro("RET2", suscriptor, vidrio, 3.0, datetime.now())
    retiro2.validar()
    print(f"Retiro 2: {retiro2.puntos_calculados} puntos")
    
    retiro3 = Retiro("RET3", suscriptor, papel, 8.0, datetime.now())
    retiro3.validar()
    print(f"Retiro 3: {retiro3.puntos_calculados} puntos")
    
    print(f"\nBono semanal")
    print(f"Retiros esta semana: {suscriptor.retiros_validados_semana}")
    if gestor_bonos.verificar_bono_semanal(suscriptor):
        print("Bono aplicado: +10 puntos")
    
    print(f"\nEstrategia de peso")
    retiro_pesado = Retiro("RET004", suscriptor, plastico, 10.0, datetime.now())
    try:
        retiro_pesado.validar()
        print("Retiro pesado validado")
    except Exception as e:
        print(f"Retiro rechazado: {e}")
    
    print(f"\nResultados finales")
    print(f"Puntos totales: {suscriptor.saldo_puntos}")
    print(f"Estado suscriptor: {suscriptor.estado}")

if __name__ == "__main__":
    main()



