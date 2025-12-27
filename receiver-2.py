import socket
import struct
def receive_image(save_path, host='0.0.0.0', port=8888):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((host, port))
    
    print(f"waiting for image...")
    
    data, addr = server_socket.recvfrom(1500)
    total_chunks = struct.unpack('!I', data)[0]
    print(f"expecting {total_chunks} chunks.")
    server_socket.settimeout(10)
    
    chunks = {}
    while len(chunks) < total_chunks:
        try:
            data, addr = server_socket.recvfrom(1500)
        except socket.timeout:
            break
        chunk_num = struct.unpack('!I', data[:4])[0]
        chunks[chunk_num] = data[4:]
    print(f"received {len(chunks)}/{total_chunks}, saved as {save_path}")
    
    with open(save_path, 'wb') as f:
        for i in range(total_chunks):
            if i not in chunks.keys():
                chunks[i]=chunks[0]
            f.write(chunks[i])
    
    server_socket.close()
if __name__ == "__main__":
    receive_image("received.bmp")