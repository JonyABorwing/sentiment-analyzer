# AI 情感分析批处理工具

批量对 CSV / JSON 文件中的文本进行情感分析（正面/负面/中性），支持任意 LLM API（DeepSeek、OpenAI、Ollama 等），具备断点续跑、自动重试、日志记录等工程特性。

## ✨ 核心功能

- 读取 CSV / JSON 文件，对指定文本列进行情感分类（positive / negative / neutral）
- **支持任意兼容 OpenAI API 格式的服务**（DeepSeek、OpenAI、Ollama、vLLM 等）
- 自动重试（网络错误等，最多 3 次，指数退避）
- **断点续跑**：中断后再次运行，自动跳过已处理的行
- 日志输出（控制台 + 文件，自动轮转）
- 命令行参数友好，可自定义文本列名

## 🔧 技术栈

- Python 3.10+
- pandas（文件读写）
- openai（通用 API 调用）
- click（命令行）
- loguru（日志）
- tenacity（重试）
- python-dotenv（配置管理）

## 📦 安装与使用

### 1. 克隆仓库

```bash
git clone https://github.com/你的用户名/sentiment-analyzer.git
cd sentiment-analyzer