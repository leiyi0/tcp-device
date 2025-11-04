#!/usr/bin/env python3
import argparse
import socket
import threading
import time
import os


class TCPServer:
    def __init__(self, host='0.0.0.0', port=8888):
        self.host = host
        self.port = port
        self.running = True

    def start(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((self.host, self.port))
        sock.listen(5)

        print(f"TCP服务器启动在 {self.host}:{self.port}")
        print("等待客户端连接...")

        while self.running:
            client, addr = sock.accept()
            print(f"新的客户端连接: {addr}")
            thread = threading.Thread(target=self.handle_client, args=(client, addr))
            thread.daemon = True
            thread.start()

    def handle_client(self, client, addr):
        try:
            welcome = f"欢迎连接到TCP服务器! 时间: {time.ctime()}\r\n"
            client.send(welcome.encode('utf-8'))

            while True:
                data = client.recv(1024)
                if not data:
                    break

                message = data.decode('utf-8').strip()
                print(f"收到来自 {addr} 的消息: {message}")

                if message.lower() == 'quit':
                    client.send("再见!\r\n")
                    break
                elif message.lower() == 'time':
                    response = f"服务器时间: {time.ctime()}\r\n"
                    client.send(response.encode())
                else:
                    response = f"ECHO: {message}\r\n"
                    client.send(response.encode())

        except Exception as e:
            print(f"处理客户端时出错: {e}")
        finally:
            client.close()
            print(f"客户端 {addr} 断开连接")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='TCP客户端')
    parser.add_argument('--host', default=os.getenv('TCP_SERVER_HOST', 'localhost'),
                        help='服务器主机地址 (默认:从环境变量TCP_SERVER_HOST读取或localhost)')
    parser.add_argument('--port', type=int, default=int(os.getenv('TCP_SERVER_PORT', '8888')),
                        help='服务器端口 (默认:从环境变量TCP_SERVER_PORT读取或8888)')
    args = parser.parse_args()
    host = args.host
    port = args.port
    server = TCPServer(host, port)
    try:
        server.start()
    except KeyboardInterrupt:
        print("服务器关闭")