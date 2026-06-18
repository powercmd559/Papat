# -*- coding: utf-8 -*-
"""
MC Server Launcher - Main Entry Point
Supports both CLI and GUI modes
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from ui import main

if __name__ == '__main__':
    main()
