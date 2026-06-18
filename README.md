# MC 一键开服器 for Windows

一个简单易用的 Minecraft 服务器一键启动工具，支持命令行和图形界面两种操作方式。

## 功能特点

- ✅ 支持多种服务器类型（Vanilla、Paper、Spigot、Forge、Fabric）
- ✅ 可视化配置管理
- ✅ 自动下载服务器核心
- ✅ 自动生成配置文件（eula.txt、server.properties）
- ✅ 一键启动/停止服务器
- ✅ 内存分配自定义
- ✅ 端口、玩家数等参数可配置
- ✅ 命令行和图形界面双模式

## 系统要求

- **操作系统**: Windows 7/8/10/11
- **Python**: 3.8 或更高版本
- **Java**: Java 17 或更高版本（用于运行 Minecraft 服务器）

## 安装步骤

### 1. 安装 Python

1. 访问 [Python 官网](https://www.python.org/downloads/)
2. 下载并安装 Python 3.8+
3. 安装时勾选 "Add Python to PATH"

### 2. 安装 Java

1. 访问 [Java 下载页面](https://www.java.com/download/)
2. 下载并安装 Java 17+
3. 验证安装：在命令提示符输入 `java -version`

### 3. 使用开服器

1. 双击运行 `start.bat`
2. 按照菜单提示操作

## 使用方法

### 命令行模式（默认）

运行 `start.bat` 后进入命令行界面：

```
==================================================
        MC 一键开服器 - 主菜单
==================================================
1. 创建新服务器配置
2. 下载服务器核心
3. 生成配置文件
4. 启动服务器
5. 停止服务器
6. 查看服务器状态
7. 修改配置
8. 退出
==================================================
```

### 图形界面模式

运行以下命令启动图形界面：

```bash
python main.py --gui
```

或直接修改 `start.bat`，将 `python main.py` 改为 `python main.py --gui`

## 配置说明

### 服务器类型

- **vanilla**: 官方原版服务器
- **paper**: Paper 高性能服务端（推荐）
- **spigot**: Spigot 服务端
- **forge**: Forge 模组服务端
- **fabric**: Fabric 模组服务端

### 主要配置项

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| 服务器名称 | 服务器显示名称 | MyServer |
| 服务器类型 | 服务端类型 | paper |
| Minecraft 版本 | 游戏版本 | 1.20.4 |
| 最大玩家数 | 同时在线人数上限 | 20 |
| 难度 | 游戏难度 | normal |
| 游戏模式 | 默认游戏模式 | survival |
| 内存分配 | 服务器可用内存 (MB) | 2048 |
| 端口 | 服务器监听端口 | 25565 |

## 文件结构

```
├── start.bat           # Windows 启动脚本
├── main.py             # 主程序入口
├── src/
│   ├── config.py       # 配置管理模块
│   ├── server.py       # 服务器管理模块
│   └── ui.py           # 用户界面模块
├── server_config.json  # 服务器配置文件（自动生成）
└── server/             # 服务器目录（自动生成）
    ├── eula.txt
    ├── server.properties
    └── *.jar           # 服务器核心文件
```

## 常见问题

### Q: 提示"未检测到 Python"
A: 请确保已正确安装 Python，并将 Python 添加到系统 PATH 环境变量中。

### Q: 提示"未找到 Java"
A: Minecraft 服务器需要 Java 运行环境，请安装 Java 17 或更高版本。

### Q: 下载服务器核心失败
A: 检查网络连接，或尝试手动下载服务器核心文件放到 `server` 目录中。

### Q: 服务器启动后立即关闭
A: 检查是否同意了 EULA 协议（eula.txt 中的 eula=true）。

### Q: 端口被占用
A: 修改配置中的端口号，或使用 `netstat -ano | findstr 25565` 查找占用端口的程序。

## 注意事项

1. 首次运行会自动创建配置文件和服务器目录
2. 下载服务器核心需要稳定的网络连接
3. 建议为服务器分配至少 2GB 内存
4. 如需外网访问，需要在路由器中设置端口转发
5. 定期备份服务器数据和配置文件

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题或建议，请提交 Issue。

---

**感谢使用 MC 一键开服器！**
