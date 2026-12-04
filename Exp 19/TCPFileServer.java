import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;

public class TCPFileServer {
    public static void main(String[] args) {
        int port = 6000;

        try (ServerSocket server = new ServerSocket(port)) {
            System.out.println("File server waiting on port " + port);

            try (Socket socket = server.accept();
                 DataInputStream in = new DataInputStream(
                     new BufferedInputStream(socket.getInputStream()))) {

                String fileName = in.readUTF();
                long fileSize = in.readLong();

                // Use only the base name to prevent path traversal.
                String safeName = new File(fileName).getName();
                File outputFile = new File("received_" + safeName);

                try (BufferedOutputStream fileOut =
                         new BufferedOutputStream(new FileOutputStream(outputFile))) {

                    byte[] buffer = new byte[4096];
                    long remaining = fileSize;

                    while (remaining > 0) {
                        int bytesToRead = (int)Math.min(buffer.length, remaining);
                        int count = in.read(buffer, 0, bytesToRead);
                        if (count == -1) {
                            throw new EOFException("Connection ended before file was complete.");
                        }
                        fileOut.write(buffer, 0, count);
                        remaining -= count;
                    }
                }

                System.out.println("Received file: " + outputFile.getName());
                System.out.println("Bytes received: " + fileSize);
            }
        } catch (Exception e) {
            System.out.println("Server error: " + e.getMessage());
        }
    }
}