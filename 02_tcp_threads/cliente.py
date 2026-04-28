import socket

HOST = 'localhost'
PORT = 5001

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))
print(f"Conectado em {HOST}:{PORT}")

while True:
    texto = input("Mensagem (ou 'sair'): ")
    if texto.lower() == 'sair':
        break
    cliente.send(texto.encode('utf-8'))
    print(f"Resposta: {cliente.recv(1024).decode('utf-8')}")

cliente.close()
