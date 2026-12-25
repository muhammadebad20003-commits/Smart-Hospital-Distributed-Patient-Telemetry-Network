# Smart Hospital Scenario: Ward Device syncing its clock with the Hospital Time Server
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 9999
s.connect((host, port))
tm = s.recv(1024)
s.close()
print("Hospital Time Server timestamp:", tm.decode('ascii'))