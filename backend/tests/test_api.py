import pytest

from app import app


@pytest.fixture
def client():
    """Cria um cliente de teste que simula requisições HTTP à aplicação."""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture
def vinho_valido():
    """Dados de um vinho com todos os campos dentro das faixas aceitas."""
    return {
        'fixed_acidity': 7.4, 'volatile_acidity': 0.70, 'citric_acid': 0.0,
        'residual_sugar': 1.9, 'chlorides': 0.076, 'free_sulfur_dioxide': 11.0,
        'total_sulfur_dioxide': 34.0, 'density': 0.9978, 'ph': 3.51,
        'sulphates': 0.56, 'alcohol': 9.4, 'tipo': 0,
    }

def test_home_redireciona_para_front(client):
    resposta = client.get('/')
    assert resposta.status_code == 302
    assert '/front/index.html' in resposta.location


def test_docs_redireciona_para_openapi(client):
    resposta = client.get('/docs')
    assert resposta.status_code == 302
    assert '/openapi' in resposta.location

def test_predicao_valida_retorna_classe_e_rotulo(client, vinho_valido):
    resposta = client.post('/predicao', json=vinho_valido)
    dados = resposta.get_json()

    assert resposta.status_code == 200
    assert dados['classe'] in (0, 1)
    assert dados['rotulo'] == ('bom' if dados['classe'] == 1 else 'ruim')


def test_predicao_com_valor_fora_da_faixa_retorna_422(client, vinho_valido):
    vinho_valido['ph'] = 10
    resposta = client.post('/predicao', json=vinho_valido)
    assert resposta.status_code == 422


def test_predicao_com_campo_ausente_retorna_422(client, vinho_valido):
    del vinho_valido['alcohol']
    resposta = client.post('/predicao', json=vinho_valido)
    assert resposta.status_code == 422