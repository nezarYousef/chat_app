import threading
import socket
ID = input('Enter your ID :')
client= socket.socket(socket.AF_INET,socket.SOCK_STREAM)
client.connect(('127.0.0.1',3000))
def client_receive():
    while True:
            message = client.recv(1024).decode('utf-8')
            if message == "ID?":
                client.send(ID.encode('utf-8'))
            else:
                print(message)       
def client_send():
    while True:
        message = input("")
        client.send(message.encode('utf-8'))

receive_thread = threading.Thread(target = client_receive)
receive_thread.start()
send_thread = threading.Thread(target = client_send)
send_thread.start()
