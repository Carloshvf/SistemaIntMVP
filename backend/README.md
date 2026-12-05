# API de Classificação de Vinhos

Back-end do MVP de Qualidade de Software, Segurança e Sistemas Inteligentes. A API carrega um modelo de machine learning
(SVM com padronização, treinado no notebook do projeto) e classifica vinhos como
**bom** (nota ≥ 6) ou **ruim** (nota < 6) a partir de suas características físico-químicas.

## Tecnologias

- Python 3.12
- Flask + flask-openapi3 + flask-openapi3-swagger (documentação Swagger e validação com Pydantic)
- scikit-learn 1.6.1 / NumPy 2.4.6 (mesmas versões do ambiente de treino no Colab)
- PyTest

> As versões do scikit-learn e do NumPy devem ser exatamente as do `requirements.txt`,
> pois o arquivo do modelo (`.pkl`) depende delas para ser carregado corretamente.

## Estrutura

```
backend/
├── app.py              # aplicação Flask, rotas e servidor do front-end
├── pytest.ini          # configuração do PyTest
├── model/
│   ├── modelo.py       # carga do modelo e predição
│   └── avaliador.py    # cálculo das métricas de desempenho
├── schemas/
│   └── vinho.py        # schemas de entrada, saída e erro
├── ml_model/           # arquivo do modelo treinado (.pkl)
└── tests/
    ├── dados/          # conjunto de teste exportado do notebook
    ├── test_modelo.py  # teste de desempenho do modelo
    └── test_api.py     # testes das rotas da API
```

## Instalação

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
```

## Execução

```bash
python app.py
```

| Endereço                     | Conteúdo                      |
| ---------------------------- | ----------------------------- |
| `http://127.0.0.1:5000`      | Front-end da aplicação        |
| `http://127.0.0.1:5000/docs` | Documentação da API (Swagger) |

## Rota de predição

`POST /predicao`, com corpo JSON:

```json
{
  "fixed_acidity": 7.4,
  "volatile_acidity": 0.7,
  "citric_acid": 0.0,
  "residual_sugar": 1.9,
  "chlorides": 0.076,
  "free_sulfur_dioxide": 11.0,
  "total_sulfur_dioxide": 34.0,
  "density": 0.9978,
  "ph": 3.51,
  "sulphates": 0.56,
  "alcohol": 9.4,
  "tipo": 0
}
```

Resposta:

```json
{ "classe": 0, "rotulo": "ruim" }
```

## Testes

Para executar todos os testes:

```bash
pytest -v
```

### Teste de desempenho do modelo (`test_modelo.py`)

Avalia o modelo no conjunto de teste (dados não usados no treino) e exige:

| Métrica                 | Mínimo | Obtido |
| ----------------------- | ------ | ------ |
| Acurácia                | 0,72   | 0,751  |
| F1 macro                | 0,70   | 0,73   |
| Recall da classe "ruim" | 0,55   | 0,61   |

Caso o arquivo do modelo seja substituído por uma nova versão, o teste deve ser executado
antes da implantação. Se qualquer métrica ficar abaixo do mínimo, o teste falha e o novo
modelo não deve ser implantado.

### Testes da API (`test_api.py`)

Verificam o comportamento das rotas, sem necessidade de iniciar o servidor:

- redirecionamento de `/` para o front-end e de `/docs` para a documentação;
- predição com dados válidos retorna status 200, com classe e rótulo coerentes;
- predição com valor fora da faixa ou com campo ausente retorna status 422.

Para executar apenas um dos arquivos: `pytest -v tests/test_modelo.py`
