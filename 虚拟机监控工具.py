import socket
import requests
import time

# 虚拟机的IP和端口（和之前一样）
VM_IP = "192.168.73.100"
PORT_API = 8080
API_URL = f"http://{VM_IP}:{PORT_API}/api/info"

def check_port(ip, port):
    """检查端口是否开放"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        result = s.connect_ex((ip, port))
        s.close()
        return result == 0
    except Exception as e:
        return False

def test_api():
    """测试后端接口是否正常"""
    try:
        res = requests.get(API_URL, timeout=3)
        if res.status_code == 200:
            data = res.json()
            # 直接取 name，不需要 data['data']['name']
            return f"✅ 接口正常：公司名称 {data['name']}"
        else:
            return f"❌ 接口异常：状态码 {res.status_code}"
    except Exception as e:
        return f"❌ 接口请求失败：{e}"

def monitor_loop():
    print("===== 公司官网运维监控工具（主机版） =====")
    print("目标服务：虚拟机后端API（192.168.73.100:8080）")
    print("="*40)
    while True:
        port_ok = check_port(VM_IP, PORT_API)
        print(f"[{time.ctime()}] 端口状态：{'✅ 开放' if port_ok else '❌ 关闭'}")
        if port_ok:
            print(test_api())
        print("-"*40)
        time.sleep(5)

if __name__ == "__main__":
    monitor_loop()