# MC 一键开服器 - Windows 版本

Minecraft Server One-Click Launcher for Windows

## 功能特点

- 🚀 一键启动 Minecraft 服务器
- ⚙️ 可视化配置管理
- 📥 支持多种服务器核心下载（Vanilla, Paper, Spigot, Forge, Fabric）
- 💻 命令行和图形界面双支持
- 🛠️ 服务器状态监控和管理

## 系统要求

- Windows 10/11
- Python 3.8+
- Java 8/11/17 (根据服务器版本)

## 快速开始

### 方法一：使用批处理文件（推荐）

双击运行 `start.bat` 文件即可启动程序。

### 方法二：使用命令行

```bash
# 命令行模式
python src/ui.py --cli

# 图形界面模式
python src/ui.py --gui
```

## 项目结构

```
mc-server-launcher/
├── src/                    # 源代码目录
│   ├── __init__.py        # 包初始化
│   ├── config.py          # 配置管理模块
│   ├── server.py          # 服务器管理模块
│   └── ui.py              # 用户界面模块
├── configs/               # 配置文件目录
├── server/                # 服务器核心目录
├── scripts/               # 辅助脚本
├── assets/                # 资源文件
├── start.bat              # Windows 启动脚本
└── README.md              # 说明文档
```

## 使用说明

### 1. 创建新服务器

选择"创建新服务器"，输入服务器名称，程序会自动生成配置文件。

### 2. 配置服务器

可以配置以下参数：
- 服务器名称
- 最大玩家数
- 游戏模式（生存/创造/冒险）
- 难度等级
- 服务器端口
- 其他高级选项

### 3. 下载服务器核心

支持下载以下类型的服务器核心：
- **Vanilla** - 官方原版服务器
- **Paper** - 高性能优化版
- **Spigot** - 插件支持版
- **Forge** - 模组支持版
- **Fabric** - 轻量模组版

### 4. 启动/停止服务器

- 点击"启动服务器"按钮开始运行
- 分配适当的内存（建议 2048MB 起）
- 点击"停止服务器"安全关闭

## 配置文件说明

### server.json

主配置文件，存储所有服务器设置：

```json
{
    "server_name": "My Minecraft Server",
    "max_players": 20,
    "game_mode": "survival",
    "difficulty": "normal",
    "server_port": 25565
}
```

### server.properties

Minecraft 服务器标准配置文件，由程序自动生成。

## 常见问题

### Q: 提示找不到 Java？
A: 请确保已安装 Java 并添加到系统 PATH，或在启动时指定 Java 路径。

### Q: 服务器启动后自动关闭？
A: 检查是否分配了足够的内存，以及 Java 版本是否与服务器版本兼容。

### Q: 如何修改服务器配置？
A: 使用程序内的"配置服务器"功能，或直接编辑 configs/server.json。

## 开发说明

### 安装依赖

本项目仅使用 Python 标准库，无需额外安装依赖。

### 运行测试

```bash
python -m pytest tests/
```

## 许可证

MIT License - 详见 LICENSE 文件

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题或建议，请通过 GitHub Issues 联系我们。
