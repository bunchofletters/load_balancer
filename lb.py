import socket
import threading
import time

HOST = "127.0.0.1" #localhost
PORT = 80 #server port number
port_number = []
heatlh_check = {}
for i in port_number:
    heatlh_check[i] = True
rr_counter = 0

def check(host, port):
    try:
        with socket.create_connection((host, port), timeout=1):
            return True
    except:
        print("Port:", port, "Failed")
        return False

def H_Check():
    while True:
        for i in port_number:
            alive = check(HOST, i)
            heatlh_check[i] = alive
        time.sleep(3)
        
h_c = threading.Thread(target=H_Check, daemon=True).start()

with open("backend_port.txt", 'r') as f:
    for num in f:
        port_number.append(int(num))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    
    server_socket.listen(2)
    server_socket.settimeout(1)
    print("LB is Up and Running")
    
    try:
        while True:
            try:
                client_socket, client_address = server_socket.accept()
                
                with client_socket:
                    # print("Recieved Requst from", client_address[0])
                    data = client_socket.recv(1024)
                    if not data:
                        client_socket.close()
                        continue
                    request = data.decode('utf-8', errors='ignore')
                    # print(request)
                    
                    #send this request to the server
                    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as toBackend:
                        tmp_connect = rr_counter
                        toBackend.connect((HOST, port_number[tmp_connect]))
                        print(f"Backend: {port_number[tmp_connect]}")
                        # print(request.splitlines()[0])
                        
                        #increment Round Robin   
                        rr_counter += 1
                        if rr_counter == len(port_number):
                            rr_counter = 0   
                            
                        toBackend.sendall(data)
                        
                        #get a response from server
                        res = b""
                        while True:
                            chunk = toBackend.recv(4096)
                            if not chunk:
                                break
                            res += chunk              
                        #send to client
                        client_socket.sendall(res)
  
                    
            except socket.timeout:
                continue
    except KeyboardInterrupt:
        print("Closing Server")
    finally:
        server_socket.close()