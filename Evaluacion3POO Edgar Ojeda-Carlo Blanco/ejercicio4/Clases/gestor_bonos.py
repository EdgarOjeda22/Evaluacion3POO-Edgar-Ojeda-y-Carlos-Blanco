from datetime import datetime

class GestorBonos:
    def __init__(self):
        self._bonos_aplicados = {}
    
    def verificar_bono_semanal(self, suscriptor):
        if suscriptor.retiros_validados_semana >= 3:
            semana_actual = datetime.now().strftime("%Y-%U")
            
            if suscriptor.id_suscriptor not in self._bonos_aplicados:
                self._bonos_aplicados[suscriptor.id_suscriptor] = {}
            
            if semana_actual not in self._bonos_aplicados[suscriptor.id_suscriptor]:
                suscriptor.acreditar_puntos(10)
                self._bonos_aplicados[suscriptor.id_suscriptor][semana_actual] = True
                suscriptor._registrar_evento("bono_aplicado", "Bono semanal +10 puntos")
                return True
        return False