import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from banco import iniciar, consultar, calcular_viagem

PASTA = Path(__file__).resolve().parent


class Servidor(BaseHTTPRequestHandler):
    def responder(self, conteudo, tipo, status=200):
        self.send_response(status)
        self.send_header('Content-Type', tipo)
        self.send_header('Content-Length', str(len(conteudo)))
        self.end_headers()
        self.wfile.write(conteudo)

    def json(self, dados, status=200):
        self.responder(json.dumps(dados, ensure_ascii=False).encode('utf-8'),
                       'application/json; charset=utf-8', status)

    def do_GET(self):
        url = urlparse(self.path)
        arquivos = {
            '/': ('templates/index.html', 'text/html'),
            '/style.css': ('static/style.css', 'text/css'),
            '/script.js': ('static/script.js', 'text/javascript')
        }
        if url.path in arquivos:
            caminho, tipo = arquivos[url.path]
            self.responder((PASTA / caminho).read_bytes(), tipo + '; charset=utf-8')
            return
        dados = parse_qs(url.query)
        try:
            if url.path == '/consulta':
                pergunta = dados.get('pergunta', [''])[0]
                self.json(consultar(pergunta))
            elif url.path == '/viagem':
                self.json(calcular_viagem(float(dados['distancia'][0]),
                    float(dados['consumo'][0]), float(dados['preco'][0])))
            else:
                self.json({'erro': 'Página não encontrada.'}, 404)
        except (ValueError, KeyError, OverflowError) as erro:
            mensagem = str(erro) if isinstance(erro, ValueError) else 'Preencha todos os valores.'
            self.json({'erro': mensagem}, 400)


if __name__ == '__main__':
    iniciar()
    print('Rota Econômica: http://127.0.0.1:8000')
    servidor = ThreadingHTTPServer(('127.0.0.1', 8000), Servidor)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        servidor.server_close()
