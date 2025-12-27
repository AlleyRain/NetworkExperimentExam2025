import socket
import struct

def receive_image(save_path, host='0.0.0.0', port=8888):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))
    
    print(f"waiting for image...")
    
    server_socket.settimeout(10)
    
    image_data = []
    while 1:
        try:
            data, addr = server_socket.recvfrom(1500)
        except socket.timeout:
            break
        image_data += data
    print(f"received {len(image_data)}, saved as {save_path}")
    
    with open(save_path, 'wb') as f:
        for data in image_data:
            f.write(bytes([data]))
    
    server_socket.close()

if __name__ == "__main__":
    receive_image("received.bmp")