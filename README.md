# Rota Econômica

Projeto de estudo para praticar Python, SQL e desenvolvimento web. A ideia é pesquisar preços de combustíveis escrevendo perguntas simples em português e calcular o gasto de uma viagem.

## Como rodar

Precisa ter Python 3.10 ou superior instalado. Abra o terminal na pasta do projeto:

```bash
python app.py
```

No Windows, se `python` não funcionar, tente `py app.py`. Acesse http://127.0.0.1:8000 no navegador. Para parar, pressione Ctrl+C.

Não precisa instalar bibliotecas. O servidor é apenas para uso local e estudo.

## Exemplos de perguntas

- Gasolina mais barata em Fortaleza
- Preço médio do etanol em Caucaia
- Comparar gasolina e etanol em Maracanaú
- Diesel mais caro
- Listar todos os postos

O sistema reconhece palavras-chave e monta consultas SQL parametrizadas. Não usa um modelo de IA e não interpreta qualquer pergunta. A busca por mais barato ou mais caro mostra até 10 registros ordenados; a listagem mostra até 50.

## Dados

Os nomes de postos e valores são inventados para demonstração. O arquivo `dados/precos.csv` é carregado no SQLite na primeira execução. Para trocar os dados, pare o servidor, edite o CSV (mantendo os cabeçalhos e separador `;`), apague o banco gerado `precos.db` e rode novamente. Não há integração com a ANP nem atualização automática. Dados oficiais podem ser encontrados em https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos .

## Arquivos

- `app.py`: servidor local e rotas.
- `banco.py`: banco, regras de busca e cálculo da viagem.
- `templates/index.html`: página principal.
- `static/`: estilos e JavaScript.
- `dados/precos.csv`: dados de exemplo.
- `test_banco.py`: testes básicos (`python -m unittest -v`).

## Referência

Inspirado na ideia de consultar preços de combustíveis em português do [tanque-cheio](https://github.com/belasoaress/tanque-cheio), de belasoaress. Esta versão é uma implementação independente e simplificada, baseada em regras, sem reproduzir o treinamento de modelos do projeto original.
