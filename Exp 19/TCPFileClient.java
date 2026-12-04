import java.io.*;
import java.net.*;

public class TCPFileClient {
    public static void main(String[] args) {
        if (args.length != 1) {
            System.out.println("Usage: java TCPFileClient <file-path>");
            return;
        }

        File file = new File(args[0]);
        if (!file.isFile()) {
            System.out.println("File not found: " + file.getPath());
            return;
        }

        String host = "localhost";
        int port = 6000;

        try (Socket socket = new Socket(host, port);
             DataOutputStream out = new DataOutputStream(
                 new BufferedOutputStream(socket.getOutputStream()));
             BufferedInputStream fileIn =
                 new BufferedInputStream(new FileInputStream(file))) {

            out.writeUTF(file.getName());
            out.writeLong(file.length());

            byte[] buffer = new byte[4096];
            int count;
            while ((count = fileIn.read(buffer)) != -1) {
                out.write(buffer, 0, count);
            }
            out.flush();

            System.out.println("File sent successfully: " + file.getName());
            System.out.println("Bytes sent: " + file.length());

        } catch (IOException e) {
            System.out.println("Client error: " + e.getMessage());
        }
    }
}