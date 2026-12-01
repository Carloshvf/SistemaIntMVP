from pathlib import Path

import pandas as pd
import pytest

from model.avaliador import calcular_metricas
from model.modelo import Modelo

CAMINHO_DADOS_TESTE = Path(__file__).resolve().parent / 'dados' / 'dados_teste_vinhos.csv'

ACURACIA_MINIMA = 0.72
F1_MACRO_MINIMO = 0.70
RECALL_RUIM_MINIMO = 0.55

@pytest.fixture(scope='module')
def metricas():
    """Carrega o modelo, prevê o conjunto de teste e calcula as métricas uma única vez."""
    dados = pd.read_csv(CAMINHO_DADOS_TESTE)
    y_previsto = Modelo().prever(dados)
    return calcular_metricas(dados['classe'], y_previsto)

def test_acuracia_minima(metricas):
    assert metricas['acuracia'] >= ACURACIA_MINIMA, (
        f"Acurácia {metricas['acuracia']:.3f} abaixo do mínimo de {ACURACIA_MINIMA}"
    )


def test_f1_macro_minimo(metricas):
    assert metricas['f1_macro'] >= F1_MACRO_MINIMO, (
        f"F1 macro {metricas['f1_macro']:.3f} abaixo do mínimo de {F1_MACRO_MINIMO}"
    )


def test_recall_classe_ruim_minimo(metricas):
    assert metricas['recall_ruim'] >= RECALL_RUIM_MINIMO, (
        f"Recall da classe 'ruim' {metricas['recall_ruim']:.3f} abaixo do mínimo de {RECALL_RUIM_MINIMO}"
    )