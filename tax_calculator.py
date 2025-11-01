from abc import ABC, abstractmethod

class BaseTaxCalculator(ABC):
    @abstractmethod
    def calculate(self, subtotal: float) -> float:
        raise NotImplementedError
        
class NormalTaxCalculator(BaseTaxCalculator):
    def __init__(self, rate: float = 0.13) -> None:
        self._rate = rate
        
    def calculate(self, subtotal: float) -> float:
        return round(subtotal * self._rate, 2)
    
class ZeroTaxCalculator(BaseTaxCalculator):
    def calculate(self, subtotal: float) -> float:
        return 0.0