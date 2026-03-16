#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AchievementSystem - 成就系统
管理用户的成就徽章
"""

import json
import os


class AchievementSystem:
    """成就系统类"""
    
    def __init__(self):
        self.achievements_file = "achievements.json"
        self.achievements = self._init_achievements()
        self.unlocked = self._load_unlocked()
    
    def _init_achievements(self):
        """初始化成就列表"""
        return [
            {
                "id": "first_kindness",
                "name": "🌱 善意萌芽",
                "description": "完成第一个善意行动",
                "condition": 1,
                "icon": "🌱"
            },
            {
                "id": "week_streak",
                "name": "🌿 善意成长",
                "description": "持续行善一周",
                "condition": 7,
                "icon": "🌿"
            },
            {
                "id": "month_kindness",
                "name": "🌳 善意之树",
                "description": "坚持一个月",
                "condition": 30,
                "icon": "🌳"
            },
            {
                "id": "hundred_kindness",
                "name": "🌟 善意之星",
                "description": "完成 100 次善意",
                "condition": 100,
                "icon": "🌟"
            },
            {
                "id": "seven_days",
                "name": "🔥 连续七天",
                "description": "连续七天行善",
                "condition": 7,
                "icon": "🔥",
                "type": "streak"
            },
            {
                "id": "helper",
                "name": "🤝 热心助人",
                "description": "完成 50 次善意",
                "condition": 50,
                "icon": "🤝"
            },
            {
                "id": "social_hero",
                "name": "🌍 社会英雄",
                "description": "完成 200 次善意",
                "condition": 200,
                "icon": "🌍"
            },
            {
                "id": "legend",
                "name": "👑 善意传奇",
                "description": "完成 365 次善意",
                "condition": 365,
                "icon": "👑"
            },
            {
                "id": "early_bird",
                "name": "🌅 早起鸟儿",
                "description": "在早上 8 点前完成善意",
                "condition": 1,
                "icon": "🌅",
                "type": "special"
            },
            {
                "id": "night_owl",
                "name": "🌙 夜猫子",
                "description": "在晚上 10 点后完成善意",
                "condition": 1,
                "icon": "🌙",
                "type": "special"
            }
        ]
    
    def _load_unlocked(self):
        """加载已解锁成就"""
        if os.path.exists(self.achievements_file):
            with open(self.achievements_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _save_unlocked(self):
        """保存已解锁成就"""
        with open(self.achievements_file, 'w', encoding='utf-8') as f:
            json.dump(self.unlocked, f, ensure_ascii=False, indent=2)
    
    def check_and_unlock(self, count, streak=0):
        """检查并解锁成就"""
        new_unlocked = []
        
        for ach in self.achievements:
            if ach["id"] in self.unlocked:
                continue
            
            unlocked = False
            
            if ach.get("type") == "streak":
                unlocked = streak >= ach["condition"]
            elif ach.get("type") == "special":
                # 特殊成就需要特殊处理，这里简化
                continue
            else:
                unlocked = count >= ach["condition"]
            
            if unlocked:
                self.unlocked.append(ach["id"])
                new_unlocked.append(ach["name"])
        
        if new_unlocked:
            self._save_unlocked()
        
        return new_unlocked
    
    def get_all_achievements(self):
        """获取所有成就状态"""
        result = []
        for ach in self.achievements:
            result.append({
                "id": ach["id"],
                "name": ach["name"],
                "description": ach["description"],
                "icon": ach["icon"],
                "unlocked": ach["id"] in self.unlocked,
                "condition": ach["condition"]
            })
        return result
    
    def get_unlocked_count(self):
        """获取已解锁成就数量"""
        return len(self.unlocked)
    
    def get_unlocked_achievements(self):
        """获取已解锁成就列表"""
        return [ach for ach in self.achievements if ach["id"] in self.unlocked]
    
    def get_progress(self, count):
        """获取进度信息"""
        total = len(self.achievements)
        unlocked = self.get_unlocked_count()
        next_ach = None
        
        for ach in sorted(self.achievements, key=lambda x: x["condition"]):
            if ach["id"] not in self.unlocked and ach.get("type") != "special":
                remaining = max(0, ach["condition"] - count)
                next_ach = {
                    "name": ach["name"],
                    "remaining": remaining
                }
                break
        
        return {
            "total": total,
            "unlocked": unlocked,
            "progress": f"{unlocked}/{total}",
            "next": next_ach
        }
