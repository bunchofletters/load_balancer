import socket

HOST = "127.0.0.1" #localhost
PORT = 8081 #server port number

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    
    server_socket.listen(2)
    server_socket.settimeout(1)
    print("Server2 is Up and Running")
    
    try:
        while True:
            try:
                lb_socket, lb_address = server_socket.accept()
                
                with lb_socket:
                    # print("Recieved Requst from", lb_address[0])
                    data = lb_socket.recv(1024)
                    if not data:
                        lb_socket.close()
                        continue
                    # request = data.decode('utf-8', errors='ignore')
                    # print(request)
                    print("Sending Up Server 8081")
                    #200 ok to Load Balancer
                    lb_socket.send('HTTP/1.1 200 OK\nContent-Type: text/html\n\n'.encode())
                    with open("server8081/index.html", 'rb') as file:
                        lb_socket.sendall(file.read())

            except socket.timeout:
                continue
    except KeyboardInterrupt:
        print("Closing Server")
    finally:
        server_socket.close()