import socket

HOST = 'localhost'
PORT = 6000

def enviar(expressao):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))
    sock.send(expressao.encode('utf-8'))
    resposta = sock.recv(1024).decode('utf-8')
    sock.close()
    return resposta

print("Calculadora TCP - Terminal")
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
    except ConnectionRefusedError:
        print("    Servidor nao disponivel. Verifique se servidor.py esta rodando.")
    except Exception as e:
        print(f"    Erro: {e}")
