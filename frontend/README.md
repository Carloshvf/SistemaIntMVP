# Front-end — Classificador de Vinhos

Interface web do MVP de Qualidade de Software, Segurança e Sistemas Inteligentes. Permite informar as características
físico-químicas de um vinho, envia os dados para a API de classificação e exibe o
resultado da predição, **bom** (nota ≥ 6) ou **ruim** (nota < 6), em uma tabela.

## Tecnologias

- HTML5
- CSS3
- JavaScript (sem frameworks), usando `fetch` para comunicação com a API

## Estrutura

```
frontend/
├── index.html    # estrutura da página: formulário e tabela de predições
├── styles.css    # estilos e layout responsivo
└── scripts.js    # leitura do formulário, chamada à API e preenchimento da tabela
```

## Como executar

O front-end depende da API estar em execução (veja o README do back-end).

**Opção 1 (recomendada):** com o back-end rodando, acesse `http://127.0.0.1:5000`.
A própria API serve o front-end e redireciona para a página inicial.

**Opção 2:** com o back-end rodando, abra o arquivo `index.html` diretamente no navegador.

## Funcionalidades

- Formulário com os 11 atributos físico-químicos, o tipo do vinho (tinto ou branco)
  e um campo de identificação (ex.: "Lote 01"), usado apenas para identificar a linha
  na tabela e **não enviado** ao modelo.
- Envio dos dados para a rota `POST /predicao` da API.
- Exibição de cada predição como uma nova linha na tabela, com destaque colorido
  para o resultado (verde para bom, vermelho para ruim).
- Mensagens de erro para dados inválidos ou falhas de comunicação com a API.

> As predições são exibidas apenas durante a sessão: ao recarregar a página, a tabela
> é reiniciada, pois o histórico não é armazenado em banco de dados.

## Validação e segurança

- **Validação no navegador:** todos os campos são obrigatórios e os campos numéricos
  aceitam apenas valores dentro das mesmas faixas definidas na API, dando retorno
  imediato ao usuário.
- **Validação no servidor:** a API valida os dados novamente, pois pode ser chamada
  diretamente, sem passar pela interface.
