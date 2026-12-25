# Smart Hospital Scenario: Medical Record File Transfer Server (TCP Socket)
import socket

port = 60000
s = socket.socket()
host = socket.gethostname()
s.bind((host, port))
s.listen(15)
print('[Record Server] Listening for file requests....')

while True:
    conn, addr = s.accept()
    print('[Record Server] Got connection from', addr)
    data = conn.recv(1024)
    print('[Record Server] Received:', repr(data.decode()))
    filename = 'mytext.txt'
    with open(filename, 'rb') as f:
        l = f.read(1024)
        while l:
            conn.send(l)
            print('[Record Server] Sent:', repr(l.decode()))
            l = f.read(1024)
    print('[Record Server] Done sending.')
    conn.send('->Thank you for connecting'.encode())
    conn.close()