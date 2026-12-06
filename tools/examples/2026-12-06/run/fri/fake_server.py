import socket

server = socket.create_server(("127.0.0.1", 8010))
while True:
    conn, _ = server.accept()
    conn.recv(1024)
    conn.sendall(b"hello, this is not HTTP\r\n\r\n")
    conn.close()
