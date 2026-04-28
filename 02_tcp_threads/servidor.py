import socket
import threading

HOST = 'localhost'
PORT = 5001

def atender(conn, endereco):
    print(f"[+] {endereco} conectou")
    try:
        while True:
            dados = conn.recv(1024)
            if not dados:
                break
            mensagem = dados.decode('utf-8')
            print(f"[{endereco}] recebeu: {mensagem!r}")
            conn.send(f"Eco: {mensagem}".encode('utf-8'))
    finally:
        conn.close()
        print(f"[-] {endereco} desconectou")

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind((HOST, PORT))
servidor.listen(5)
print(f"Servidor com threads em {HOST}:{PORT}")

while True:
    conn, endereco = servidor.accept()
    t = threading.Thread(target=atender, args=(conn, endereco), daemon=True)
    t.start()
    print(f"[Threads ativas: {threading.active_count() - 1}]")
