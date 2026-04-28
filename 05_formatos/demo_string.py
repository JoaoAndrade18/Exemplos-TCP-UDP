"""
Demo: envio e recebimento com formato de string simples

Formato: "numero operador numero"
Exemplo: "7 * 3"

Execute este arquivo e veja passo a passo o que cada lado envia e recebe.
"""

import socket
import threading
import time

HOST = 'localhost'
PORT = 5050


def servidor():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORT))
    srv.listen(1)
    print("[Servidor] aguardando conexao...\n")
    conn, _ = srv.accept()

    dados = conn.recv(1024)

    print(f"[Servidor] bytes recebidos     : {dados}")
    print(f"[Servidor] string decodificada : {dados.decode('utf-8')!r}")

    partes = dados.decode('utf-8').strip().split()
    print(f"[Servidor] partes apos split() : {partes}")

    a  = float(partes[0])
    op = partes[1]
    b  = float(partes[2])

    ops = {'+': a + b, '-': a - b, '*': a * b, '/': a / b}
    resultado = ops[op]
    print(f"[Servidor] resultado calculado : {resultado}")

    resposta = str(int(resultado) if resultado == int(resultado) else round(resultado, 6))
    dados_resposta = resposta.encode('utf-8')
    print(f"[Servidor] bytes enviados       : {dados_resposta}\n")
    conn.send(dados_resposta)
    conn.close()
    srv.close()


def cliente():
    time.sleep(0.3)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))

    expressao = "7 * 3"
    print(f"[Cliente]  expressao a enviar   : {expressao!r}")
    dados = expressao.encode('utf-8')
    print(f"[Cliente]  bytes enviados        : {dados}")
    sock.send(dados)

    resposta = sock.recv(1024)
    print(f"[Cliente]  bytes recebidos       : {resposta}")
    print(f"[Cliente]  resultado             : {resposta.decode('utf-8')}")
    sock.close()


t = threading.Thread(target=servidor, daemon=True)
t.start()
cliente()
t.join(timeout=2)
