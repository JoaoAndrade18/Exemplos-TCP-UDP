import socket

HOST = 'localhost'
PORT = 5000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))
print(f"Conectado ao servidor {HOST}:{PORT}")

while True:
    texto = input("Mensagem (ou 'sair'): ")
    if texto.lower() == 'sair':
        break
    cliente.send(texto.encode('utf-8'))
    resposta = cliente.recv(1024)
    print(f"Resposta: {resposta.decode('utf-8')}")

cliente.close()
