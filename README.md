# PCB 焊点微小缺陷智能检测与质量分析系统

纯软件开发项目：基于 PyTorch + OpenCV 的 SMT 焊点可见外观缺陷五分类（正常、焊料不足、焊料过多、焊桥/连锡、元件偏移），后期集成 PySide6 桌面界面与 SQLite 检测记录。

## 先读这些

所有成员与 Agent 开工前请阅读 `团队共享/` 目录：

1. `团队共享/00-README.md`（入口与阅读顺序）
2. `团队共享/AGENTS.md`（协作规则）
3. `团队共享/04-接口契约.md`（接口标准）
4. 其余背景、分工、里程碑、数据集、环境与第一周清单文件

原始方案：`PCB焊点微小缺陷智能检测项目方案与流程安排.docx`

## 目录结构

```text
.
├─ 团队共享/            # 共享上下文与标准（全员只读，变更走流程）
├─ configs/             # 配置文件（owner: A）
├─ src/
│  ├─ data/             # 数据加载、划分、预处理（owner: A）
│  ├─ models/           # 模型定义（owner: A）
│  ├─ train.py          # 训练入口（owner: A）
│  ├─ evaluate.py       # 评估入口（owner: A）
│  ├─ predict.py        # 推理入口（owner: A）
│  ├─ inference/        # 推理适配层（owner: B）
│  ├─ storage/          # SQLite 持久化（owner: B）
│  └─ report/           # 报告导出（owner: B）
├─ app/                 # PySide6 桌面界面（owner: B）
├─ scripts/             # 检查与验收脚本（owner: C 维护）
├─ tests/               # 单元测试与契约校验（owner: C）
├─ experiments/         # 模型、日志、指标（不入 Git）
└─ datasets/            # 数据集（不入 Git）
```

## 环境准备

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

> 说明：本机 `python` 命令不可用，使用 `py`。CUDA 版 PyTorch 如未自动匹配，请按 PyTorch 官网命令安装对应 cu 版本。

验证：

```bash
python -c "import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

## 数据路径

数据集放在仓库外共享目录 `E:\学习文库\挑战杯\datasets`，通过环境变量引用：

```powershell
$env:PCB_DATA_ROOT = "E:\学习文库\挑战杯\datasets"
```

## 常用命令（约定）

```bash
python -m src.train --config configs/baseline.yaml
python -m src.evaluate --config configs/baseline.yaml --split test
python -m src.predict --image <path> --model experiments/models/v0.1.0
pytest
```

## Git 协作约定

- 分支命名：`feat/a-*`、`feat/b-*`、`fix/c-*`
- 不直接推 `main`，跨目录改动走 PR/合并审核
- 数据集、模型权重、`experiments/` 不入库
- 接口与字段以 `团队共享/04-接口契约.md` 为准，字段只增不改
