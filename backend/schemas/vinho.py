from pydantic import BaseModel, Field

MAPA_COLUNAS = {
    'fixed_acidity': 'fixed acidity',
    'volatile_acidity': 'volatile acidity',
    'citric_acid': 'citric acid',
    'residual_sugar': 'residual sugar',
    'chlorides': 'chlorides',
    'free_sulfur_dioxide': 'free sulfur dioxide',
    'total_sulfur_dioxide': 'total sulfur dioxide',
    'density': 'density',
    'ph': 'pH',
    'sulphates': 'sulphates',
    'alcohol': 'alcohol',
    'tipo': 'tipo',
}

class VinhoSchema(BaseModel):
    """Características físico-químicas de um vinho a ser classificado."""

    fixed_acidity: float = Field(..., ge=0, le=20, description='Acidez fixa (g/dm³)', examples=[7.4])
    volatile_acidity: float = Field(..., ge=0, le=2, description='Acidez volátil (g/dm³)', examples=[0.70])
    citric_acid: float = Field(..., ge=0, le=2, description='Ácido cítrico (g/dm³)', examples=[0.0])
    residual_sugar: float = Field(..., ge=0, le=100, description='Açúcar residual (g/dm³)', examples=[1.9])
    chlorides: float = Field(..., ge=0, le=1, description='Cloretos (g/dm³)', examples=[0.076])
    free_sulfur_dioxide: float = Field(..., ge=0, le=300, description='Dióxido de enxofre livre (mg/dm³)', examples=[11.0])
    total_sulfur_dioxide: float = Field(..., ge=0, le=500, description='Dióxido de enxofre total (mg/dm³)', examples=[34.0])
    density: float = Field(..., ge=0.98, le=1.05, description='Densidade (g/cm³)', examples=[0.9978])
    ph: float = Field(..., ge=2.5, le=4.5, description='pH', examples=[3.51])
    sulphates: float = Field(..., ge=0, le=2.5, description='Sulfatos (g/dm³)', examples=[0.56])
    alcohol: float = Field(..., ge=5, le=20, description='Teor alcoólico (% vol.)', examples=[9.4])
    tipo: int = Field(..., ge=0, le=1, description='Tipo do vinho: 0 = tinto, 1 = branco', examples=[0])

    def para_atributos_modelo(self) -> dict:
        """Converte os campos da API para os nomes de colunas usados no treino do modelo."""
        dados = self.model_dump()
        return {coluna: dados[campo] for campo, coluna in MAPA_COLUNAS.items()}

class PredicaoSchema(BaseModel):
    """Resultado da classificação de um vinho."""

    classe: int = Field(..., description='Classe prevista: 0 = ruim, 1 = bom', examples=[0])
    rotulo: str = Field(..., description='Rótulo da classe prevista', examples=['ruim'])


class ErroSchema(BaseModel):
    """Mensagem de erro retornada pela API."""

    mensagem: str = Field(..., examples=['Erro ao processar a predição.'])