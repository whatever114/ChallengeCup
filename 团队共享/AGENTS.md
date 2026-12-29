# AGENTS.md — 项目协作与 Agent 使用规则

本文件面向所有参与本项目的 AI Agent。每个成员使用自己的 Agent 时，必须先完整阅读本文件夹的 `00-README.md`、本文件和 `04-接口契约.md`，再开始任务。

## 1. 项目背景

- 项目：PCB 焊点微小缺陷智能检测与质量分析系统
- 路线：**纯软件开发**，第一阶段做 SMT 焊点可见外观缺陷五分类：正常、焊料不足、焊料过多、焊桥/连锡、元件偏移
- 技术栈：Python 3.12 + PyTorch + OpenCV；后期 PySide6 + SQLite
- 研究边界：不做内部虚焊、气孔；模型输出仅作辅助筛查，不是权威质量鉴定；不得宣称未经验证的精度
- 数据位置：`E:\学习文库\挑战杯\datasets`（通过环境变量 `PCB_DATA_ROOT` 引用）

## 2. 团队成员与目录归属（3 人）

| 成员 | 角色 | 可修改目录 |
|---|---|---|
| A | 数据 + 算法 | `configs/`、`src/data/`、`src/models/`、`src/train.py`、`src/evaluate.py`、`src/predict.py`、`scripts/data_*` |
| B | 软件 | `app/`、`src/inference/`、`src/storage/`、`src/report/` |
| C | 测试 + 统筹 | `tests/`、`scripts/check_*`、项目文档与答辩材料 |

**硬性规则：**

- 只修改自己 owner 的目录，不直接改他人的代码文件。
- 跨目录修改必须提交 PR，由对应 owner 审核合并。
- `团队共享/04-接口契约.md`、`团队共享/AGENTS.md` 不得擅自修改；确需变更时先提出变更说明，由 owner 更新并通知全体。
- 不删除、不覆盖他人未提交的工作。
- **禁止直接向 `main` 推送**：不得执行 `git push origin main`；只能推送自己的功能分支（A：`feat/a-*`，B：`feat/b-*`，C：`fix/c-*`）。
- **只能通过 Pull Request 合并进 `main`**：成员只负责创建 PR，合并由仓库所有者审核后操作；不得自行合并 PR，不得绕过 PR 把改动合入 `main`。
- **禁止改写已推送的提交历史**：不得对 `main` 或已推送的共享分支执行 `git push --force` / `--force-with-lease`、`git rebase`、`git commit --amend` 后强推。
- 每次开工前先 `git checkout main && git pull`，再从最新 `main` 新建自己的功能分支；不允许在 `main` 上直接提交业务代码。
- 如误将提交推到 `main` 或发生冲突，立即停止并通知仓库所有者，不得用 force push 掩盖。

## 3. 分支与提交

- 分支命名：`feat/a-xxx`、`feat/b-xxx`、`fix/c-xxx`
- 提交信息格式：`feat(data): 完成数据划分`、`fix(app): 修复图片导入异常`
- 提交前运行相关测试或检查脚本；不能提交未经验证的生成代码。
- `.gitignore` 必须排除：`.venv/`、`datasets/`、`experiments/`、`*.pt`、`*.zip`、`__pycache__/`、`.pytest_cache/`

## 4. 接口与契约

- 一切以 `团队共享/04-接口契约.md` 为准：类别 ID、`split.csv` 字段、推理输出 JSON、模型卡、数据库表、CLI 参数。
- 字段只增不改；不兼容变更必须升版本号并通知全体。
- A 负责推理模块与模型产物；B 只能通过 `src/inference/api.py` 的约定接口调用，不依赖训练内部实现。
- C 为契约写 schema/字段校验测试，接口不符时测试失败。

## 5. 环境与可复现性

- 使用 `py`（Python 3.12.2）创建 `.venv/`；依赖写入 `requirements.txt` 并固定版本。
- GPU：RTX 4060 Laptop 8GB；可用 `nvidia-smi` 检查。
- 训练/评估必须固定随机种子，保存配置、数据划分版本、模型版本与指标。
- 不编造实验结果；不删除失败样本和错误预测。
- 数据集不提交进 Git，不修改 `datasets/` 中的原始文件；清洗和划分产出写到 `experiments/` 或 `split.csv`。

## 6. 每个任务的完成标准

提交任务时至少包含：

1. 代码实现（仅限自己 owner 的目录）
2. 对应测试或校验脚本通过
3. 必要的使用说明或文档更新
4. 一条可复现命令
5. 接口相关改动已同步 `04-接口契约.md`（由对应 owner 操作）

## 7. Agent 行为约束

- 开始任务前先读：`团队共享/00-README.md`、`01-项目背景与方案摘要.md`、`04-接口契约.md`、本文件、自己模块的相关说明。
- 只做任务范围内的事，不擅自重构他人模块、不擅自改依赖。
- 不执行破坏性命令（删除数据集、清空 experiments、`git reset --hard`、强制推送等）。
- 不访问、不上传数据到外部网络服务；不在代码或日志中暴露密钥。
- 遇到不确定的接口或需求，先提问或给出 2—3 个方案，不自作主张修改契约。
- 产生的代码需要人工审核后再合并；Agent 不能替代成员做申报口径承诺或精度宣称。

## 8. 项目阶段与冻结节点

| 时间 | 事件 |
|---|---|
| 第 1 周 | 契约 v0.1、仓库骨架、环境脚本、数据检查表 |
| 第 2 周 | `split.csv` 冻结 |
| 第 5—6 周 | 检测标注格式冻结（如启用） |
| 第 10 周 | 推理接口与模型版本冻结，B 集中集成 |
| 第 11 周 | C 开展独立系统测试 |
| 第 12 周 | 成果包、项目书、演示视频与答辩材料 |

## 9. 数据与许可注意事项

- `solder-joint-dataset`：无 LICENSE 文件，使用前需确认授权；实际统计 3389 张，与 README 的 3390 差 1 张，以脚本统计为准。
- `DatasetPCB`：仅 P/F 两类且无 LICENSE，不作为五分类训练集。
- `pcb-solder-defect-detection`：许可限研究/教学/内部工程用途，不可直接商用或整包再分发；`data.yaml` 路径需指向 `final_solder/`；val/test 中 `oxidation` 类无标注框。
