#!/usr/bin/env python3
"""my-cli-tool：一个极简命令行示例。"""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="my-cli-tool",
        description="一个演示用的命令行工具",
    )
    parser.add_argument("name", nargs="?", default="world", help="要问候的对象")
    parser.add_argument("-u", "--upper", action="store_true", help="输出大写")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    message = f"Hello, {args.name}!"
    print(message.upper() if args.upper else message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
