#!/usr/bin/env python
"""训练入口占位（owner: A）。按契约实现：python -m src.train --config configs/baseline.yaml"""
import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="训练 PCB 焊点缺陷五分类模型")
    parser.add_argument("--config", required=True, help="配置文件路径")
    args = parser.parse_args()
    raise NotImplementedError(f"训练流程尚未实现，配置: {args.config}")


if __name__ == "__main__":
    main()
