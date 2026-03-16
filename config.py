#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Config - 配置文件管理
"""

import json
import os


DEFAULT_CONFIG = {
    "language": "zh",
    "daily_reminder": "09:00",
    "username": "善意行者",
    "notifications": True,
    "theme": "default"
}


def load_config(config_file="config.json"):
    """加载配置"""
    if os.path.exists(config_file):
        with open(config_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    return DEFAULT_CONFIG.copy()


def save_config(config, config_file="config.json"):
    """保存配置"""
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


def get_config_value(key, default=None):
    """获取配置值"""
    config = load_config()
    return config.get(key, default)


def set_config_value(key, value):
    """设置配置值"""
    config = load_config()
    config[key] = value
    save_config(config)
