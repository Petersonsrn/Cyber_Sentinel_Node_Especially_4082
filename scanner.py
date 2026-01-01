import socket
import threading
import time
from queue import Queue

target = "127.0.0.1" # Localhost safety
queue = Queue()
open_ports = []

def portscan(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
    except: pass

def worker():
    while not queue.empty():
        port = queue.get()
        portscan(port)
        queue.task_done()

def run_scanner():
    print(f"Initializaing Port Scanner on {target}...")
    for port in range(1, 1025):
        queue.put(port)
    
    thread_list = []
    for _ in range(50):
        thread = threading.Thread(target=worker)
        thread_list.append(thread)
        thread.start()
    
    for thread in thread_list:
        thread.join()
        
    print(f"Open Ports: {open_ports}")

if __name__ == "__main__":
    run_scanner()
