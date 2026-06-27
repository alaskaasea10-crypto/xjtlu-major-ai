# 西浦选专业 AI 助手

一个本地运行的西交利物浦大学选专业咨询助手。后端使用 FastAPI，页面使用原生 HTML，并通过 LM Studio 调用本地 Qwen3-14B 模型。

## 环境要求

- Python 3.10 或更高版本
- LM Studio
- 已在 LM Studio 中下载并加载 `qwen/qwen3-14b`

## 安装

建议先创建并激活虚拟环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
```

安装项目依赖：

```bash
pip install -r requirements.txt
```

## 启动

1. 打开 LM Studio，加载 `qwen/qwen3-14b`。
2. 启动 LM Studio 的本地 API Server，确认地址为 `http://127.0.0.1:1234/v1`。
3. 在项目目录启动 FastAPI：

```bash
uvicorn app:app --reload
```

4. 浏览器访问 [http://127.0.0.1:8000](http://127.0.0.1:8000)。

## 接口

- `GET /`：返回 `index.html` 页面
- `POST /chat`：向本地模型发送咨询问题

`POST /chat` 请求示例：

```json
{
  "question": "我喜欢数学和编程，未来想做数据分析，适合什么专业？"
}
```

## 本地模型配置

项目固定使用以下 LM Studio 配置：

- API 地址：`http://127.0.0.1:1234/v1`
- 模型名称：`qwen/qwen3-14b`
