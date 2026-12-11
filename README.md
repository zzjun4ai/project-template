# ProjectAI

面向 AI 研究的 Python 项目模板：可安装包、实验脚本和应用入口分离。
默认包名为 `projectai`，支持 Python 3.11 及以上版本。

## 快速开始

在项目根目录执行（Windows PowerShell）：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\projectai.exe --help
.\.venv\Scripts\projectai.exe --version
.\.venv\Scripts\python.exe examples/quickstart.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Linux/macOS 将 `.venv\Scripts\python.exe` 换成 `.venv/bin/python`，
将 `.venv\Scripts\projectai.exe` 换成 `.venv/bin/projectai`。
本模板不预装 PyTorch、NumPy 或其他模型框架，请按实际实现将依赖写入 `pyproject.toml`。

## 目录约定

| 路径 | 用途 |
| --- | --- |
| `src/projectai/models/` | 模型定义 |
| `src/projectai/data/` | 数据加载、特征和预处理代码 |
| `src/projectai/training/` | 可复用的训练逻辑 |
| `src/projectai/inference/` | 推理接口 |
| `src/projectai/utils/` | 少量跨模块工具 |
| `scripts/` | 训练、评估和预处理的参数入口 |
| `configs/` | 实验配置 |
| `experiments/` | 论文基准、消融和绘图代码 |
| `apps/` | 按需实现 Web 和桌面应用 |
| `examples/` | 使用者示例 |
| `tests/` | 自动化测试 |
| `docs/` | 使用文档 |
| `data/` | 本地数据，已忽略，按需创建 |
| `outputs/` | 权重、日志和运行结果，已忽略，按需创建 |

`scripts/`、`experiments/` 和 `apps/` 调用 `projectai`；包内代码不反向导入这些目录。
不要通过修改 `sys.path` 导入源码，先安装项目。

## 实现自己的任务

```powershell
.\.venv\Scripts\python.exe scripts/train.py --help
.\.venv\Scripts\python.exe scripts/evaluate.py --help
.\.venv\Scripts\python.exe scripts/preprocess.py --help
```

这三个脚本目前只有参数接口：帮助命令可运行，实际执行会明确报错并提示实现位置。
`configs/default.toml` 是配置示例，脚本尚未加载或使用其中的值。
添加实现时，用标准库 `tomllib` 读取 TOML；相对路径约定以项目根目录为基准。

## 使用模板前修改

1. 将 `projectai` 改成实际包名，包括源码目录、导入、打包配置、CLI、测试和文档。
2. 更新项目描述、版本和 `CITATION.cff` 的标题与作者；有论文后补充论文引用信息。
3. 选择许可证，并替换 `LICENSE` 占位说明。
4. 添加实际依赖和模型、训练、推理代码。

CI 目前只做安装与基础测试；发布流程应在确认包名、许可证和发布目标后添加。
