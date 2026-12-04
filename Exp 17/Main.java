public class Main {
    public static void main(String[] args) throws Exception {
        new Thread(() -> {
            try {
                TCPDateTimeServer.main(new String[]{});
            } catch (Exception e) {
                e.printStackTrace();
            }
        }).start();

        Thread.sleep(1000);

        TCPDateTimeClient.main(new String[]{});
    }
}