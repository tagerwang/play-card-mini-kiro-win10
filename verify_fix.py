#!/usr/bin/env python3
"""快速验证币安MCP修复是否生效"""

import sys
import subprocess
import json

def check_syntax():
    """检查Python语法"""
    print("1️⃣ 检查Python语法...")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "py_compile", 
             "binance_mcp/server.py", 
             "binance_mcp/api.py",
             "binance_mcp/config.py"],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            print("   ✅ 语法检查通过")
            return True
        else:
            print(f"   ❌ 语法错误: {result.stderr}")
            return False
    except Exception as e:
        print(f"   ❌ 检查失败: {e}")
        return False

def check_config():
    """检查配置文件"""
    print("\n2️⃣ 检查配置...")
    try:
        from binance_mcp.config import REQUEST_TIMEOUT
        print(f"   ✅ REQUEST_TIMEOUT = {REQUEST_TIMEOUT}秒")
        return True
    except Exception as e:
        print(f"   ❌ 配置错误: {e}")
        return False

def check_api_access():
    """检查API可访问性"""
    print("\n3️⃣ 检查币安API连接...")
    try:
        import requests
        response = requests.get("https://api.binance.com/api/v3/ping", timeout=5)
        if response.status_code == 200:
            print("   ✅ 币安API可访问")
            return True
        else:
            print(f"   ⚠️ API返回状态码: {response.status_code}")
            return False
    except Exception as e:
        print(f"   ❌ 无法访问API: {e}")
        print("   💡 提示: 可能需要VPN或代理")
        return False

def check_mcp_server():
    """检查MCP服务器启动"""
    print("\n4️⃣ 测试MCP服务器启动...")
    try:
        process = subprocess.Popen(
            [sys.executable, "-m", "binance_mcp"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # 发送测试请求
        test_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "test", "version": "1.0"}
            }
        }
        
        process.stdin.write(json.dumps(test_request) + "\n")
        process.stdin.flush()
        
        # 等待响应
        import time
        time.sleep(2)
        
        # 读取响应
        response = process.stdout.readline()
        
        process.terminate()
        process.wait(timeout=2)
        
        if response and "result" in response:
            print("   ✅ MCP服务器响应正常")
            return True
        else:
            print("   ⚠️ 服务器未响应或响应异常")
            return False
            
    except Exception as e:
        print(f"   ❌ 服务器测试失败: {e}")
        return False

def main():
    print("=" * 60)
    print("🔍 币安MCP修复验证")
    print("=" * 60)
    
    results = []
    results.append(("语法检查", check_syntax()))
    results.append(("配置检查", check_config()))
    results.append(("API连接", check_api_access()))
    results.append(("MCP服务器", check_mcp_server()))
    
    print("\n" + "=" * 60)
    print("📊 验证结果汇总")
    print("=" * 60)
    
    for name, passed in results:
        status = "✅ 通过" if passed else "❌ 失败"
        print(f"{name:12} : {status}")
    
    all_passed = all(result[1] for result in results)
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 所有检查通过！修复成功！")
        print("\n📝 下一步:")
        print("   1. 重启Kiro IDE")
        print("   2. 或在Kiro中重新连接MCP服务器")
        print("   3. 测试币安MCP工具是否可用")
    else:
        print("⚠️ 部分检查未通过，请查看上方详情")
        print("\n💡 建议:")
        print("   - 检查网络连接")
        print("   - 确保Python依赖已安装: pip install requests")
        print("   - 查看 BINANCE_MCP_FIX.md 了解详细信息")
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
