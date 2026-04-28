"""
Demo: envio e recebimento com formato JSON

Formato: {"op": "*", "a": 7, "b": 3}

Compare com demo_string.py para ver as diferencas de serializacao.
Ambos funcionam — a escolha depende do quanto voce precisa de estrutura.
"""

import socket
import threading
import time
import json

HOST = 'localhost'
PORT = 5051


def servidor():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORT))
    srv.listen(1)
    print("[Servidor] aguardando conexao...\n")
    conn, _ = srv.accept()

    dados = conn.recv(1024)

    print(f"[Servidor] bytes recebidos      : {dados}")
    print(f"[Servidor] string decodificada  : {dados.decode('utf-8')}")

    obj = json.loads(dados.decode('utf-8'))
    print(f"[Servidor] dicionario Python     : {obj}")

    a  = obj['a']
    op = obj['op']
    b  = obj['b']

    ops = {'+': a + b, '-': a - b, '*': a * b, '/': a / b}
    resultado = ops[op]
    print(f"[Servidor] resultado calculado  : {resultado}")

    resposta_obj = {"resultado": resultado, "expressao": f"{a} {op} {b}"}
    resposta = json.dumps(resposta_obj).encode('utf-8')
    print(f"[Servidor] bytes enviados        : {resposta}\n")
    conn.send(resposta)
    conn.close()
    srv.close()


def cliente():
    time.sleep(0.3)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))

    pedido = {"op": "*", "a": 7, "b": 3}
    print(f"[Cliente]  dicionario a enviar   : {pedido}")
    dados = json.dumps(pedido).encode('utf-8')
    print(f"[Cliente]  bytes enviados         : {dados}")
    sock.send(dados)

    resposta = sock.recv(1024)
    print(f"[Cliente]  bytes recebidos        : {resposta}")
    obj = json.loads(resposta.decode('utf-8'))
    print(f"[Cliente]  resposta decodificada  : {obj}")
    print(f"[Cliente]  resultado              : {obj['resultado']}")
    sock.close()


t = threading.Thread(target=servidor, daemon=True)
t.start()
cliente()
t.join(timeout=2)
