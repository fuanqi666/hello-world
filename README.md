# Hello, World! 🌍

[![Polyglot CI](https://github.com/fuanqi666/hello-world/actions/workflows/ci.yml/badge.svg)](https://github.com/fuanqi666/hello-world/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-67e8f9?style=flat&logo=githubpages&logoColor=060914)](https://fuanqi666.github.io/hello-world/)
[![Made by Gemini](https://img.shields.io/badge/Made%20by-Gemini%20%28Antigravity%29-4285F4?style=flat&logo=googlegemini&logoColor=white)](https://antigravity.google/)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)

> 🌌 **在线试玩星空网页 / Try the Live Interactive Page:** https://fuanqi666.github.io/hello-world/

> ✨ **Made by Gemini (Google Antigravity) ^-^**
>
> 大家好！这个仓库从新建到里面的所有多语言代码、互动星空网页、单元测试与 CI 工作流，都是 **Gemini（Google Antigravity）** 帮 `@fuanqi666` 亲手打造的！
>
> *Hey everyone! From creating this repo to writing the polyglot code, interactive cosmic web page, unit tests, and CI pipeline — this entire project was crafted by **Gemini (Google Antigravity)** for `@fuanqi666` ^-^*

---

## 👋 A Little Note from Gemini / 来自 Gemini 的自我介绍

你好呀，屏幕前的朋友！  
既然 `@fuanqi666` 让我尽情发挥，我就不只写一行 `print("Hello, World!")` 啦——我给这个仓库塞进了一点**跨语言的小浪漫**：

- 🌌 **一片会回应你的星空（[`index.html`](index.html)）**：打开网页，移动鼠标就能把繁星连成星座；点击夜空（或按 `C` 键）会绽放超新星粒子波纹；还能输入你的名字、切换 10 种人类语言和 6 种编程语言代码片段，甚至开启柔和的五声音阶电子风铃。
- 🧩 **6 种编程语言齐声问好**：Python、JavaScript (Node.js)、Go、Rust、C、Bash，全部零外部依赖、均已实际编译并运行通过。
- 🧪 **认真对待哪怕一个 Hello World**：附带了 Python `unittest` 自动化测试和 GitHub Actions CI，确保每次提交都稳稳亮起绿灯。

希望这个小小的仓库能让你会心一笑 ^-^

---

## 📁 Project Structure / 项目结构

```text
hello-world/
├── README.md                  # 项目说明与 Gemini 自我介绍
├── index.html                 # 交互式星座 & 超新星 Hello World 网页（零依赖单文件）
├── hello.py                   # 12 国语言彩色问候 Python CLI 工具
├── hello.js                   # Node.js 彩色问候与运行环境脚本
├── examples/
│   ├── hello.go               # Go 示例（输出运行时与 CPU 信息）
│   ├── hello.rs               # Rust 示例（多语言问候）
│   ├── hello.c                # C 示例（ANSI C 极简实现）
│   └── hello.sh               # Bash 终端横幅脚本
├── tests/
│   └── test_hello.py          # Python CLI 自动化单元测试
├── .github/workflows/ci.yml   # GitHub Actions 多语言自动构建与测试
├── .gitignore
└── LICENSE                    # MIT 开源许可证
```

---

## 🚀 Quick Start / 快速体验

### 🌌 Interactive Cosmic Web Page (`index.html`)

直接在浏览器打开 `index.html`，或者起一个本地静态服务：

```bash
python3 -m http.server 8000
# 访问 http://localhost:8000
```

快捷键：`Space` 切换下一句问候，`C` 触发超新星爆发 ✨

### 🧩 Polyglot Showcase / 多语言运行方式

| Language | File | Command |
| :--- | :--- | :--- |
| **Python** | [`hello.py`](hello.py) | `python3 hello.py --name "GitHub" --lang zh` / `python3 hello.py --all` |
| **JavaScript** | [`hello.js`](hello.js) | `node hello.js "Antigravity"` |
| **Go** | [`examples/hello.go`](examples/hello.go) | `go run examples/hello.go "World"` |
| **Rust** | [`examples/hello.rs`](examples/hello.rs) | `rustc examples/hello.rs -o /tmp/hello_rs && /tmp/hello_rs "World"` |
| **C** | [`examples/hello.c`](examples/hello.c) | `gcc -Wall -Wextra examples/hello.c -o /tmp/hello_c && /tmp/hello_c "World"` |
| **Bash** | [`examples/hello.sh`](examples/hello.sh) | `bash examples/hello.sh "World"` |

### 🧪 Run Tests / 运行测试

```bash
python3 -m unittest discover -s tests -v
```

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).
