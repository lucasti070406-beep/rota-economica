import csv
import sqlite3
import unicodedata
import re
from pathlib import Path

PASTA = Path(__file__).resolve().parent
BANCO = PASTA / 'precos.db'


def normalizar(texto):
    texto = unicodedata.normalize('NFD', texto.lower())
    return ''.join(letra for letra in texto if not unicodedata.combining(letra))


def iniciar():
    with sqlite3.connect(BANCO) as conexao:
        conexao.execute('''CREATE TABLE IF NOT EXISTS precos (
            posto TEXT, cidade TEXT, combustivel TEXT, preco REAL,
            PRIMARY KEY (posto, cidade, combustivel))''')
        with open(PASTA / 'dados' / 'precos.csv', encoding='utf-8-sig') as arquivo:
            for linha in csv.DictReader(arquivo, delimiter=';'):
                conexao.execute('INSERT OR IGNORE INTO precos VALUES (?, ?, ?, ?)',
                    (linha['posto'], linha['cidade'], linha['combustivel'],
                     float(linha['preco'].replace(',', '.'))))


def consultar(pergunta):
    texto = normalizar(pergunta.strip())
    if not texto:
        raise ValueError('Escreva uma pergunta primeiro.')
    with sqlite3.connect(BANCO) as conexao:
        cidades = [linha[0] for linha in conexao.execute('SELECT DISTINCT cidade FROM precos')]
        combustiveis = [linha[0] for linha in conexao.execute('SELECT DISTINCT combustivel FROM precos')]
        cidades = [c for c in cidades if re.search(r'\b' + re.escape(normalizar(c)) + r'\b', texto)]
        combustiveis = [c for c in combustiveis if re.search(r'\b' + re.escape(normalizar(c)) + r'\b', texto)]
        if re.search(r'\balcool\b', texto) and 'Etanol' not in combustiveis:
            combustiveis.append('Etanol')
        if not cidades and re.search(r'\b(em|de|no|na)\s+(?!gasolina\b|etanol\b|diesel\b|alcool\b|todos\b|todas\b|cada\b|postos?\b|combustiveis\b|precos?\b|geral\b)[a-z]+', texto):
            raise ValueError('Cidade não reconhecida. Consulte Fortaleza, Caucaia ou Maracanaú.')
        filtros, valores = [], []
        for coluna, itens in [('cidade', cidades), ('combustivel', combustiveis)]:
            if itens:
                filtros.append(coluna + ' IN (' + ', '.join('?' for _ in itens) + ')')
                valores.extend(itens)
        where = ' WHERE ' + ' AND '.join(filtros) if filtros else ''
        if 'media' in texto or 'medio' in texto:
            sql = 'SELECT cidade, combustivel, ROUND(AVG(preco), 2) AS media FROM precos' + where + ' GROUP BY cidade, combustivel ORDER BY cidade, combustivel'
        elif any(p in texto for p in ['barat', 'menor', 'economico']):
            sql = 'SELECT posto, cidade, combustivel, preco FROM precos' + where + ' ORDER BY preco ASC, posto LIMIT 10'
        elif any(p in texto for p in ['caro', 'maior']):
            sql = 'SELECT posto, cidade, combustivel, preco FROM precos' + where + ' ORDER BY preco DESC, posto LIMIT 10'
        elif any(p in texto for p in ['listar', 'mostr', 'preco', 'compar', 'posto', 'quanto custa']) or cidades or combustiveis:
            sql = 'SELECT posto, cidade, combustivel, preco FROM precos' + where + ' ORDER BY combustivel, preco, posto LIMIT 50'
        else:
            raise ValueError('Não entendi. Tente perguntar pelo preço médio ou pelo combustível mais barato.')
        cursor = conexao.execute(sql, valores)
        return {'colunas': [c[0] for c in cursor.description], 'linhas': cursor.fetchall(), 'sql': sql, 'parametros': valores}


def calcular_viagem(distancia, consumo, preco):
    import math
    if not all(math.isfinite(v) and v > 0 for v in [distancia, consumo, preco]):
        raise ValueError('Informe valores positivos e válidos.')
    litros = distancia / consumo
    return {'litros': round(litros, 2), 'total': round(litros * preco, 2)}
