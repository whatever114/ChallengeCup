#!/usr/bin/env python
"""评估入口占位（owner: A）。按契约实现：python -m src.evaluate --config ... --split test"""
import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="评估 PCB 焊点缺陷分类模型")
    parser.add_argument("--config", required=True, help="配置文件路径")
    parser.add_argument("--split", default="test", choices=["train", "val", "test"])
    args = parser.parse_args()
    raise NotImplementedError(f"评估流程尚未实现，配置: {args.config}, split: {args.split}")


if __name__ == "__main__":
    main()
