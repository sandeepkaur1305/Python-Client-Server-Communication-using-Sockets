import socket
import threading
HEADER=64
PORT=5000
SERVER=socket.gethostbyname(socket.gethostname())
ADDR=(SERVER,PORT)
server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(ADDR)
FORMAT='utf-8'
DISCONNECT_MESSAGE="!DISCONNECT"
def start():
    server.listen()
    print(f"[LISTENING] Server is listening on {SERVER}")
    while True:
        conn,addr=server.accept()
        thread=threading.Thread(target=handle_client,args=(conn,addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count()-1}")
def handle_client(conn,addr):
    print(f"[NEW CONNECTION] {addr} connected")
    connect=True
    while connect:
        msg_length=conn.recv(HEADER).decode(FORMAT).strip()
        if msg_length:
            msg_length=int(msg_length)
            msg=conn.recv(msg_length).decode(FORMAT)
            if msg==DISCONNECT_MESSAGE:
                connect=False
            print(f"[{addr}] {msg}")
            conn.send("msg received".encode(FORMAT))
    conn.close()
print("[STARTING] Server is starting....")
start()
