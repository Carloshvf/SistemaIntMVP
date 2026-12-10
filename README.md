# Classificador de Qualidade de Vinhos — MVP de Sistemas Inteligentes

MVP desenvolvido para a pós-graduação em Engenharia de Software (PUC-Rio), na sprint de
Qualidade de Software, Segurança e Sistemas Inteligentes.

O projeto treina um modelo de machine learning para classificar vinhos como **bom**
(nota ≥ 6) ou **ruim** (nota < 6) a partir de suas características físico-químicas, e
disponibiliza esse modelo em uma aplicação full stack.

## Problema e dataset

Foi utilizado o dataset [Wine Quality](https://archive.ics.uci.edu/dataset/186/wine+quality)
da UCI, com amostras de vinho verde português tinto (1.599) e branco (4.898). Os dois
arquivos foram unidos com uma coluna indicando o tipo do vinho, e a nota de qualidade
foi convertida em uma classe binária.

Um cenário de uso seria uma vinícola usando o modelo como triagem de qualidade antes da
avaliação sensorial feita por especialistas.

## Entregáveis

| Item                                   | Local                                                                                                                                                   |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Notebook do modelo (Colab)             | [`notebook/`](notebook/) · [Abrir no Colab](https://colab.research.google.com/github/Carloshvf/SistemaIntMVP/blob/main/notebook/Wine_Quality_MVP.ipynb) |
| Back-end (API Flask + teste do modelo) | [`backend/`](backend/)                                                                                                                                  |
| Front-end (HTML, CSS e JavaScript)     | [`frontend/`](frontend/)                                                                                                                                |
| Vídeo de apresentação                  | [Assistir no Loom](https://www.loom.com/share/00417eb0b65d4d1e801d224cf726c290)                                                                         |

## Estrutura do repositório

```
SistemaIntMVP/
├── data/        # arquivos CSV originais do dataset (lidos pelo notebook via URL)
├── notebook/    # notebook de criação do modelo
├── backend/     # API que carrega o modelo e realiza as predições
└── frontend/    # interface web para entrada de dados e exibição dos resultados
```

## Modelo

Foram comparados KNN, Árvore de Classificação, Naive Bayes e SVM, com dados originais,
normalizados e padronizados, usando validação cruzada estratificada e otimização de
hiperparâmetros com GridSearchCV.

|                                 | Resultado                                 |
| ------------------------------- | ----------------------------------------- |
| Modelo escolhido                | SVM com padronização (`C=1`, `gamma=0.1`) |
| Acurácia (validação cruzada)    | 0,767                                     |
| Acurácia (conjunto de teste)    | 0,751                                     |
| Recall da classe "ruim" (teste) | 0,61                                      |

A análise completa, incluindo os pontos de atenção, está no notebook.

## Como executar

Pré-requisito: **Python 3.12**.

```bash
git clone https://github.com/Carloshvf/SistemaIntMVP.git
cd SistemaIntMVP/backend
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
python app.py
```

Com o servidor rodando:

- Aplicação: `http://127.0.0.1:5000`
- Documentação da API (Swagger): `http://127.0.0.1:5000/docs`

Para executar os testes (dentro de `backend`):

```bash
pytest -v
```

Mais detalhes nos READMEs do [back-end](backend/README.md) e do [front-end](frontend/README.md).

## Segurança

A reflexão sobre a aplicação de boas práticas de desenvolvimento seguro ao problema
(anonimização e pseudonimização de dados, integridade do modelo, validação de entrada
e proteção contra XSS) está na seção final do notebook.

## Autor

Carlos Humberto Valente Fernandes — [github.com/Carloshvf](https://github.com/Carloshvf)
