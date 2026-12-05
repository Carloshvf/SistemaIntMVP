const URL_PREDICAO = "http://127.0.0.1:5000/predicao";

const CAMPOS_NUMERICOS = [
  "fixed_acidity",
  "volatile_acidity",
  "citric_acid",
  "residual_sugar",
  "chlorides",
  "free_sulfur_dioxide",
  "total_sulfur_dioxide",
  "density",
  "ph",
  "sulphates",
  "alcohol",
];

const NOMES_TIPO = { 0: "Tinto", 1: "Branco" };

const montarDadosVinho = () => {
  const dados = {};
  CAMPOS_NUMERICOS.forEach((campo) => {
    dados[campo] = parseFloat(document.getElementById(campo).value);
  });
  dados.tipo = parseInt(document.getElementById("tipo").value, 10);
  return dados;
};

const enviarPredicao = async (dados) => {
  const resposta = await fetch(URL_PREDICAO, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(dados),
  });

  if (resposta.status === 422) {
    throw new Error(
      "Dados inválidos: verifique se todos os valores estão dentro das faixas aceitas.",
    );
  }
  if (!resposta.ok) {
    throw new Error("Não foi possível realizar a predição. Tente novamente.");
  }
  return resposta.json();
};

const criarCelula = (linha, texto) => {
  const celula = linha.insertCell();
  celula.textContent = texto;
  return celula;
};

const inserirLinhaTabela = (identificacao, dados, resultado) => {
  const corpoTabela = document.querySelector("#tabela-predicoes tbody");
  const linha = corpoTabela.insertRow(0);

  criarCelula(linha, identificacao);
  criarCelula(linha, NOMES_TIPO[dados.tipo]);
  CAMPOS_NUMERICOS.forEach((campo) => criarCelula(linha, dados[campo]));

  const celulaResultado = linha.insertCell();
  const selo = document.createElement("span");
  selo.textContent = resultado.rotulo === "bom" ? "Bom" : "Ruim";
  selo.className = `resultado resultado-${resultado.rotulo}`;
  celulaResultado.appendChild(selo);
};

const mostrarMensagem = (texto) => {
  const mensagem = document.getElementById("mensagem");
  mensagem.textContent = texto;
  mensagem.hidden = false;
};

const esconderMensagem = () => {
  document.getElementById("mensagem").hidden = true;
};

document
  .getElementById("form-vinho")
  .addEventListener("submit", async (evento) => {
    evento.preventDefault();
    esconderMensagem();

    const botao = evento.target.querySelector("button");
    const campoIdentificacao = document.getElementById("identificacao");
    const dados = montarDadosVinho();

    botao.disabled = true;
    try {
      const resultado = await enviarPredicao(dados);
      inserirLinhaTabela(campoIdentificacao.value.trim(), dados, resultado);
      campoIdentificacao.value = "";
      campoIdentificacao.focus();
    } catch (erro) {
      mostrarMensagem(erro.message);
    } finally {
      botao.disabled = false;
    }
  });
