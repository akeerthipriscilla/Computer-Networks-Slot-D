import java.net.*;
import java.nio.charset.StandardCharsets;
import java.util.Scanner;

public class UDPDNSClient {
    public static void main(String[] args) {
        String host = "localhost";
        int port = 5353;

        try (DatagramSocket socket = new DatagramSocket();
             Scanner scanner = new Scanner(System.in)) {

            System.out.print("Enter domain name: ");
            String domain = scanner.nextLine().trim();

            byte[] data = domain.getBytes(StandardCharsets.UTF_8);
            InetAddress address = InetAddress.getByName(host);

            DatagramPacket request = new DatagramPacket(
                data, data.length, address, port
            );
            socket.send(request);

            byte[] buffer = new byte[1024];
            DatagramPacket response = new DatagramPacket(buffer, buffer.length);
            socket.setSoTimeout(5000);
            socket.receive(response);

            String result = new String(
                response.getData(), response.getOffset(),
                response.getLength(), StandardCharsets.UTF_8
            );
            System.out.println("Resolved IP address: " + result);

        } catch (SocketTimeoutException e) {
            System.out.println("No response from DNS server (timeout).");
        } catch (Exception e) {
            System.out.println("Client error: " + e.getMessage());
        }
    }
}