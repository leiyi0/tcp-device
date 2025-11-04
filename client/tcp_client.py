#!/usr/bin/env python3
import os
import socket
import sys
import time
import argparse
import threading


class TCPClient:
    def __init__(self, host='localhost', port=8888):
        self.host = host
        self.port = port
        self.socket = None
        self.connected = False

    def connect(self):
        """连接到TCP服务器"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(10)  # 10秒超时
            print(f"尝试连接到 {self.host}:{self.port}...")
            self.socket.connect((self.host, self.port))
            self.connected = True
            print("连接成功!")

            # 接收欢迎消息
            welcome = self.socket.recv(1024).decode('utf-8')
            print(f"服务器: {welcome.strip()}")

            return True

        except Exception as e:
            print(f"连接失败: {e}")
            return False

    def send_message(self, message):
        """发送消息到服务器"""
        if not self.connected:
            print("未连接到服务器")
            return None

        try:
            # 发送消息
            self.socket.sendall((message + '\n').encode('utf-8'))

            # 接收响应
            response = self.socket.recv(1024).decode('utf-8')
            return response.strip()

        except Exception as e:
            print(f"发送消息失败: {e}")
            return None

    def start(self):
        """交互模式"""
        while not self.connect():
            print("等待5秒后重试...")
            time.sleep(5)

        print("进入交互模式，输入消息发送给服务器，输入 'quit' 退出")

        while self.connected:
            try:
                message = input("> ").strip()
                if not message:
                    continue

                if message.lower() == 'quit':
                    break

                response = self.send_message(message)
                if response:
                    print(f"服务器响应: {response}")

            except KeyboardInterrupt:
                print("\n用户中断")
                break
            except Exception as e:
                print(f"错误: {e}")
                break
        self.close()
    def close(self):
        """关闭连接"""
        if self.socket:
            self.socket.close()
        self.connected = False
        print("连接已关闭")


def main():
    parser = argparse.ArgumentParser(description='TCP客户端')
    parser.add_argument('--host', default=os.getenv('TCP_SERVER_HOST', '127.0.0.1'),
                        help='服务器主机地址 (默认:从环境变量TCP_SERVER_HOST读取或127.0.0.1)')
    parser.add_argument('--port', type=int, default=int(os.getenv('TCP_SERVER_PORT', '8888')),
                        help='服务器端口 (默认:从环境变量TCP_SERVER_PORT读取或8888)')
    args = parser.parse_args()
    host = args.host
    port = args.port

    client = TCPClient(host, port)
    client.start()


if __name__ == "__main__":
    main()
