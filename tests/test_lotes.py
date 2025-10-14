import pytest
from shapely.geometry import Polygon
from lotes import Lote, Predio


def lote_exemplo():
    lote = Lote(
        id="L1",
        nome="Lote A",
        recuo=2.0,
        contorno=Polygon([(0, 0), (30, 0), (30, 20), (0, 20)]),
        predios=[
            Predio(id="P1", implantacao=Polygon([(5, 5), (10, 5), (10, 10), (5, 10)])),
            Predio(
                id="P2", implantacao=Polygon([(18, 6), (26, 6), (26, 14), (18, 14)])
            ),
            Predio(
                id="P3",
                implantacao=Polygon([(1, 1), (4, 1), (4, 4), (1, 4)]),
            ),
        ],
    )
    return lote


def test_area_total():
    assert pytest.approx(lote_exemplo().area_total()) == 600.0


def test_area_construida():
    assert pytest.approx(lote_exemplo().area_construida()) == 98.0


def test_area_livre():
    assert pytest.approx(lote_exemplo().area_livre()) == 502.0


def test_area_util_recuo():
    assert pytest.approx(lote_exemplo().area_util_recuo()) == 416.0


def test_recuo_preservado():
    assert lote_exemplo().recuo_preservado() is False
