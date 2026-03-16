#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KindnessDiary - 善意日记管理
记录用户的善意行动历史
"""

import json
import os
from datetime import datetime


class KindnessDiary:
    """善意日记类"""
    
    def __init__(self):
        self.diary_file = "kindness_diary.json"
        self.entries = self._load_diary()
    
    def _load_diary(self):
        """加载日记"""
        if os.path.exists(self.diary_file):
            with open(self.diary_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []
    
    def _save_diary(self):
        """保存日记"""
        with open(self.diary_file, 'w', encoding='utf-8') as f:
            json.dump(self.entries, f, ensure_ascii=False, indent=2)
    
    def add_entry(self, text, date=None):
        """添加一条记录"""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        entry = {
            "date": date,
            "text": text,
            "timestamp": datetime.now().isoformat()
        }
        
        self.entries.append(entry)
        self._save_diary()
        return entry
    
    def get_history(self, days=7):
        """获取最近的历史记录"""
        if not self.entries:
            return []
        
        cutoff = datetime.now() - timedelta(days=days)
        recent = []
        
        for entry in reversed(self.entries):
            entry_date = datetime.strptime(entry["date"], "%Y-%m-%d")
            if entry_date >= cutoff:
                recent.append(entry)
            if len(recent) >= days * 3:  # 最多返回每天 3 条
                break
        
        return recent
    
    def get_count(self):
        """获取总记录数"""
        return len(self.entries)
    
    def get_first_date(self):
        """获取第一条记录的日期"""
        if self.entries:
            return self.entries[0]["date"]
        return None
    
    def get_last_date(self):
        """获取最后一条记录的日期"""
        if self.entries:
            return self.entries[-1]["date"]
        return None
    
    def get_streak(self):
        """获取连续天数"""
        if not self.entries:
            return 0
        
        dates = sorted(set(e["date"] for e in self.entries), reverse=True)
        streak = 1
        
        for i in range(1, len(dates)):
            prev = datetime.strptime(dates[i-1], "%Y-%m-%d")
            curr = datetime.strptime(dates[i], "%Y-%m-%d")
            
            if (prev - curr).days == 1:
                streak += 1
            else:
                break
        
        return streak
    
    def get_by_date(self, date):
        """获取指定日期的记录"""
        return [e for e in self.entries if e["date"] == date]
    
    def delete_entry(self, index):
        """删除指定记录"""
        if 0 <= index < len(self.entries):
            deleted = self.entries.pop(index)
            self._save_diary()
            return deleted
        return None
    
    def get_monthly_stats(self, year=None, month=None):
        """获取月度统计"""
        now = datetime.now()
        if year is None:
            year = now.year
        if month is None:
            month = now.month
        
        prefix = f"{year}-{month:02d}"
        monthly = [e for e in self.entries if e["date"].startswith(prefix)]
        
        return {
            "count": len(monthly),
            "entries": monthly
        }
