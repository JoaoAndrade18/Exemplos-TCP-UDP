# Exemplos TCP e UDP — Sistemas Distribuídos

Códigos de apoio para a aula sobre comunicação entre processos com sockets (cap. 4).

## Estrutura

```
01_tcp_simples/     — cliente e servidor TCP básico (uma conexão por vez)
02_tcp_threads/     — servidor TCP com threads (múltiplos clientes simultâneos)
03_calculadora_tcp/ — calculadora usando TCP (terminal e interface gráfica)
04_calculadora_udp/ — calculadora usando UDP (terminal e interface gráfica)
05_formatos/        — demos mostrando envio/recebimento em string simples e JSON
06_java/            — cliente Java: um com erro de formato, outro funcionando
```

## Requisitos

- Python 3.8+
  - `tkinter` já vem incluído no Python do Windows
- Java 11+ (só para os exemplos da pasta `06_java`)

---

## Como rodar

### 1. TCP simples

```bash
# terminal 1 — servidor (espera uma conexão e encerra depois)
python 01_tcp_simples/servidor.py

# terminal 2 — cliente
python 01_tcp_simples/cliente.py
```

### 2. TCP com threads

```bash
# terminal 1 — servidor (fica rodando, aceita vários clientes)
python 02_tcp_threads/servidor.py

# terminais 2, 3, 4... (abra vários ao mesmo tempo)
python 02_tcp_threads/cliente.py
```

O servidor imprime quantas threads estão ativas a cada nova conexão.

### 3. Calculadora TCP

```bash
# terminal 1 — servidor (precisa estar rodando antes do cliente)
python 03_calculadora_tcp/servidor.py

# terminal 2 — cliente no terminal
python 03_calculadora_tcp/cliente_terminal.py

# OU: cliente com interface gráfica
python 03_calculadora_tcp/cliente_gui.py
```

Formato das expressões: `numero operador numero`

```
3 + 5
10 / 4
7 * 3
15 - 8
```

### 3b. Simulando falha — Calculadora TCP

**Terminal 1** — sobe o servidor:
```bash
python 03_calculadora_tcp/servidor.py
```

**Terminal 2** — sobe o cliente e faz um cálculo normal:
```bash
python 03_calculadora_tcp/cliente_terminal.py
>>> 5 + 3
    8
```

Agora **derrube o servidor** com `Ctrl+C` no terminal 1 e tente outro cálculo no cliente:
```
>>> 10 * 2
    Servidor nao disponivel. Verifique se servidor.py esta rodando.
```

O cliente TCP percebe o problema **imediatamente** ao tentar conectar, porque TCP exige estabelecer conexão antes de enviar qualquer coisa.

---

### 4. Calculadora UDP

**Terminal 1** — sobe o servidor:
```bash
python 04_calculadora_udp/servidor.py
```

**Terminal 2** — sobe o cliente e faz um cálculo normal:
```bash
python 04_calculadora_udp/cliente_terminal.py
>>> 5 + 3
    8
```

Agora **derrube o servidor** com `Ctrl+C` no terminal 1 e tente outro cálculo no cliente:
```
>>> 10 * 2
    Timeout: servidor nao respondeu em 3s.
    (com UDP nao ha garantia de entrega nem confirmacao de recebimento)
```

O cliente UDP **não sabe** que o servidor caiu — ele simplesmente envia o datagrama no vazio e fica esperando uma resposta que nunca chega. Só descobre depois de 3 segundos.

> **Obs.:** o `Ctrl+C` no servidor UDP pode não funcionar imediatamente, pois ele fica bloqueado em `recvfrom()` esperando o próximo datagrama. Se travar, basta enviar um cálculo qualquer pelo cliente — aí o servidor processa, sai do bloqueio e aceita o sinal.

Mesmas opções de cliente com interface gráfica:
```bash
python 04_calculadora_udp/cliente_gui.py
```

### 5. Formatos de mensagem

```bash
python 05_formatos/demo_string.py
python 05_formatos/demo_json.py
```

Esses dois scripts mostram passo a passo como a mensagem é convertida em bytes, enviada, recebida e interpretada do outro lado. Útil para entender o que de fato trafega na rede.

### 6. Java — erro de formato

Com o servidor Python rodando (`03_calculadora_tcp/servidor.py`):

```bash
cd 06_java
javac ClienteErro.java
java ClienteErro
```

O cliente usa `DataOutputStream.writeUTF()`, que adiciona 2 bytes extras no início de cada mensagem — o comprimento da string em big-endian. O servidor Python não conhece esse formato, recebe os bytes errados e não consegue calcular nada.

### 6. Java — versão correta

```bash
cd 06_java
javac ClienteCorreto.java
java ClienteCorreto
```

Aqui o cliente usa `PrintWriter`, que envia os bytes diretamente, sem cabeçalho — igual ao que o Python faz com `socket.send(expressao.encode('utf-8'))`. Funciona.

