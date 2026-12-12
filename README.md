# Miniconda 模板

## 概述
本模板提供了一个最小可运行的 Miniconda 环境，内置 Python 3.8、Python 3.9、Python 3.10、Python 3.11、Python 3.12 多个 conda 环境，帮助开发者快速在本地或开发环境中切换不同 Python 版本，满足多版本兼容开发、项目测试等需求，适合多语言版本开发场景和入门教学使用。

## 环境配置
- **操作系统**：Ubuntu 24.04
- **Python 版本**：Python 3.8、Python 3.9、Python 3.10、Python 3.11、Python 3.12
- **环境管理工具**：Miniconda

## 优先配置
因不同项目可能依赖不同 Python 版本，建议根据实际开发需求，通过终端命令快速切换至对应 conda 环境，以确保项目依赖兼容性、提升开发效率。

## Miniconda 使用说明
### 运行
你可以通过点击启动按钮，快速启动一个默认 Python 版本为 3.8 的终端环境，启动后即可进行后续操作。

<img title="" src="img/image1.png" width="800">

### 环境切换与退出
#### 1. 快速切换 conda 环境
打开终端后，可通过执行以下对应命令，切换至所需 Python 版本的 conda 环境：
```bash
conda activate py38  # 切换至 Python 3.8 环境
```
```bash
conda activate py39  # 切换至 Python 3.9 环境
```
```bash
conda activate py310  # 切换至 Python 3.10 环境
```
```bash
conda activate py311  # 切换至 Python 3.11 环境
```
```bash
conda activate py312  # 切换至 Python 3.12 环境
```

#### 2. 退出 conda 环境
若需退出当前 conda 环境，可在终端执行以下命令：
```bash
conda deactivate
```

### 配置文件 preview.yml
当前 Miniconda 模板暂未涉及 [`preview.yml`](.vscode/preview.yml) 配置文件。若需适配 CloudStudio 环境，可参考标准模板格式在 `.vscode/preview.yml` 中定义启动参数、端口号及工作目录等，示例格式如下（需根据实际需求调整）：
```yml
# .vscode/preview.yml
autoOpen: false # 打开工作空间时是否自动开启所有应用的预览
apps:
  - run: conda activate py38 && python hello_world.py # 应用的启动命令
    root: ./examples # 应用的启动目录
    name: miniconda # 应用名称
    description: 启动python3.8环境。 # 应用描述
    autoOpen: false # 打开工作空间时是否自动开启预览（优先级高于根级 autoOpen）
    
```

### 示例项目介绍
以下为当前模板所用示例：
- **名称**：Miniconda 多Python版本环境模板
- **功能**：提供多Python版本（3.8-3.12）的conda环境，支持快速切换与退出，满足多版本开发需求
- **关键技术**：Miniconda、conda环境管理、多Python版本兼容

如需扩展环境（如新增Python版本、预装依赖包），可通过修改conda命令（如 `conda create -n py313 python=3.13`）新增环境，或在对应环境中通过 `pip install`/`conda install` 安装所需依赖。


## 相关文档
- [Miniconda 官方文档](https://docs.conda.io/projects/miniconda/en/latest/)
- [Conda 命令行操作指南](https://docs.conda.io/projects/conda/en/latest/commands.html)
- [Python 官方文档（多版本）](https://www.python.org/doc/)
- [Ubuntu 24.04 官方文档](https://ubuntu.com/server/docs)

## 帮助和支持
### 1. Cloud Studio 相关支持
- [Cloud Studio 帮助文档](https://cloudstudio.net/docs/)
- [本模板已内置 腾讯云智能编码工具CodeBuddy Code, 点击查看使用文档](https://cloudstudio.net/docs/guide/code_editing/productivity_plugin/codebuddycode/)
### 2. 用户反馈群
扫码加入 Cloud Studio 用户反馈群，获取实时技术支持：
- 腾讯云工程师群内答疑，解决环境与训练问题；
- 优先体验产品上新功能，获取专属活动通知；
- 与其他开发者交流 LoRA 训练经验与技巧。

<img title="" src="img/image.png" alt="Cloud Studio 用户反馈群" width="200">