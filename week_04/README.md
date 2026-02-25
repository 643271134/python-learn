第4周：文件与异常处理

本周目标：掌握文件读写（文本/二进制）、上下文管理（with）、以及异常捕获与处理（try/except/finally/raise）。

每日任务：
- 周一：读写文本文件（open、read、readlines、write）。
- 周二：使用 with 自动管理资源，了解文件模式（r/w/a/b）。
- 周三：异常基础（捕获、打印、抛出自定义异常）。
- 周四：编写健壮的文件处理函数，处理常见错误（文件不存在、权限问题）。
- 周五：实战：把 CSV 简单解析成列表或字典（不使用 pandas）。

周末复盘：整理一份常见异常清单并在代码中演示如何优雅处理。

必做练习：
- 实现 safe_read_lines(file_path)：尝试读取文件并返回行列表，文件不存在时抛出 FileNotFoundError。

扩展练习：
- 实现 write_csv(data, file_path) 将二维数据写入 CSV（简单实现即可）。

