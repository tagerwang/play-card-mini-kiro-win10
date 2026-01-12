# 币安MCP服务器连接超时问题修复

## 问题描述
```
Failed to connect to MCP server "binance": MCP error -32001: Request timed out
```

## 修复内容

### 1. 服务器主循环优化 (`binance_mcp/server.py`)
- **问题**: 原始代码使用阻塞式 `for line in sys.stdin` 可能导致启动超时
- **修复**: 
  - 添加了平台检测（Windows/Unix）
  - Windows下使用 `readline()` 非阻塞读取
  - Unix下使用 `select()` 实现超时控制
  - 添加了更完善的异常处理和错误响应

### 2. API请求超时时间增加
- **问题**: 原始超时时间10-15秒可能不足，特别是网络延迟时
- **修复**: 
  - 在 `config.py` 中添加统一的 `REQUEST_TIMEOUT = 30` 配置
  - 更新所有API请求使用统一超时配置：
    - `binance_mcp/api.py` - 现货、合约、Alpha API
    - `binance_mcp/alpha.py` - CoinGecko API
    - `binance_mcp/alpha_realtime.py` - Alpha123 API

### 3. 修改的文件列表
```
✅ binance_mcp/server.py       - 主循环优化
✅ binance_mcp/config.py       - 添加REQUEST_TIMEOUT配置
✅ binance_mcp/api.py          - 使用统一超时配置
✅ binance_mcp/alpha.py        - 使用统一超时配置
✅ binance_mcp/alpha_realtime.py - 使用统一超时配置
```

## 测试验证

运行测试脚本验证修复：
```bash
py test_binance_mcp.py
```

预期输出：
```
✅ 服务器响应成功!
📥 响应内容: {"jsonrpc": "2.0", "id": 1, "result": {...}}
```

## 使用说明

### 重启MCP服务器
修复后需要重启Kiro或重新连接MCP服务器：

1. **方法1**: 重启Kiro IDE
2. **方法2**: 在Kiro中打开命令面板，搜索 "MCP" 相关命令重新连接
3. **方法3**: 在MCP Server视图中手动重新连接币安服务器

### 验证连接
连接成功后，可以测试以下命令：
```python
# 获取BTC价格
mcp_crypto_com_get_ticker(instrument_name="BTCUSD-PERP")

# 搜索币种
mcp_coingecko_search_coins(query="bitcoin")

# 获取热门币种
mcp_coingecko_get_trending()
```

## 配置文件位置
```
C:\Users\liusha\.kiro\settings\mcp.json
```

当前配置已正确设置，无需修改。

## 故障排查

如果仍然遇到超时问题：

1. **检查网络连接**: 确保可以访问币安API
   ```bash
   py -c "import requests; print(requests.get('https://api.binance.com/api/v3/ping', timeout=5).status_code)"
   ```

2. **检查Python环境**: 确保所有依赖已安装
   ```bash
   py -m pip install requests
   ```

3. **查看错误日志**: 检查Kiro的输出面板或终端日志

4. **增加超时时间**: 如果网络特别慢，可以在 `config.py` 中将 `REQUEST_TIMEOUT` 增加到60秒

## 技术细节

### 超时配置对比
| 位置 | 修复前 | 修复后 |
|------|--------|--------|
| 现货API | 10秒 | 30秒 |
| 合约API | 10秒 | 30秒 |
| Alpha API | 15秒 | 30秒 |
| CoinGecko | 10秒 | 30秒 |

### 主循环改进
```python
# 修复前：阻塞式读取
for line in sys.stdin:
    # 处理请求...

# 修复后：非阻塞式读取（Windows）
while True:
    line = sys.stdin.readline()
    if not line:
        break
    # 处理请求...
```

## 修复日期
2026-01-12
