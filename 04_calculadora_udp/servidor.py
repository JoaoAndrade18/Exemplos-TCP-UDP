import socket

HOST = 'localhost'
PORT = 6001

def calcular(expressao):
    partes = expressao.strip().split()
    if len(partes) != 3:
        return "ERRO: formato esperado e 'numero operador numero'  ex: 1 + 2"

    try:
        a = float(partes[0])
        op = partes[1]
        b = float(partes[2])
    except ValueError:
        return f"ERRO: valor invalido em '{partes[0]}' ou '{partes[2]}'"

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
        return f"ERRO: operador '{op}' desconhecido"

    if resultado == int(resultado):
        return str(int(resultado))
    return str(round(resultado, 6))

servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
servidor.bind((HOST, PORT))
print(f"Calculadora UDP em {HOST}:{PORT}")
print("Formato aceito: 'numero operador numero'  (ex: 3 * 7)")
print("UDP nao e orientado a conexao - cada datagrama e independente.\n")

while True:
    dados, endereco = servidor.recvfrom(1024)
    expressao = dados.decode('utf-8')
    print(f"[{endereco}] recebeu: {expressao!r}")
    resposta = calcular(expressao)
    print(f"[{endereco}] resposta: {resposta!r}")
    servidor.sendto(resposta.encode('utf-8'), endereco)
