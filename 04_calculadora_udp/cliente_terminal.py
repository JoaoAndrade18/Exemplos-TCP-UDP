import socket

HOST = 'localhost'
PORT = 6001
TIMEOUT = 3

def enviar(expressao):
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(TIMEOUT)
    sock.sendto(expressao.encode('utf-8'), (HOST, PORT))
    dados, _ = sock.recvfrom(1024)
    sock.close()
    return dados.decode('utf-8')

print("Calculadora UDP - Terminal")
print(f"Servidor: {HOST}:{PORT}")
print("Formato: numero operador numero  (ex: 10 / 3)")
print("Digite 'sair' para encerrar.\n")

while True:
    expressao = input(">>> ")
    if expressao.lower() == 'sair':
        break
    if not expressao.strip():
        continue
    try:
        resultado = enviar(expressao)
        print(f"    {resultado}")
    except socket.timeout:
        print(f"    Timeout: servidor nao respondeu em {TIMEOUT}s.")
        print("    (com UDP nao ha garantia de entrega nem confirmacao de recebimento)")
    except Exception as e:
        print(f"    Erro: {e}")
