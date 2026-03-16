#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RandomKindness - 随机善意生成器
每天一个小善意，让世界更美好
"""

import random
import json
import os
from datetime import datetime, timedelta
from kindness_db import KindnessDatabase
from diary import KindnessDiary
from achievements import AchievementSystem


class RandomKindness:
    """随机善意生成器主类"""
    
    def __init__(self):
        self.db = KindnessDatabase()
        self.diary = KindnessDiary()
        self.achievements = AchievementSystem()
        self.config_file = "config.json"
        self.load_config()
    
    def load_config(self):
        """加载配置文件"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "language": "zh",
                "daily_reminder": "09:00",
                "username": "善意行者"
            }
            self.save_config()
    
    def save_config(self):
        """保存配置文件"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
    
    def get_today_kindness(self):
        """获取今日善意建议"""
        today = datetime.now().strftime("%Y-%m-%d")
        seed = sum(int(d) for d in today.replace("-", ""))
        random.seed(seed)
        
        kindness = self.db.get_random_kindness()
        return kindness
    
    def get_random_kindness(self):
        """随机获取一个善意建议"""
        return self.db.get_random_kindness()
    
    def complete_kindness(self, kindness_text):
        """标记善意为完成"""
        self.diary.add_entry(kindness_text)
        return self.achievements.check_and_unlock(self.diary.get_count())
    
    def show_history(self, days=7):
        """显示历史记录"""
        return self.diary.get_history(days)
    
    def show_achievements(self):
        """显示成就"""
        return self.achievements.get_all_achievements()
    
    def show_stats(self):
        """显示统计信息"""
        total = self.diary.get_count()
        achievements = self.achievements.get_unlocked_count()
        
        return {
            "total_kindness": total,
            "achievements_unlocked": achievements,
            "first_date": self.diary.get_first_date(),
            "last_date": self.diary.get_last_date()
        }
    
    def print_kindness_card(self, kindness, title="今日善意建议"):
        """打印善意卡片"""
        date = datetime.now().strftime("%Y-%m-%d")
        
        print("╔" + "═" * 62 + "╗")
        print(f"║  🌟 {title} ({date:18})                            ║")
        print("╠" + "═" * 62 + "╣")
        print("║" + " " * 62 + "║")
        
        # 格式化建议文本
        text = kindness["text"]
        if len(text) > 50:
            lines = [text[i:i+50] for i in range(0, len(text), 50)]
            for line in lines:
                print(f"║  💡 {line:<56}║")
        else:
            print(f"║  💡 {text:<56}║")
        
        print("║" + " " * 62 + "║")
        print(f"║  难度：{'⭐' * kindness['difficulty']}{'☆' * (5 - kindness['difficulty']):<42}║")
        print(f"║  预计时间：{kindness['time']}分钟{' ' * 45}║")
        print(f"║  影响指数：{'❤️' * kindness['impact']}{'☆' * (5 - kindness['impact']):<36}║")
        print("║" + " " * 62 + "║")
        print("╚" + "═" * 62 + "╝")
    
    def run(self):
        """运行主程序"""
        print("\n" + "=" * 64)
        print(" " * 20 + "🌟 RandomKindness 🌟")
        print(" " * 22 + "随机善意生成器")
        print("=" * 64 + "\n")
        
        # 获取今日建议
        today_kindness = self.get_today_kindness()
        self.print_kindness_card(today_kindness)
        
        print("\n📋 命令选项:")
        print("  [1] 获取今日善意建议")
        print("  [2] 随机获取一个建议")
        print("  [3] 标记为已完成")
        print("  [4] 查看历史记录")
        print("  [5] 查看成就")
        print("  [6] 查看统计")
        print("  [0] 退出")
        
        while True:
            choice = input("\n请选择操作 (0-6): ").strip()
            
            if choice == "1":
                today = self.get_today_kindness()
                self.print_kindness_card(today, "今日善意建议")
            
            elif choice == "2":
                random_k = self.get_random_kindness()
                self.print_kindness_card(random_k, "随机善意建议")
            
            elif choice == "3":
                text = input("输入完成的善意内容: ").strip()
                if text:
                    new_achievements = self.complete_kindness(text)
                    print("\n✅ 已记录！继续加油！")
                    if new_achievements:
                        print(f"🏆 解锁新成就：{', '.join(new_achievements)}")
            
            elif choice == "4":
                history = self.show_history()
                print("\n📝 历史记录:")
                for entry in history:
                    print(f"  [{entry['date']}] ✅ {entry['text']}")
            
            elif choice == "5":
                achievements = self.show_achievements()
                print("\n🏅 成就列表:")
                for ach in achievements:
                    status = "🔓" if ach["unlocked"] else "🔒"
                    print(f"  {status} {ach['name']}: {ach['description']}")
            
            elif choice == "6":
                stats = self.show_stats()
                print("\n📊 统计信息:")
                print(f"  总完成数：{stats['total_kindness']}")
                print(f"  解锁成就：{stats['achievements_unlocked']}")
                print(f"  开始日期：{stats['first_date'] or '暂无'}")
                print(f"  最近完成：{stats['last_date'] or '暂无'}")
            
            elif choice == "0":
                print("\n💝 感谢使用 RandomKindness，让世界更美好！\n")
                break
            
            else:
                print("无效选择，请重试。")


if __name__ == "__main__":
    app = RandomKindness()
    app.run()
