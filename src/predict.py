#!/usr/bin/env python
"""推理入口占位（owner: A）。按契约实现：python -m src.predict --image <path> --model <dir>"""
import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="单张图片推理")
    parser.add_argument("--image", required=True, help="图片路径")
    parser.add_argument("--model", required=True, help="模型目录")
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()
    raise NotImplementedError(
        f"推理流程尚未实现，图片: {args.image}, 模型: {args.model}, top_k: {args.top_k}"
    )


if __name__ == "__main__":
    main()
