import java.net.*;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class Main {

    public static void main(String[] args) {
        // 1. Start the DNS Server in a background thread
        Thread serverThread = new Thread(() -> runDnsServer());
        serverThread.setDaemon(true); // Ensures the server closes when the client finishes
        serverThread.start();

        // Give the server a moment to start up before launching the client
        try {
            Thread.sleep(500);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }

        // 2. Run the DNS Client in the main thread
        runDnsClient();
    }

    // --- UDP DNS SERVER LOGIC ---
    public static void runDnsServer() {
        int port = 5353;
        Map<String, String> dnsTable = new HashMap<>();
        dnsTable.put("www.example.com", "93.184.216.34");
        dnsTable.put("https://google.com", "142.250.190.4");
        dnsTable.put("https://github.com", "140.82.121.4");

        try (DatagramSocket serverSocket = new DatagramSocket(port)) {
            System.out.println("UDP DNS simulation server running on port " + port);

            byte[] receiveBuffer = new byte[1024];

            while (true) {
                DatagramPacket requestPacket = new DatagramPacket(receiveBuffer, receiveBuffer.length);
                serverSocket.receive(requestPacket);

                String domain = new String(
                    requestPacket.getData(),
                    requestPacket.getOffset(),
                    requestPacket.getLength(),
                    StandardCharsets.UTF_8
                ).trim();

                String ipAddress = dnsTable.getOrDefault(domain, "Domain not found");
                System.out.println(domain + " -> " + ipAddress);

                byte[] responseBytes = ipAddress.getBytes(StandardCharsets.UTF_8);
                DatagramPacket responsePacket = new DatagramPacket(
                    responseBytes,
                    responseBytes.length,
                    requestPacket.getAddress(),
                    requestPacket.getPort()
                );

                serverSocket.send(responsePacket);
            }
        } catch (Exception e) {
            System.out.println("Server error: " + e.getMessage());
        }
    }

    // --- UDP DNS CLIENT LOGIC ---
    public static void runDnsClient() {
        String serverHost = "127.0.0.1";
        int serverPort = 5353;

        try (DatagramSocket clientSocket = new DatagramSocket();
             Scanner scanner = new Scanner(System.in)) {

            clientSocket.setSoTimeout(3000); // 3-second timeout

            System.out.print("Enter domain name: ");
            String domainName = scanner.nextLine().trim();

            byte[] sendData = domainName.getBytes(StandardCharsets.UTF_8);
            InetAddress serverAddress = InetAddress.getByName(serverHost);

            DatagramPacket sendPacket = new DatagramPacket(sendData, sendData.length, serverAddress, serverPort);
            clientSocket.send(sendPacket);

            byte[] receiveData = new byte[1024];
            DatagramPacket response = new DatagramPacket(receiveData, receiveData.length);
            clientSocket.receive(response);

            String result = new String(
                response.getData(),
                response.getOffset(),
                response.getLength(),
                StandardCharsets.UTF_8
            );
            System.out.println("Resolved IP address: " + result);

        } catch (SocketTimeoutException e) {
            System.out.println("No response from DNS server (timeout).");
        } catch (Exception e) {
            System.out.println("Client error: " + e.getMessage());
        }
    }
}