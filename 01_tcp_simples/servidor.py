import socket

HOST = 'localhost'
PORT = 5000

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind((HOST, PORT))
servidor.listen(1)

print(f"Aguardando conexão em {HOST}:{PORT} ...")

conn, endereco = servidor.accept()
print(f"Cliente conectado: {endereco}")

while True:
    dados = conn.recv(1024)
    if not dados:
        break
    mensagem = dados.decode('utf-8')
    print(f"Recebido: {mensagem!r}")
    resposta = f"Servidor recebeu: {mensagem}"
    conn.send(resposta.encode('utf-8'))

print("Conexão encerrada.")
conn.close()
servidor.close()
