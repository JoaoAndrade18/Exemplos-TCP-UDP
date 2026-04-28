import java.io.*;
import java.net.*;

/*
 * Cliente Java compativel com o servidor Python
 *
 * A diferenca em relacao a ClienteErro.java:
 *   - Usa PrintWriter em vez de DataOutputStream
 *   - PrintWriter.print() envia os bytes da string diretamente, sem cabecalho
 *   - E exatamente o que socket.send(expressao.encode('utf-8')) faz no Python
 *
 * Para "7 * 3" (5 caracteres), envia exatamente:
 *   37 20 2A 20 33   (5 bytes, nada mais)
 *
 * Para reproduzir: rode primeiro o servidor Python (03_calculadora_tcp/servidor.py)
 */
public class ClienteCorreto {

    public static void main(String[] args) {
        String host      = "localhost";
        int    porta     = 6000;
        String expressao = "7 * 3";

        try (Socket socket = new Socket(host, porta)) {
            System.out.println("Conectado em " + host + ":" + porta);

            PrintWriter saida = new PrintWriter(
                new OutputStreamWriter(socket.getOutputStream(), "UTF-8"), true);

            BufferedReader entrada = new BufferedReader(
                new InputStreamReader(socket.getInputStream(), "UTF-8"));

            byte[] bytesReais = expressao.getBytes("UTF-8");
            System.out.println("\nExpressao a enviar: \"" + expressao + "\"");
            System.out.println("Bytes enviados:     " + bytesHex(bytesReais)
                + "  (" + bytesReais.length + " bytes, sem cabecalho)");

            saida.print(expressao);
            saida.flush();
            socket.shutdownOutput();   // sinaliza fim da escrita (equivale ao conn.close() do Python)

            // Le a resposta linha por linha ate o servidor fechar a conexao
            StringBuilder sb = new StringBuilder();
            String linha;
            while ((linha = entrada.readLine()) != null) {
                sb.append(linha);
            }
            String resposta = sb.toString();

            System.out.println("\nResposta do servidor Python: \"" + resposta + "\"");
            System.out.println("Funcionou! O formato de bytes e compativel com o Python.");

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
