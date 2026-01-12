#!/usr/bin/env python3
"""测试币安MCP服务器连接"""

import subprocess
import json
import time
import sys

def test_mcp_server():
    """测试MCP服务器是否能正常响应"""
    print("🔧 启动币安MCP服务器测试...")
    
    # 启动MCP服务器进程
    process = subprocess.Popen(
        [sys.executable, "-m", "binance_mcp"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1
    )
    
    try:
        # 发送初始化请求
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        print("📤 发送初始化请求...")
        process.stdin.write(json.dumps(init_request) + "\n")
        process.stdin.flush()
        
        # 等待响应（最多5秒）
        print("⏳ 等待服务器响应...")
        time.sleep(2)
        
        # 尝试读取响应
        try:
            # 设置超时
            import select
            if sys.platform != 'win32':
                ready, _, _ = select.select([process.stdout], [], [], 5.0)
                if ready:
                    response = process.stdout.readline()
                    if response:
                        print("✅ 服务器响应成功!")
                        print(f"📥 响应内容: {response.strip()}")
                        return True
                else:
                    print("⚠️ 服务器响应超时")
            else:
                # Windows下直接读取
                response = process.stdout.readline()
                if response:
                    print("✅ 服务器响应成功!")
                    print(f"📥 响应内容: {response.strip()}")
                    return True
                else:
                    print("⚠️ 未收到服务器响应")
        except Exception as e:
            print(f"❌ 读取响应失败: {e}")
            
        return False
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False
    finally:
        # 清理进程
        process.terminate()
        try:
            process.wait(timeout=2)
        except:
            process.kill()
        print("🧹 测试完成，进程已清理")

if __name__ == "__main__":
    success = test_mcp_server()
    sys.exit(0 if success else 1)
