from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from model.modelo import Modelo
from schemas.vinho import ErroSchema, PredicaoSchema, VinhoSchema

info = Info(
    title='API de Classificação de Vinhos',
    version='1.0.0',
    description='Classifica vinhos como bons ou ruins a partir de características físico-químicas.',
)
app = OpenAPI(
    __name__,
    info=info,
    static_folder='../frontend',
    static_url_path='/front',
)
CORS(app)

documentacao_tag = Tag(name='Documentação', description='Redirecionamento para o front-end e para a documentação da API.')
predicao_tag = Tag(name='Predição', description='Classificação da qualidade de vinhos.')

modelo = Modelo()

@app.get('/', tags=[documentacao_tag])
def home():
    """Redireciona para a página inicial do front-end."""
    return redirect('/front/index.html')


@app.get('/docs', tags=[documentacao_tag])
def docs():
    """Redireciona para a página de documentação da API."""
    return redirect('/openapi')

@app.post(
    '/predicao',
    tags=[predicao_tag],
    responses={200: PredicaoSchema, 500: ErroSchema},
)
def prever(body: VinhoSchema):
    """Classifica um vinho como bom ou ruim a partir de suas características."""
    try:
        resultado = modelo.prever_vinho(body.para_atributos_modelo())
        return PredicaoSchema(**resultado).model_dump(), 200
    except Exception:
        app.logger.exception('Erro ao realizar a predição')
        return ErroSchema(mensagem='Erro ao processar a predição.').model_dump(), 500

if __name__ == '__main__':
    app.run(debug=True)