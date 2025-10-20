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
        return self.contorno.area

    def area_construida(self) -> float:
        """Soma das áreas das implantações dos prédios."""
        return sum(predio.implantacao.area for predio in self.predios)

    def area_livre(self) -> float:
        """Área do lote menos a área construída."""
        return self.area_total() - self.area_construida()

    def area_util_recuo(self) -> float:
        """Área útil após aplicar recuo interno."""
        return self.contorno.buffer(-self.recuo).area

    def recuo_preservado(self) -> bool:
        """Verifica se algum prédio invade a faixa de recuo."""
        # área original menos área com recuo aplicado
        zona_recuo = self.contorno.difference(self.contorno.buffer(-self.recuo))
        
        # algum prédio intersecta a zona de recuo
        for predio in self.predios:
            if predio.implantacao.intersects(zona_recuo):
                return False
        
        return True