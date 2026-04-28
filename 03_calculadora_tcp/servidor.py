import socket
import threading

HOST = 'localhost'
PORT = 6000

def calcular(expressao):
    partes = expressao.strip().split()
    if len(partes) != 3:
        return "ERRO: formato esperado e 'numero operador numero'  ex: 1 + 2"

    try:
        a = float(partes[0])
        op = partes[1]
        b = float(partes[2])
    except ValueError:
        return f"ERRO: nao foi possivel converter '{partes[0]}' ou '{partes[2]}' para numero"

    if op == '+':
        resultado = a + b
    elif op == '-':
        resultado = a - b
    elif op == '*':
        resultado = a * b
    elif op == '/':
        if b == 0:
            return "ERRO: divisao por zero"
        resultado = a / b
    else:
        return f"ERRO: operador '{op}' nao suportado"

    if resultado == int(resultado):
        return str(int(resultado))
    return str(round(resultado, 6))

def atender(conn, endereco):
    print(f"[+] {endereco} conectou")
    try:
        while True:
            dados = conn.recv(1024)
            if not dados:
                break
            expressao = dados.decode('utf-8')
            print(f"[{endereco}] expressao: {expressao!r}")
            resposta = calcular(expressao)
            print(f"[{endereco}] resposta:  {resposta!r}")
            conn.send(resposta.encode('utf-8'))
    finally:
        conn.close()
        print(f"[-] {endereco} desconectou")

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind((HOST, PORT))
servidor.listen(5)
print(f"Calculadora TCP em {HOST}:{PORT}")
print("Formato aceito: 'numero operador numero'  (ex: 3 * 7)")

while True:
    conn, endereco = servidor.accept()
    t = threading.Thread(target=atender, args=(conn, endereco), daemon=True)
    t.start()
