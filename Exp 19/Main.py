import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;

public class Main {
    private static final int PORT = 6000;

    public static void main(String[] args) throws Exception {
        // 1. Create sample.txt automatically (Step 30)
        String inputFileName = "sample.txt";
        Files.write(Paths.get(inputFileName), 
            "Hello from TCP Client!\nThis is a sample file transfer test.".getBytes(StandardCharsets.UTF_8));

        // 2. Start the Server in a background thread (Step 31)
        Thread serverThread = new Thread(() -> runServer());
        serverThread.start();

        // Give the server a moment to start listening on port 6000
        Thread.sleep(500);

        // 3. Run the Client in the main thread (Step 32)
        runClient(inputFileName);

        // Wait for the server to finish saving the file
        serverThread.join();

        // 4. Verify the received file contents (Steps 33 & 34)
        File receivedFile = new File("received_" + inputFileName);
        if (receivedFile.exists()) {
            System.out.println("\n--- Contents of " + receivedFile.getName() + " ---");
            System.out.println(new String(Files.readAllBytes(receivedFile.toPath()), StandardCharsets.UTF_8));
        }
    }

    // Program 1: TCPFileServer logic
    private static void runServer() {
        try (ServerSocket server = new ServerSocket(PORT)) {
            System.out.println("File server waiting on port " + PORT);

            try (Socket socket = server.accept();
                 DataInputStream in = new DataInputStream(
                     new BufferedInputStream(socket.getInputStream()))) {

                String fileName = in.readUTF();
                long fileSize = in.readLong();

                String safeName = new File(fileName).getName();
                File outputFile = new File("received_" + safeName);

                try (BufferedOutputStream fileOut = new BufferedOutputStream(
                        new FileOutputStream(outputFile))) {

                    byte[] buffer = new byte[4096];
                    long remaining = fileSize;
                    while (remaining > 0) {
                        int bytesToRead = (int) Math.min(buffer.length, remaining);
                        int bytesRead = in.read(buffer, 0, bytesToRead);
                        if (bytesRead == -1) break;
                        fileOut.write(buffer, 0, bytesRead);
                        remaining -= bytesRead;
                    }
                }
                System.out.println("Server: File saved as " + outputFile.getName());
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }

    // Program 2: TCPFileClient logic
    private static void runClient(String filePath) {
        File file = new File(filePath);
        try (Socket socket = new Socket("127.0.0.1", PORT);
             DataOutputStream out = new DataOutputStream(
                 new BufferedOutputStream(socket.getOutputStream()));
             BufferedInputStream fileIn = new BufferedInputStream(
                 new FileInputStream(file))) {

            System.out.println("Client: Connected to server. Sending " + file.getName() + "...");

            out.writeUTF(file.getName());
            out.writeLong(file.length());

            byte[] buffer = new byte[4096];
            int bytesRead;
            while ((bytesRead = fileIn.read(buffer)) != -1) {
                out.write(buffer, 0, bytesRead);
            }
            out.flush();
            System.out.println("Client: File transfer complete.");
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}