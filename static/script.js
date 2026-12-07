const pergunta = document.querySelector('#pergunta');
const tabela = document.querySelector('#resultado');
const mensagem = document.querySelector('#mensagem');
const detalhes = document.querySelector('#detalhes');
const moeda = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' });

async function buscar(url, parametros) {
    const resposta = await fetch(url + '?' + new URLSearchParams(parametros));
    const dados = await resposta.json();
    if (!resposta.ok) throw new Error(dados.erro);
    return dados;
}

async function consultar() {
    tabela.hidden = true;
    detalhes.hidden = true;
    mensagem.textContent = 'Buscando...';
    try {
        const dados = await buscar('/consulta', { pergunta: pergunta.value });
        tabela.querySelector('thead').replaceChildren();
        tabela.querySelector('tbody').replaceChildren();
        const cabecalho = tabela.querySelector('thead').insertRow();
        dados.colunas.forEach(nome => {
            const th = document.createElement('th');
            th.textContent = nome;
            cabecalho.appendChild(th);
        });
        dados.linhas.forEach(linha => {
            const tr = tabela.querySelector('tbody').insertRow();
            linha.forEach((valor, i) => {
                tr.insertCell().textContent = ['preco', 'media'].includes(dados.colunas[i]) ? moeda.format(valor) : valor;
            });
        });
        mensagem.textContent = dados.linhas.length ? dados.linhas.length + ' resultado(s) de demonstração.' : 'Nenhum resultado.';
        tabela.hidden = !dados.linhas.length;
        document.querySelector('#sql').textContent = dados.sql + '\nParâmetros: ' + JSON.stringify(dados.parametros);
        detalhes.hidden = false;
    } catch (erro) {
        mensagem.textContent = erro.message;
    }
}

document.querySelector('#consulta').addEventListener('submit', evento => {
    evento.preventDefault();
    consultar();
});
document.querySelectorAll('.exemplo').forEach(botao => {
    botao.addEventListener('click', () => { pergunta.value = botao.textContent; consultar(); });
});
document.querySelector('#viagem').addEventListener('submit', async evento => {
    evento.preventDefault();
    const gasto = document.querySelector('#gasto');
    try {
        const dados = await buscar('/viagem', {
            distancia: document.querySelector('#distancia').value,
            consumo: document.querySelector('#consumo').value,
            preco: document.querySelector('#preco').value
        });
        gasto.textContent = 'Você vai precisar de aproximadamente ' + dados.litros.toLocaleString('pt-BR') + ' L. Total: ' + moeda.format(dados.total);
    } catch (erro) { gasto.textContent = erro.message; }
});
