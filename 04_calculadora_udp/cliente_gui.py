import socket
import tkinter as tk
from tkinter import messagebox

HOST = 'localhost'
PORT = 6001
TIMEOUT = 3

def calcular():
    a = entry_a.get().strip()
    b = entry_b.get().strip()
    op = var_op.get()

    if not a or not b:
        messagebox.showwarning("Aviso", "Preencha os dois campos.")
        return

    expressao = f"{a} {op} {b}"
    status_var.set(f"Enviando datagrama: {expressao}")
    janela.update()

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(TIMEOUT)
        sock.sendto(expressao.encode('utf-8'), (HOST, PORT))
        dados, _ = sock.recvfrom(1024)
        sock.close()
        resposta = dados.decode('utf-8')

        cor = "red" if "ERRO" in resposta else "#7a1a7a"
        label_res.config(text=resposta, fg=cor)
        status_var.set("Datagrama recebido")

    except socket.timeout:
        messagebox.showwarning(
            "Timeout",
            f"Sem resposta em {TIMEOUT} segundos.\n"
            "O UDP nao garante entrega — o pacote pode ter sido perdido\n"
            "ou o servidor pode nao estar rodando."
        )
        status_var.set(f"Timeout ({TIMEOUT}s sem resposta)")
    except Exception as e:
        messagebox.showerror("Erro", str(e))
        status_var.set("Erro")

janela = tk.Tk()
janela.title("Calculadora UDP")
janela.geometry("400x285")
janela.resizable(False, False)

tk.Label(janela, text="Calculadora UDP", font=("Arial", 17, "bold")).pack(pady=(15, 3))
tk.Label(janela, text=f"Servidor: {HOST}:{PORT}", fg="gray", font=("Arial", 9)).pack()

frame = tk.Frame(janela, pady=12)
frame.pack()

tk.Label(frame, text="A:", font=("Arial", 12)).grid(row=0, column=0, padx=6)
entry_a = tk.Entry(frame, width=9, font=("Arial", 12))
entry_a.grid(row=0, column=1, padx=6)

var_op = tk.StringVar(value="+")
op_menu = tk.OptionMenu(frame, var_op, "+", "-", "*", "/")
op_menu.config(font=("Arial", 12), width=2)
op_menu.grid(row=0, column=2, padx=6)

tk.Label(frame, text="B:", font=("Arial", 12)).grid(row=0, column=3, padx=6)
entry_b = tk.Entry(frame, width=9, font=("Arial", 12))
entry_b.grid(row=0, column=4, padx=6)

tk.Button(janela, text="Calcular", command=calcular,
          width=14, font=("Arial", 11), bg="#7a2d8c", fg="white").pack(pady=10)

tk.Label(janela, text="Resultado:", font=("Arial", 10)).pack()
label_res = tk.Label(janela, text="--", font=("Arial", 20, "bold"), fg="#7a1a7a")
label_res.pack(pady=4)

status_var = tk.StringVar(value="UDP: sem conexao, sem garantia de entrega")
tk.Label(janela, textvariable=status_var, fg="gray", font=("Arial", 8)).pack()

janela.mainloop()
