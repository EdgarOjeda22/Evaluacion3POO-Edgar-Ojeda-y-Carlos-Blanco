from abc import ABC, abstractmethod

class Material(ABC):
    @abstractmethod
    def puntos(self, kg: float) -> float:
        pass
    
    @abstractmethod
    def max_kg_por_bolsa(self) -> float:
        pass

class Plastico(Material):
    def puntos(self, kg: float) -> float:
        return kg * 10
    
    def max_kg_por_bolsa(self) -> float:
        return 8.0

class Vidrio(Material):
    def puntos(self, kg: float) -> float:
        return kg * 5
    
    def max_kg_por_bolsa(self) -> float:
        return 5.0

class PapelCarton(Material):
    def puntos(self, kg: float) -> float:
        return kg * 7
    
    def max_kg_por_bolsa(self) -> float:
        return 12.0