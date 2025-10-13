from shapely.geometry import Polygon
from dataclasses import dataclass


@dataclass(kw_only=True, frozen=True)
class Predio:
    id: str
    implantacao: Polygon


@dataclass(kw_only=True, frozen=True)
class Lote:
    id: str
    nome: str
    contorno: Polygon
    recuo: float
    predios: list[Predio]

    def area_total(self) -> float:
        """Área total do lote."""
        ...

    def area_construida(self) -> float:
        """Soma das áreas das implantações dos prédios."""
        ...

    def area_livre(self) -> float:
        """Área do lote menos a área construída."""
        ...

    def area_util_recuo(self) -> float:
        """Área útil após aplicar recuo interno."""
        ...

    def recuo_preservado(self) -> bool:
        """Verifica se algum prédio invade a faixa de recuo."""
        ...
