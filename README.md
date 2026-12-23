# my-cli-tool

一个极简命令行工具示例，用于演示分支 + Pull Request 的协作流程。

## 使用

```bash
python src/hello.py                # Hello, world!
python src/hello.py Codex          # Hello, Codex!
python src/hello.py -U Codex       # HELLO, CODEX!
python src/hello.py --upper Codex  # 旧写法，仍然兼容
python src/hello.py --help         # 查看全部可用参数
```

## 目录结构

- `src/hello.py` — 入口脚本
