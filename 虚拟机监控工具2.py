import socket
import requests
import time
from datetime import datetime

LOG_FILE = "monitor.log"
VM_IP = "192.168.73.100"
PORT_WEB = 80
PORT_API = 8080
API_URL = f"http://{VM_IP}:{PORT_API}/api/info"

def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_msg = f"[{timestamp}] {message}"
    print(log_msg)
    # 加上 encoding='utf-8' 解决中文/特殊符号编码问题
    with open(LOG_FILE, "a", encoding='utf-8') as f:
        f.write(log_msg + "\n")

def check_port(ip, port, timeout=3):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        sock.close()
        return result == 0
    except:
        return False

def test_api():
    try:
        res = requests.get(API_URL, timeout=3)
        res.raise_for_status() # 状态码不是200时也抛出异常
        return f"接口正常: {res.json()}"
    except Exception as e:
        return f"接口异常: {str(e)}"

while True:
    print("\n===== 虚拟机监控工具 =====")
    print("1. 端口状态检测(80/8080)")
    print("2. 后端接口测试")
    print("3. 一键监控")
    print("4. 查看监控日志")
    print("0. 退出")
    opt = input("请输入选择: ")

    if opt == "1":
        statusWeb = '✅开放' if check_port(VM_IP, PORT_WEB) else '❌关闭'
        statusApi = '✅开放' if check_port(VM_IP, PORT_API) else '❌关闭'
        log(f"端口检测 - 80:{statusWeb}, 8080:{statusApi}")
    elif opt == "2":
        result = test_api()
        log(f"接口测试 - {result}")
    elif opt == "3":
        log("===== 一键监控 =====")
        statusWeb = '✅开放' if check_port(VM_IP, PORT_WEB) else '❌关闭'
        statusApi = '✅开放' if check_port(VM_IP, PORT_API) else '❌关闭'
        log(f"端口检测 - 80:{statusWeb}, 8080:{statusApi}")
        result = test_api()
        log(f"接口测试 - {result}")
    elif opt == "4":
        with open(LOG_FILE, "r", encoding='utf-8') as f:
            print(f.read())
    elif opt == "0":
        break