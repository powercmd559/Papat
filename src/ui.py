#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用户界面模块 - 支持命令行和图形界面
User Interface Module - CLI and GUI Support
"""

import sys
from typing import Optional, Callable
from pathlib import Path

# 导入核心模块
sys.path.insert(0, str(Path(__file__).parent))
from config import ConfigManager, ServerConfig
from server import ServerManager, ServerType


class CLIInterface:
    """命令行界面"""
    
    def __init__(self):
        self.config_manager = ConfigManager()
        self.server_manager = ServerManager()
    
    def show_menu(self):
        """显示主菜单"""
        print("\n" + "="*50)
        print("     MC 一键开服器 - Windows 版本")
        print("="*50)
        print("1. 创建新服务器")
        print("2. 配置服务器")
        print("3. 下载服务器核心")
        print("4. 启动服务器")
        print("5. 停止服务器")
        print("6. 查看服务器状态")
        print("7. 发送控制台命令")
        print("8. 退出")
        print("="*50)
    
    def create_server(self):
        """创建新服务器"""
        print("\n--- 创建新服务器 ---")
        name = input("服务器名称 [My Minecraft Server]: ").strip()
        if not name:
            name = "My Minecraft Server"
        
        config = ServerConfig(server_name=name)
        self.config_manager.save_config(config)
        self.config_manager.generate_server_properties(config)
        print(f"✓ 服务器配置已创建：{name}")
    
    def configure_server(self):
        """配置服务器"""
        print("\n--- 配置服务器 ---")
        config = self.config_manager.load_config()
        
        print(f"\n当前配置:")
        print(f"  服务器名称：{config.server_name}")
        print(f"  最大玩家数：{config.max_players}")
        print(f"  游戏模式：{config.game_mode}")
        print(f"  难度：{config.difficulty}")
        print(f"  端口：{config.server_port}")
        
        print("\n修改配置 (直接回车跳过):")
        
        max_players = input(f"最大玩家数 [{config.max_players}]: ").strip()
        if max_players:
            config.max_players = int(max_players)
        
        game_mode = input(f"游戏模式 (survival/creative/adventure) [{config.game_mode}]: ").strip()
        if game_mode:
            config.game_mode = game_mode
        
        difficulty = input(f"难度 (peaceful/easy/normal/hard) [{config.difficulty}]: ").strip()
        if difficulty:
            config.difficulty = difficulty
        
        port = input(f"端口 [{config.server_port}]: ").strip()
        if port:
            config.server_port = int(port)
        
        self.config_manager.save_config(config)
        self.config_manager.generate_server_properties(config)
        print("✓ 配置已保存")
    
    def download_server_core(self):
        """下载服务器核心"""
        print("\n--- 下载服务器核心 ---")
        print("\n选择服务器类型:")
        print("1. Vanilla (官方原版)")
        print("2. Paper (高性能)")
        print("3. Spigot")
        print("4. Forge (模组)")
        print("5. Fabric (模组)")
        
        choice = input("\n请选择 [1]: ").strip() or "1"
        type_map = {
            "1": ServerType.VANILLA,
            "2": ServerType.PAPER,
            "3": ServerType.SPIGOT,
            "4": ServerType.FORGE,
            "5": ServerType.FABRIC,
        }
        server_type = type_map.get(choice, ServerType.VANILLA)
        
        versions = self.server_manager.downloader.get_available_versions(server_type)
        print(f"\n可用版本：{', '.join(versions)}")
        version = input(f"选择版本 [{versions[0]}]: ").strip() or versions[0]
        
        print(f"\n开始下载 {server_type.value} {version}...")
        result = self.server_manager.downloader.download_server(server_type, version)
        if result:
            print(f"✓ 下载完成：{result}")
        else:
            print("✗ 下载失败")
    
    def start_server(self):
        """启动服务器"""
        print("\n--- 启动服务器 ---")
        memory = input("分配内存 (MB) [2048]: ").strip() or "2048"
        
        if self.server_manager.start_server(memory_mb=int(memory)):
            print("✓ 服务器启动成功")
            print("提示：在服务器中输入 'stop' 停止服务器")
        else:
            print("✗ 服务器启动失败")
    
    def stop_server(self):
        """停止服务器"""
        print("\n--- 停止服务器 ---")
        self.server_manager.stop_server()
    
    def show_status(self):
        """显示服务器状态"""
        print("\n--- 服务器状态 ---")
        if self.server_manager.is_server_running():
            print("状态：运行中 ✓")
        else:
            print("状态：已停止")
        
        config = self.config_manager.get_config()
        if config:
            print(f"服务器名称：{config.server_name}")
            print(f"端口：{config.server_port}")
            print(f"最大玩家数：{config.max_players}")
    
    def send_command(self):
        """发送控制台命令"""
        print("\n--- 发送控制台命令 ---")
        if not self.server_manager.is_server_running():
            print("服务器未运行")
            return
        
        cmd = input("输入命令 (或输入 'quit' 返回): ").strip()
        while cmd.lower() != 'quit':
            if self.server_manager.send_command(cmd):
                print("✓ 命令已发送")
            else:
                print("✗ 命令发送失败")
            cmd = input("输入命令 (或输入 'quit' 返回): ").strip()
    
    def run(self):
        """运行 CLI"""
        print("\n欢迎使用 MC 一键开服器!")
        
        while True:
            self.show_menu()
            choice = input("请选择操作 [1-8]: ").strip()
            
            if choice == "1":
                self.create_server()
            elif choice == "2":
                self.configure_server()
            elif choice == "3":
                self.download_server_core()
            elif choice == "4":
                self.start_server()
            elif choice == "5":
                self.stop_server()
            elif choice == "6":
                self.show_status()
            elif choice == "7":
                self.send_command()
            elif choice == "8":
                if self.server_manager.is_server_running():
                    print("正在停止服务器...")
                    self.server_manager.stop_server()
                print("\n感谢使用，再见!")
                break
            else:
                print("无效的选择，请重试")


class GUIInterface:
    """图形用户界面 (Tkinter)"""
    
    def __init__(self):
        try:
            import tkinter as tk
            from tkinter import ttk, messagebox, scrolledtext
            self.tk = tk
            self.ttk = ttk
            self.messagebox = messagebox
            self.scrolledtext = scrolledtext
        except ImportError as e:
            raise ImportError(
                "Tkinter 不可用。请安装 tkinter:\n"
                "Windows: Python 通常自带 tkinter\n"
                "Linux: sudo apt-get install python3-tk\n"
                "macOS: brew install python-tk"
            ) from e
        
        self.root = tk.Tk()
        self.root.title("MC 一键开服器 - Windows 版本")
        self.root.geometry("800x600")
        
        self.config_manager = ConfigManager()
        self.server_manager = ServerManager()
        
        self._setup_ui()
    
    def _setup_ui(self):
        """设置 UI"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 标题
        title_label = ttk.Label(main_frame, text="MC 一键开服器", 
                                font=("Microsoft YaHei", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # 服务器控制区
        control_frame = ttk.LabelFrame(main_frame, text="服务器控制", padding="10")
        control_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.start_btn = ttk.Button(control_frame, text="启动服务器", 
                                    command=self._on_start_server)
        self.start_btn.grid(row=0, column=0, padx=5, pady=5)
        
        self.stop_btn = ttk.Button(control_frame, text="停止服务器", 
                                   command=self._on_stop_server, state=tk.DISABLED)
        self.stop_btn.grid(row=0, column=1, padx=5, pady=5)
        
        # 状态标签
        self.status_label = ttk.Label(control_frame, text="状态：已停止", 
                                      foreground="red")
        self.status_label.grid(row=0, column=2, padx=20, pady=5)
        
        # 配置区
        config_frame = ttk.LabelFrame(main_frame, text="服务器配置", padding="10")
        config_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(config_frame, text="服务器名称:").grid(row=0, column=0, sticky=tk.W)
        self.server_name_var = tk.StringVar(value="My Minecraft Server")
        ttk.Entry(config_frame, textvariable=self.server_name_var, width=40).grid(row=0, column=1, padx=5)
        
        ttk.Label(config_frame, text="最大玩家数:").grid(row=1, column=0, sticky=tk.W)
        self.max_players_var = tk.StringVar(value="20")
        ttk.Entry(config_frame, textvariable=self.max_players_var, width=10).grid(row=1, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(config_frame, text="游戏模式:").grid(row=2, column=0, sticky=tk.W)
        self.game_mode_var = tk.StringVar(value="survival")
        mode_combo = ttk.Combobox(config_frame, textvariable=self.game_mode_var, 
                                  values=["survival", "creative", "adventure"], width=15)
        mode_combo.grid(row=2, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(config_frame, text="难度:").grid(row=3, column=0, sticky=tk.W)
        self.difficulty_var = tk.StringVar(value="normal")
        diff_combo = ttk.Combobox(config_frame, textvariable=self.difficulty_var,
                                  values=["peaceful", "easy", "normal", "hard"], width=15)
        diff_combo.grid(row=3, column=1, sticky=tk.W, padx=5)
        
        ttk.Label(config_frame, text="端口:").grid(row=4, column=0, sticky=tk.W)
        self.port_var = tk.StringVar(value="25565")
        ttk.Entry(config_frame, textvariable=self.port_var, width=10).grid(row=4, column=1, sticky=tk.W, padx=5)
        
        save_btn = ttk.Button(config_frame, text="保存配置", command=self._on_save_config)
        save_btn.grid(row=5, column=0, columnspan=2, pady=10)
        
        # 日志区
        log_frame = ttk.LabelFrame(main_frame, text="服务器日志", padding="10")
        log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80)
        self.log_text.grid(row=0, column=0)
        
        # 主窗口缩放
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
    
    def _log(self, message: str):
        """添加日志"""
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
    
    def _on_start_server(self):
        """启动服务器按钮事件"""
        self._log("正在启动服务器...")
        if self.server_manager.start_server():
            self.status_label.config(text="状态：运行中", foreground="green")
            self.start_btn.config(state=tk.DISABLED)
            self.stop_btn.config(state=tk.NORMAL)
            self._log("✓ 服务器已启动")
        else:
            self._log("✗ 启动失败")
    
    def _on_stop_server(self):
        """停止服务器按钮事件"""
        self._log("正在停止服务器...")
        self.server_manager.stop_server()
        self.status_label.config(text="状态：已停止", foreground="red")
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self._log("✓ 服务器已停止")
    
    def _on_save_config(self):
        """保存配置按钮事件"""
        try:
            config = ServerConfig(
                server_name=self.server_name_var.get(),
                max_players=int(self.max_players_var.get()),
                game_mode=self.game_mode_var.get(),
                difficulty=self.difficulty_var.get(),
                server_port=int(self.port_var.get())
            )
            self.config_manager.save_config(config)
            self.config_manager.generate_server_properties(config)
            self._log("✓ 配置已保存")
            messagebox.showinfo("成功", "配置已保存!")
        except Exception as e:
            self._log(f"✗ 保存配置失败：{e}")
            messagebox.showerror("错误", f"保存配置失败：{e}")
    
    def run(self):
        """运行 GUI"""
        self._log("欢迎使用 MC 一键开服器!")
        self.root.mainloop()


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="MC 一键开服器")
    parser.add_argument("--gui", action="store_true", help="使用图形界面")
    parser.add_argument("--cli", action="store_true", help="使用命令行界面（默认）")
    args = parser.parse_args()
    
    if args.gui:
        app = GUIInterface()
        app.run()
    else:
        cli = CLIInterface()
        cli.run()


if __name__ == "__main__":
    main()
