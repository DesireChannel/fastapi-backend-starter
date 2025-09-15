from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import socket
import uvicorn
from typing import Optional

app = FastAPI(
    title="FastAPI 示例接口",
    description="这是一个带有跨域支持的 FastAPI 示例",
    version="1.0.0"
)

# 配置跨域中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有来源，生产环境应更具体
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有方法
    allow_headers=["*"],  # 允许所有头
)

def get_local_ip():
    """获取本机 IP 地址"""
    try:
        # 创建一个socket连接来获取本机IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

@app.get("/")
async def root():
    """根路径接口"""
    return {
        "message": "欢迎使用 FastAPI 服务",
        "docs_url": "/docs",
        "redoc_url": "/redoc"
    }

@app.get("/ip")
async def get_ip():
    """获取本机 IP 地址"""
    return {"ip": get_local_ip()}

@app.get("/info")
async def get_info(name: Optional[str] = None):
    """获取服务器信息"""
    hostname = socket.gethostname()
    return {
        "hostname": hostname,
        "ip": get_local_ip(),
        "name": name if name else "未提供名称"
    }

@app.post("/echo")
async def echo_message(message: str):
    """回显发送的消息"""
    return {"echo": message, "received": True}

if __name__ == "__main__":
    # 获取本机IP
    host = get_local_ip()
    port = 8000
    
    print(f"服务器将在 http://{host}:{port} 启动")
    print(f"API 文档可在 http://{host}:{port}/docs 访问")
    
    # 启动 uvicorn 服务器
    uvicorn.run(app, host="0.0.0.0", port=port)