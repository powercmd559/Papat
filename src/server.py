#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
服务器下载与管理模块
Server Download and Management
"""

import os
import subprocess
import hashlib
import urllib.request
import urllib.error
from pathlib import Path
from typing import Optional, List, Callable
from enum import Enum


class ServerType(Enum):
    """服务器类型枚举"""
    VANILLA = "vanilla"  # 官方原版
    PAPER = "paper"      # PaperMC
    SPIGOT = "spigot"    # Spigot
    FORGE = "forge"      # Forge
    FABRIC = "fabric"    # Fabric
    BUKKIT = "bukkit"    # Bukkit


class VersionInfo:
    """版本信息"""
    def __init__(self, version: str, url: str, sha1: Optional[str] = None):
        self.version = version
        self.url = url
        self.sha1 = sha1


class ServerDownloader:
    """服务器下载器"""
    
    # 预定义的下载源
    DOWNLOAD_SOURCES = {
        ServerType.VANILLA: "https://launcher.mojang.com/v1/objects",
        ServerType.PAPER: "https://api.papermc.io/v2/projects/paper/versions",
        ServerType.SPIGOT: "https://hub.spigotmc.org/jenkins/job/spigot/",
        ServerType.FORGE: "https://maven.minecraftforge.net/net/minecraftforge/forge/",
        ServerType.FABRIC: "https://meta.fabricmc.net/v2/versions/loader",
    }
    
    def __init__(self, download_dir: str = "server"):
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(parents=True, exist_ok=True)
        self._progress_callback: Optional[Callable[[int, int], None]] = None
    
    def set_progress_callback(self, callback: Callable[[int, int], None]):
        """设置下载进度回调函数"""
        self._progress_callback = callback
    
    def _report_progress(self, current: int, total: int):
        """报告下载进度"""
        if self._progress_callback:
            self._progress_callback(current, total)
    
    def download_file(self, url: str, filename: str) -> bool:
        """下载文件"""
        filepath = self.download_dir / filename
        
        try:
            def hook(count, block_size, total_size):
                downloaded = count * block_size
                if downloaded > total_size:
                    downloaded = total_size
                self._report_progress(downloaded, total_size)
            
            urllib.request.urlretrieve(url, filepath, hook)
            return True
        except Exception as e:
            print(f"下载失败：{e}")
            return False
    
    def verify_file(self, filepath: str, expected_sha1: str) -> bool:
        """验证文件 SHA1"""
        if not Path(filepath).exists():
            return False
        
        sha1_hash = hashlib.sha1()
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                sha1_hash.update(chunk)
        
        return sha1_hash.hexdigest().lower() == expected_sha1.lower()
    
    def get_available_versions(self, server_type: ServerType) -> List[str]:
        """获取可用版本列表（简化版，实际需要调用 API）"""
        # 这里返回示例版本，实际应该调用对应 API
        sample_versions = {
            ServerType.VANILLA: ["1.20.4", "1.20.2", "1.20.1", "1.19.4", "1.18.2"],
            ServerType.PAPER: ["1.20.4", "1.20.2", "1.20.1", "1.19.4", "1.18.2"],
            ServerType.SPIGOT: ["1.20.4", "1.20.2", "1.20.1", "1.19.4", "1.18.2"],
            ServerType.FORGE: ["1.20.4-49.0.3", "1.20.2-48.1.0", "1.20.1-47.2.0"],
            ServerType.FABRIC: ["1.20.4", "1.20.2", "1.20.1", "1.19.4"],
            ServerType.BUKKIT: ["1.20.4", "1.20.2", "1.20.1"],
        }
        return sample_versions.get(server_type, [])
    
    def download_server(self, server_type: ServerType, version: str) -> Optional[str]:
        """下载服务器核心文件"""
        # 简化实现，实际需要构建正确的下载 URL
        filename_map = {
            ServerType.VANILLA: f"server_{version}.jar",
            ServerType.PAPER: f"paper-{version}.jar",
            ServerType.SPIGOT: f"spigot-{version}.jar",
            ServerType.FORGE: f"forge-{version}.jar",
            ServerType.FABRIC: f"fabric-server-{version}.jar",
            ServerType.BUKKIT: f"bukkit-{version}.jar",
        }
        
        filename = filename_map.get(server_type, "server.jar")
        filepath = self.download_dir / filename
        
        # 模拟下载（实际需要真实 URL）
        print(f"正在下载 {server_type.value} {version}...")
        print(f"保存路径：{filepath}")
        
        # 创建空文件作为占位
        filepath.touch()
        
        return str(filepath) if filepath.exists() else None


class ServerManager:
    """服务器管理器"""
    
    def __init__(self, server_dir: str = "server"):
        self.server_dir = Path(server_dir)
        self.server_dir.mkdir(parents=True, exist_ok=True)
        self.downloader = ServerDownloader(server_dir)
        self.process: Optional[subprocess.Popen] = None
    
    def is_server_running(self) -> bool:
        """检查服务器是否运行中"""
        return self.process is not None and self.process.poll() is None
    
    def start_server(self, java_path: str = "java", memory_mb: int = 2048, 
                     jar_file: Optional[str] = None) -> bool:
        """启动服务器"""
        if self.is_server_running():
            print("服务器已在运行中")
            return False
        
        # 查找 jar 文件
        if jar_file is None:
            jar_files = list(self.server_dir.glob("*.jar"))
            if not jar_files:
                print("未找到服务器 jar 文件")
                return False
            jar_file = str(jar_files[0])
        
        # 构建启动命令
        cmd = [
            java_path,
            "-Xmx{}M".format(memory_mb),
            "-Xms{}M".format(memory_mb // 2),
            "-jar", jar_file,
            "nogui"
        ]
        
        try:
            self.process = subprocess.Popen(
                cmd,
                cwd=self.server_dir,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True
            )
            print(f"服务器已启动：{jar_file}")
            return True
        except Exception as e:
            print(f"启动服务器失败：{e}")
            return False
    
    def stop_server(self):
        """停止服务器"""
        if self.process and self.is_server_running():
            try:
                self.process.stdin.write("stop\n")
                self.process.stdin.flush()
                self.process.wait(timeout=30)
                print("服务器已停止")
            except Exception as e:
                print(f"停止服务器时出错：{e}")
                if self.process:
                    self.process.kill()
            finally:
                self.process = None
    
    def send_command(self, command: str) -> bool:
        """发送控制台命令"""
        if not self.is_server_running():
            return False
        
        try:
            self.process.stdin.write(command + "\n")
            self.process.stdin.flush()
            return True
        except Exception as e:
            print(f"发送命令失败：{e}")
            return False
    
    def get_server_log(self, lines: int = 100) -> List[str]:
        """获取服务器日志（简化实现）"""
        log_file = self.server_dir / "logs" / "latest.log"
        if not log_file.exists():
            return []
        
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                all_lines = f.readlines()
                return all_lines[-lines:]
        except Exception:
            return []
