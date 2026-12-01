from sklearn.metrics import accuracy_score, f1_score, recall_score

CLASSE_RUIM = 0


def calcular_metricas(y_real, y_previsto) -> dict:
    """Calcula as métricas usadas como requisito de desempenho do modelo."""
    return {
        'acuracia': accuracy_score(y_real, y_previsto),
        'f1_macro': f1_score(y_real, y_previsto, average='macro'),
        'recall_ruim': recall_score(y_real, y_previsto, pos_label=CLASSE_RUIM),
    }