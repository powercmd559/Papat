# -*- coding: utf-8 -*-
"""
Configuration Management Module
Responsible for reading, saving, and validating server configuration
"""

import json
import os
from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class ServerConfig:
    """Server configuration data class"""
    server_name: str = "MyServer"
    server_type: str = "paper"  # vanilla, paper, spigot, forge, fabric
    minecraft_version: str = "1.20.4"
    max_players: int = 20
    difficulty: str = "normal"  # peaceful, easy, normal, hard
    game_mode: str = "survival"  # survival, creative, adventure
    allow_cheats: bool = False
    enable_command_block: bool = False
    pvp_enabled: bool = True
    view_distance: int = 10
    ram_mb: int = 2048
    port: int = 25565
    ip_binding: str = "0.0.0.0"
    
    def to_dict(self) -> dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'ServerConfig':
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


class ConfigManager:
    """Configuration manager"""
    
    def __init__(self, config_path: str = "server_config.json"):
        self.config_path = config_path
        self.config: Optional[ServerConfig] = None
    
    def load(self) -> ServerConfig:
        """Load configuration file"""
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.config = ServerConfig.from_dict(data)
                    return self.config
            except (json.JSONDecodeError, IOError) as e:
                print(f"[Warning] Failed to load config file: {e}, using defaults")
        
        # Use default configuration
        self.config = ServerConfig()
        return self.config
    
    def save(self, config: Optional[ServerConfig] = None) -> bool:
        """Save configuration file"""
        if config is None:
            config = self.config
        
        if config is None:
            return False
        
        try:
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(config.to_dict(), f, indent=2, ensure_ascii=False)
            return True
        except IOError as e:
            print(f"[Error] Failed to save config file: {e}")
            return False
    
    def validate(self, config: ServerConfig) -> tuple[bool, list[str]]:
        """Validate configuration"""
        errors = []
        
        if not config.server_name.strip():
            errors.append("Server name cannot be empty")
        
        if config.max_players < 1 or config.max_players > 100:
            errors.append("Max players must be between 1-100")
        
        if config.port < 1 or config.port > 65535:
            errors.append("Port must be between 1-65535")
        
        if config.ram_mb < 512:
            errors.append("Memory allocation must be at least 512MB")
        
        valid_types = ["vanilla", "paper", "spigot", "forge", "fabric"]
        if config.server_type not in valid_types:
            errors.append(f"Server type must be one of: {', '.join(valid_types)}")
        
        valid_difficulties = ["peaceful", "easy", "normal", "hard"]
        if config.difficulty not in valid_difficulties:
            errors.append(f"Difficulty must be one of: {', '.join(valid_difficulties)}")
        
        valid_game_modes = ["survival", "creative", "adventure"]
        if config.game_mode not in valid_game_modes:
            errors.append(f"Game mode must be one of: {', '.join(valid_game_modes)}")
        
        return len(errors) == 0, errors
