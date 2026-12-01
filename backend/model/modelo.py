import pickle
from pathlib import Path

import pandas as pd

COLUNAS_ATRIBUTOS = [
    'fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar',
    'chlorides', 'free sulfur dioxide', 'total sulfur dioxide', 'density',
    'pH', 'sulphates', 'alcohol', 'tipo',
]

CAMINHO_MODELO_PADRAO = (
    Path(__file__).resolve().parent.parent / 'ml_model' / 'modelo_vinho_svm.pkl'
)

ROTULOS = {0: 'ruim', 1: 'bom'}

class Modelo:
    """Carrega o pipeline treinado e realiza predições de qualidade de vinho."""

    def __init__(self, caminho=CAMINHO_MODELO_PADRAO):
        self._pipeline = self._carregar(caminho)

    @staticmethod
    def _carregar(caminho):
        with open(caminho, 'rb') as arquivo:
            return pickle.load(arquivo)

    def prever(self, dados: pd.DataFrame):
        """Prevê as classes (0 = ruim, 1 = bom) de um DataFrame com vários vinhos."""
        return self._pipeline.predict(dados[COLUNAS_ATRIBUTOS])

    def prever_vinho(self, atributos: dict) -> dict:
        """Prevê a classe de um único vinho a partir de um dicionário de atributos."""
        dados = pd.DataFrame([atributos], columns=COLUNAS_ATRIBUTOS)
        classe = int(self.prever(dados)[0])
        return {'classe': classe, 'rotulo': ROTULOS[classe]}