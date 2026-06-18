# -*- coding: utf-8 -*-
"""
User Interface Module
Provides both CLI and GUI interaction modes
"""

import sys
import os

# Ensure sibling modules can be imported
sys.path.insert(0, os.path.dirname(__file__))

from config import ServerConfig, ConfigManager
from server import ServerManager


def print_menu():
    """Print main menu"""
    print("\n" + "=" * 50)
    print("        MC Server Launcher - Main Menu")
    print("=" * 50)
    print("1. Create new server configuration")
    print("2. Download server core")
    print("3. Generate configuration files")
    print("4. Start server")
    print("5. Stop server")
    print("6. View server status")
    print("7. Modify configuration")
    print("8. Exit")
    print("=" * 50)


def input_with_default(prompt: str, default):
    """Input function with default value"""
    try:
        value = input(f"{prompt} [{default}]: ").strip()
        return value if value else str(default)
    except EOFError:
        return str(default)


def create_config_cli(config_manager: ConfigManager) -> ServerConfig:
    """Create configuration via CLI"""
    print("\n--- Create New Server Configuration ---")
    
    config = ServerConfig()
    
    config.server_name = input_with_default("Server name", config.server_name)
    
    print("\nAvailable server types: vanilla, paper, spigot, forge, fabric")
    config.server_type = input_with_default("Server type", config.server_type)
    
    config.minecraft_version = input_with_default("Minecraft version", config.minecraft_version)
    
    config.max_players = int(input_with_default("Max players", config.max_players))
    
    print("\nAvailable difficulties: peaceful, easy, normal, hard")
    config.difficulty = input_with_default("Difficulty", config.difficulty)
    
    print("\nAvailable game modes: survival, creative, adventure")
    config.game_mode = input_with_default("Game mode", config.game_mode)
    
    config.allow_cheats = input_with_default("Allow cheats (true/false)", str(config.allow_cheats).lower()) == "true"
    config.enable_command_block = input_with_default("Enable command blocks (true/false)", str(config.enable_command_block).lower()) == "true"
    config.pvp_enabled = input_with_default("Enable PVP (true/false)", str(config.pvp_enabled).lower()) == "true"
    
    config.view_distance = int(input_with_default("View distance", config.view_distance))
    config.ram_mb = int(input_with_default("Memory allocation (MB)", config.ram_mb))
    config.port = int(input_with_default("Server port", config.port))
    
    # Validate configuration
    is_valid, errors = config_manager.validate(config)
    if not is_valid:
        print("\n[Warning] Configuration has the following issues:")
        for error in errors:
            print(f"  - {error}")
        choice = input("Do you want to save anyway? (y/n): ").strip().lower()
        if choice != 'y':
            return None
    
    # Save configuration
    if config_manager.save(config):
        print(f"\n[Success] Configuration saved to server_config.json")
        return config
    else:
        print("\n[Error] Failed to save configuration")
        return None


def download_server_cli(config: ServerConfig, server_manager: ServerManager):
    """Download server via CLI"""
    if not config:
        print("[Error] Please create a configuration first")
        return
    
    def progress(downloaded, total):
        percent = (downloaded / total) * 100 if total > 0 else 0
        bar_length = 30
        filled = int(bar_length * downloaded // total) if total > 0 else 0
        bar = '#' * filled + '-' * (bar_length - filled)
        print(f'\r[{bar}] {percent:.1f}%', end='', flush=True)
    
    print("\nDownloading server core...")
    if server_manager.download_server(config, progress):
        print("\n[Success] Download complete!")
        
        # Auto-generate EULA
        if server_manager.generate_eula():
            print("[Success] EULA agreement generated")
        
        # Auto-generate server.properties
        if server_manager.generate_server_properties(config):
            print("[Success] Server configuration file generated")
    else:
        print("\n[Failed] Download failed")


def start_server_cli(config: ServerConfig, server_manager: ServerManager):
    """Start server via CLI"""
    if not config:
        print("[Error] Please create a configuration first")
        return
    
    if server_manager.is_running():
        print("[Info] Server is already running")
        return
    
    if server_manager.start_server(config):
        print("\nServer Console Output (Ctrl+C to return to menu):")
        print("-" * 50)
        try:
            # Read and display server output
            while server_manager.is_running():
                line = server_manager.process.stdout.readline()
                if line:
                    print(line, end='')
        except KeyboardInterrupt:
            print("\n\n[Info] Returning to main menu")


def modify_config_cli(config_manager: ConfigManager, config: ServerConfig) -> ServerConfig:
    """Modify configuration via CLI"""
    if not config:
        print("[Error] Please create a configuration first")
        return None
    
    print("\n--- Modify Configuration ---")
    print(f"Current configuration:")
    print(f"  Server name: {config.server_name}")
    print(f"  Server type: {config.server_type}")
    print(f"  Minecraft version: {config.minecraft_version}")
    print(f"  Max players: {config.max_players}")
    print(f"  Memory allocation: {config.ram_mb}MB")
    print(f"  Port: {config.port}")
    
    print("\nWhich item would you like to modify? (Enter number or press Enter to keep)")
    print("1. Server name")
    print("2. Server type")
    print("3. Minecraft version")
    print("4. Max players")
    print("5. Memory allocation")
    print("6. Port")
    print("0. Back")
    
    choice = input("Selection: ").strip()
    
    if choice == "1":
        config.server_name = input(f"New name [{config.server_name}]: ").strip() or config.server_name
    elif choice == "2":
        config.server_type = input(f"New type [{config.server_type}]: ").strip() or config.server_type
    elif choice == "3":
        config.minecraft_version = input(f"New version [{config.minecraft_version}]: ").strip() or config.minecraft_version
    elif choice == "4":
        val = input(f"New max players [{config.max_players}]: ").strip()
        config.max_players = int(val) if val else config.max_players
    elif choice == "5":
        val = input(f"New memory (MB) [{config.ram_mb}]: ").strip()
        config.ram_mb = int(val) if val else config.ram_mb
    elif choice == "6":
        val = input(f"New port [{config.port}]: ").strip()
        config.port = int(val) if val else config.port
    elif choice == "0":
        return config
    else:
        print("Invalid selection")
        return config
    
    # Save modifications
    if config_manager.save(config):
        print("[Success] Configuration updated")
    
    return config


def run_cli():
    """Run command-line interface"""
    config_manager = ConfigManager()
    server_manager = ServerManager()
    config = config_manager.load()
    
    print("\nWelcome to MC Server Launcher!")
    print("Existing configuration detected and loaded." if config else "No configuration found, using defaults.")
    
    while True:
        print_menu()
        choice = input("Select operation (1-8): ").strip()
        
        if choice == "1":
            new_config = create_config_cli(config_manager)
            if new_config:
                config = new_config
        elif choice == "2":
            download_server_cli(config, server_manager)
        elif choice == "3":
            if config:
                if server_manager.generate_eula():
                    print("[Success] EULA generated")
                if server_manager.generate_server_properties(config):
                    print("[Success] server.properties generated")
            else:
                print("[Error] Please create a configuration first")
        elif choice == "4":
            start_server_cli(config, server_manager)
        elif choice == "5":
            if server_manager.stop_server():
                print("[Success] Server stopped")
        elif choice == "6":
            if server_manager.is_running():
                print("\nServer status: Running")
                jar = server_manager.get_server_jar()
                if jar:
                    print(f"Core file: {jar}")
            else:
                print("\nServer status: Not running")
        elif choice == "7":
            config = modify_config_cli(config_manager, config) or config
        elif choice == "8":
            if server_manager.is_running():
                confirm = input("Server is running. Are you sure you want to exit? (y/n): ").strip().lower()
                if confirm == 'y':
                    server_manager.stop_server()
                    break
            else:
                break
        else:
            print("Invalid selection, please enter 1-8")
    
    print("\nThank you for using MC Server Launcher, goodbye!")


def run_gui():
    """Run graphical interface (if available)"""
    try:
        import tkinter as tk
        from tkinter import ttk, messagebox
        
        class MCServerGUI:
            def __init__(self, root):
                self.root = root
                self.root.title("MC Server Launcher")
                self.root.geometry("600x500")
                
                self.config_manager = ConfigManager()
                self.server_manager = ServerManager()
                self.config = self.config_manager.load()
                
                self.setup_ui()
            
            def setup_ui(self):
                # Title
                title = ttk.Label(self.root, text="MC Server Launcher", font=("Arial", 16, "bold"))
                title.pack(pady=10)
                
                # Configuration frame
                config_frame = ttk.LabelFrame(self.root, text="Server Configuration", padding=10)
                config_frame.pack(fill="x", padx=10, pady=5)
                
                # Server name
                ttk.Label(config_frame, text="Server name:").grid(row=0, column=0, sticky="w")
                self.name_var = tk.StringVar(value=self.config.server_name)
                ttk.Entry(config_frame, textvariable=self.name_var, width=30).grid(row=0, column=1, padx=5)
                
                # Server type
                ttk.Label(config_frame, text="Server type:").grid(row=1, column=0, sticky="w")
                self.type_var = tk.StringVar(value=self.config.server_type)
                type_combo = ttk.Combobox(config_frame, textvariable=self.type_var, values=["vanilla", "paper", "spigot", "forge", "fabric"])
                type_combo.grid(row=1, column=1, padx=5)
                
                # Version
                ttk.Label(config_frame, text="Minecraft version:").grid(row=2, column=0, sticky="w")
                self.version_var = tk.StringVar(value=self.config.minecraft_version)
                ttk.Entry(config_frame, textvariable=self.version_var, width=30).grid(row=2, column=1, padx=5)
                
                # Max players
                ttk.Label(config_frame, text="Max players:").grid(row=3, column=0, sticky="w")
                self.players_var = tk.StringVar(value=str(self.config.max_players))
                ttk.Entry(config_frame, textvariable=self.players_var, width=30).grid(row=3, column=1, padx=5)
                
                # Memory
                ttk.Label(config_frame, text="Memory (MB):").grid(row=4, column=0, sticky="w")
                self.ram_var = tk.StringVar(value=str(self.config.ram_mb))
                ttk.Entry(config_frame, textvariable=self.ram_var, width=30).grid(row=4, column=1, padx=5)
                
                # Port
                ttk.Label(config_frame, text="Port:").grid(row=5, column=0, sticky="w")
                self.port_var = tk.StringVar(value=str(self.config.port))
                ttk.Entry(config_frame, textvariable=self.port_var, width=30).grid(row=5, column=1, padx=5)
                
                # Button frame
                btn_frame = ttk.Frame(self.root)
                btn_frame.pack(pady=10)
                
                ttk.Button(btn_frame, text="Save Configuration", command=self.save_config).pack(side="left", padx=5)
                ttk.Button(btn_frame, text="Download Core", command=self.download_core).pack(side="left", padx=5)
                ttk.Button(btn_frame, text="Start Server", command=self.start_server).pack(side="left", padx=5)
                ttk.Button(btn_frame, text="Stop Server", command=self.stop_server).pack(side="left", padx=5)
                
                # Status label
                self.status_var = tk.StringVar(value="Status: Ready")
                status_label = ttk.Label(self.root, textvariable=self.status_var, foreground="green")
                status_label.pack(pady=5)
                
                # Log area
                log_frame = ttk.LabelFrame(self.root, text="Log", padding=5)
                log_frame.pack(fill="both", expand=True, padx=10, pady=5)
                
                self.log_text = tk.Text(log_frame, height=10, state="disabled")
                self.log_text.pack(fill="both", expand=True)
            
            def log(self, message):
                self.log_text.config(state="normal")
                self.log_text.insert("end", message + "\n")
                self.log_text.see("end")
                self.log_text.config(state="disabled")
            
            def save_config(self):
                try:
                    self.config.server_name = self.name_var.get()
                    self.config.server_type = self.type_var.get()
                    self.config.minecraft_version = self.version_var.get()
                    self.config.max_players = int(self.players_var.get())
                    self.config.ram_mb = int(self.ram_var.get())
                    self.config.port = int(self.port_var.get())
                    
                    if self.config_manager.save(self.config):
                        self.log("[Success] Configuration saved")
                        self.status_var.set("Status: Configuration saved")
                    else:
                        self.log("[Error] Save failed")
                except ValueError as e:
                    messagebox.showerror("Error", f"Please enter valid numbers: {e}")
            
            def download_core(self):
                self.save_config()
                self.log("Downloading server core...")
                self.status_var.set("Status: Downloading...")
                
                if self.server_manager.download_server(self.config):
                    self.log("[Success] Download complete")
                    self.server_manager.generate_eula()
                    self.server_manager.generate_server_properties(self.config)
                    self.status_var.set("Status: Download complete")
                else:
                    self.log("[Failed] Download failed")
                    self.status_var.set("Status: Download failed")
            
            def start_server(self):
                if self.server_manager.is_running():
                    messagebox.showwarning("Warning", "Server is already running")
                    return
                
                self.save_config()
                if self.server_manager.start_server(self.config):
                    self.log("[Success] Server started")
                    self.status_var.set("Status: Running")
                else:
                    self.log("[Failed] Failed to start")
                    self.status_var.set("Status: Failed to start")
            
            def stop_server(self):
                if self.server_manager.stop_server():
                    self.log("[Success] Server stopped")
                    self.status_var.set("Status: Stopped")
        
        root = tk.Tk()
        app = MCServerGUI(root)
        root.mainloop()
        
    except ImportError:
        print("[Info] tkinter not available, switching to CLI mode")
        run_cli()


def main():
    """Main function"""
    # Check if GUI mode is requested
    if len(sys.argv) > 1 and sys.argv[1] == "--gui":
        run_gui()
    else:
        # Default to CLI
        run_cli()


if __name__ == "__main__":
    main()
