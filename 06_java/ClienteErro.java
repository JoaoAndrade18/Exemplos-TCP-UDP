import java.io.*;
import java.net.*;

/*
 * DEMONSTRACAO DE ERRO – incompatibilidade de formato entre Java e Python
 *
 * DataOutputStream.writeUTF() adiciona um prefixo de 2 bytes antes da string:
 * o comprimento da mensagem em formato big-endian (padrão interno da JVM).
 *
 * Para "7 * 3" (5 caracteres), writeUTF envia 7 bytes:
 *   [0x00][0x05]  7     *     3
 *    \_______/   \________________/
 *    tamanho=5     conteudo real
 *
 * O servidor Python faz conn.recv(1024) e recebe os 7 bytes.
 * Ao tentar fazer split() na string decodificada, o primeiro "token"
 * vira '\x00\x057' em vez de '7' — o float() nao consegue converter isso.
 *
 * Para reproduzir: rode primeiro o servidor Python (03_calculadora_tcp/servidor.py)
 */
public class ClienteErro {

    public static void main(String[] args) {
        String host      = "localhost";
        int    porta     = 6000;
        String expressao = "7 * 3";

        try (Socket socket = new Socket(host, porta)) {
            System.out.println("Conectado em " + host + ":" + porta);

            DataOutputStream saida = new DataOutputStream(
                new BufferedOutputStream(socket.getOutputStream()));

            byte[] bytesReais = expressao.getBytes("UTF-8");
            System.out.println("\nExpressao a enviar: \"" + expressao + "\"");
            System.out.println("Bytes da string:    " + bytesHex(bytesReais)
                + "  (" + bytesReais.length + " bytes)");
            System.out.println("writeUTF vai enviar: 00 05 " + bytesHex(bytesReais)
                + "  (" + (bytesReais.length + 2) + " bytes no total)");
            System.out.println("                     ^^^^^ cabecalho com o tamanho");

            saida.writeUTF(expressao);   // envia [0x00][0x05] + "7 * 3"
            saida.flush();
            socket.shutdownOutput();

            // Le o que o servidor Python devolveu (bytes brutos)
            InputStream entrada = socket.getInputStream();
            byte[] buffer = new byte[1024];
            int n = entrada.read(buffer);
            String resposta = (n > 0) ? new String(buffer, 0, n, "UTF-8") : "(sem resposta)";

            System.out.println("\nResposta do servidor Python:");
            System.out.println("  " + resposta);
            System.out.println();
            System.out.println("O servidor recebeu os 2 bytes extras e nao soube");
            System.out.println("interpretar a expressao. Veja ClienteCorreto.java.");

        } catch (ConnectException e) {
            System.err.println("Servidor nao disponivel em " + host + ":" + porta);
            System.err.println("Rode primeiro: python 03_calculadora_tcp/servidor.py");
        } catch (Exception e) {
            System.err.println("Erro: " + e.getMessage());
        }
    }

    private static String bytesHex(byte[] bytes) {
        StringBuilder sb = new StringBuilder();
        for (byte b : bytes) {
            sb.append(String.format("%02X ", b));
        }
        return sb.toString().trim();
    }
}
