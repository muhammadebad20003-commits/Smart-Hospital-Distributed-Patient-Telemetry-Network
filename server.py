# Smart Hospital Scenario: Central Time-Sync Server for medical devices (TCP Socket)
import socket
import time

serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 9999
serversocket.bind((host, port))
serversocket.listen(5)
print(f"[Hospital Time Server] Listening on {host}:{port}...")

while True:
    clientsocket, addr = serversocket.accept()
    print(f"[Time Server] Connected with ward device: {addr}")
    currentTime = time.ctime(time.time()) + "\r\n"
    clientsocket.send(currentTime.encode('ascii'))
    clientsocket.close()