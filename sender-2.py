import socket
import struct
import random
def send_image(image_path, server_ip, server_port):
    with open(image_path, 'rb') as f:
        image_data = f.read()
    
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    chunk_size = 1200
    total_chunks = (len(image_data) + chunk_size - 1) // chunk_size
    
    header = struct.pack('!I', total_chunks)
    client_socket.sendto(header, (server_ip, server_port))
    print(len(image_data))
    
    for i in range(total_chunks):
        tmp = random.randint(0, 100)
        if tmp < 2:
            continue
        start = i * chunk_size
        end = start + chunk_size
        chunk = image_data[start:end]
        packet = struct.pack('!I', i) + chunk
        client_socket.sendto(packet, (server_ip, server_port))
    
    client_socket.close()
    print(f"sent finished, total {len(image_data)} bytes in {total_chunks} chunks.")
if __name__ == "__main__":
    # send_image("sent.bmp", "10.10.1.30", 8888)
    send_image("sent.bmp", "127.0.0.1", 8888)