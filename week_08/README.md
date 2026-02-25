第8周：网络入门（标准库）

本周目标：理解 HTTP 基础与如何用 Python 标准库处理 URL（urllib），以及基础的网络数据解析。

每日任务：
- 周一：HTTP 与 URL 的基本概念（协议、方法、状态码）。
- 周二：使用 urllib.parse 解析 URL，理解各部分（scheme、netloc、path、query）。
- 周三：使用 urllib.request（注意：在无外网环境下请不要实际发起请求）读取远程内容的示例代码（可注释）。
- 周四：解析 HTTP 响应（headers、body）与简单的错误处理。
- 周五：实践：解析一个示例 URL 并提取查询参数。

周末复盘：尝试调用公开 API（如允许），并对结果做简单解析；若无法联网，则用本地保存的示例 HTML 测试解析逻辑。

必做练习：
- 使用 urllib.parse 实现 parse_query(url) 返回查询参数字典；验收：对指定示例 URL 返回正确字典。

扩展练习：
- 实现一个简单的 HTML 标题提取函数（正则或简单字符串方法）。

