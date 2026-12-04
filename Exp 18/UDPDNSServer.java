import java.net.*;
import java.nio.charset.StandardCharsets;
import java.util.HashMap;
import java.util.Map;

public class UDPDNSServer {
    public static void main(String[] args) {
        int port = 5353; // Classroom test port; not the standard DNS port
        Map<String, String> records = new HashMap<>();
        records.put("www.example.com", "93.184.216.34");
        records.put("www.google.com", "142.250.190.14");
        records.put("www.test.com", "192.0.2.10");

        try (DatagramSocket socket = new DatagramSocket(port)) {
            System.out.println("UDP DNS simulation server running on port " + port);

            while (true) {
                byte[] buffer = new byte[1024];
                DatagramPacket request = new DatagramPacket(buffer, buffer.length);
                socket.receive(request);

                String domain = new String(
                    request.getData(), request.getOffset(),
                    request.getLength(), StandardCharsets.UTF_8
                ).trim().toLowerCase();

                String answer = records.getOrDefault(domain, "NOT FOUND");
                byte[] responseData = answer.getBytes(StandardCharsets.UTF_8);

                DatagramPacket response = new DatagramPacket(
                    responseData, responseData.length,
                    request.getAddress(), request.getPort()
                );
                socket.send(response);

                System.out.println(domain + " -> " + answer);
            }
        } catch (Exception e) {
            System.out.println("DNS server error: " + e.getMessage());
        }
    }
}