
#region --- Imports -----------------------------------------------------------


from abc import ABC, abstractmethod


#endregion --------------------------------------------------------------------




#region --- Tool Class --------------------------------------------------------


class Tool(ABC):
    """Clase base para todas las herramientas."""

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        pass

    @abstractmethod
    def run(self, input_text: str) -> str:
        pass


#endregion --------------------------------------------------------------------
