import sys
import socket 
import threading
import os
import gzip
def exe(conn,addr,dir):
    while True:
        data=conn.recv(1024)
        if not data:
        	break
        data=data.decode("utf-8")
        lis=data.split(' ')
        list1=data.split('\r\n')
        print(lis)
        print(list1)
        method=lis[0]
        url=lis[1]
        if method=='POST':
            fname=url[7:]
            fpath=os.path.join(dir,fname)
            with open(fpath,"w") as f:
                f.write(list1[-1])
            if list1[2]=='Connection: close':
                conn.sendall(f"HTTP/1.1 201 Created\r\nConnection: close\r\n\r\n".encode("utf-8"))
                conn.close()
            else:
                conn.sendall(f"HTTP/1.1 201 Created\r\n\r\n".encode("utf-8"))
        elif url=='/':
            if list1[2]=='Connection: close':
                conn.sendall(b"HTTP/1.1 200 OK\r\nConnection: close\r\n\r\n")
                conn.close()
            else:    
                conn.sendall(b"HTTP/1.1 200 OK\r\n\r\n")
        elif url[0:5]=='/echo':
            text=url[6:]
            size=len(text)
            if "gzip" in list1[-3]:
                comp=gzip.compress(text.encode("utf-8"))
                size=len(comp)
                head=''
                if list1[2]=='Connection: close':
                    head=(f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Encoding: gzip\r\nContent-Length: {size}\r\nConnection: close\r\n\r\n").encode("utf-8")
                    conn.sendall(head+comp)
                    conn.close()
                else:
                    head=(f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Encoding: gzip\r\nContent-Length: {size}\r\n\r\n").encode("utf-8")
                    conn.sendall(head+comp)
            else:
                if list1[2]=='Connection: close':
                    conn.sendall(f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {size}\r\nConnection: close\r\n\r\n{text}".encode("utf-8"))
                    conn.close()
                else:
                    conn.sendall(f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {size}\r\n\r\n{text}".encode("utf-8"))
        elif url[0:6]=='/files':
            fname=url[7:]
            fpath=os.path.join(dir,fname)
            if os.path.isfile(fpath):
                content=''
                with open(fpath,"rb") as f:
                    content=f.read()
                if list1[2]=='Connection: close':
                    conn.sendall(f"HTTP/1.1 200 OK\r\nContent-Type: application/octet-stream\r\nContent-Length: {len(content)}\r\nConnection: close\r\n\r\n{content.decode("utf-8")}".encode("utf-8"))
                    conn.close()
                else:
                    conn.sendall(f"HTTP/1.1 200 OK\r\nContent-Type: application/octet-stream\r\nContent-Length: {len(content)}\r\n\r\n{content.decode("utf-8")}".encode("utf-8"))
            else:
                conn.sendall(b"HTTP/1.1 404 Not Found\r\n\r\n")
        elif url=='/user-agent':
            agent=lis[-1]
            agent=agent[0:-4]
            if list1[2]=='Connection: close':
                conn.sendall(f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(agent)}\r\nConnection: close\r\n\r\n{agent}".encode("utf-8"))
                conn.close()
            else:
                conn.sendall(f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(agent)}\r\n\r\n{agent}".encode("utf-8"))
        else:
            conn.sendall(b"HTTP/1.1 404 Not Found\r\n\r\n")
        
def main():
    
    print("Logs from your program will appear here!")
    list=sys.argv[1:]
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    while True:
        conn, addr = server_socket.accept()
        t=''
        try:
            t=threading.Thread(target=exe,args=(conn,addr,list[1]))
        except IndexError:
            t=threading.Thread(target=exe,args=(conn,addr,''))
        t.start()
        
if __name__ == "__main__":
    main()
