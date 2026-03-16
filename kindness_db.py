#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KindnessDatabase - 善意数据库
包含 100+ 条善意行动建议
"""

import random


class KindnessDatabase:
    """善意数据库类"""
    
    def __init__(self):
        self.kindness_list = self._init_database()
    
    def _init_database(self):
        """初始化善意数据库"""
        return [
            # 对陌生人 (1-20)
            {"text": "给一位陌生人真诚的微笑", "difficulty": 1, "time": 1, "impact": 3},
            {"text": "为后面的人扶住门", "difficulty": 1, "time": 1, "impact": 2},
            {"text": "在电梯里真诚地赞美某人", "difficulty": 2, "time": 2, "impact": 4},
            {"text": "给流浪动物提供食物或水", "difficulty": 2, "time": 10, "impact": 5},
            {"text": "在社交媒体上分享正能量内容", "difficulty": 1, "time": 5, "impact": 3},
            {"text": "给服务员/快递员说声谢谢", "difficulty": 1, "time": 1, "impact": 3},
            {"text": "在公共场所捡起垃圾", "difficulty": 2, "time": 5, "impact": 4},
            {"text": "给迷路的人指路", "difficulty": 2, "time": 5, "impact": 4},
            {"text": "在评论区留下鼓励的话语", "difficulty": 1, "time": 3, "impact": 3},
            {"text": "把购物车推到指定区域", "difficulty": 1, "time": 2, "impact": 2},
            {"text": "给环卫工人递一瓶水", "difficulty": 2, "time": 5, "impact": 5},
            {"text": "在雨天与陌生人共享雨伞", "difficulty": 3, "time": 15, "impact": 5},
            {"text": "帮助老人提重物", "difficulty": 2, "time": 5, "impact": 4},
            {"text": "给街头艺人一些打赏", "difficulty": 2, "time": 2, "impact": 4},
            {"text": "在网络上制止霸凌言论", "difficulty": 3, "time": 10, "impact": 5},
            {"text": "给陌生人让座", "difficulty": 1, "time": 1, "impact": 3},
            {"text": "分享有用的信息给需要的人", "difficulty": 2, "time": 5, "impact": 4},
            {"text": "对保安/保洁人员说辛苦了", "difficulty": 1, "time": 1, "impact": 3},
            {"text": "在雨天开车经过水坑减速", "difficulty": 1, "time": 1, "impact": 3},
            {"text": "给陌生人一个真诚的 compliments", "difficulty": 2, "time": 2, "impact": 4},
            
            # 对家人朋友 (21-40)
            {"text": "给父母打个电话问候", "difficulty": 1, "time": 10, "impact": 5},
            {"text": "给一位许久未联系的朋友发条消息", "difficulty": 2, "time": 5, "impact": 5},
            {"text": "为家人准备一顿饭", "difficulty": 3, "time": 60, "impact": 5},
            {"text": "听朋友倾诉烦恼，给予支持", "difficulty": 2, "time": 30, "impact": 5},
            {"text": "给伴侣一个拥抱", "difficulty": 1, "time": 1, "impact": 4},
            {"text": "帮同事完成一项工作", "difficulty": 3, "time": 30, "impact": 4},
            {"text": "给朋友寄一张手写明信片", "difficulty": 3, "time": 20, "impact": 5},
            {"text": "记住并祝福朋友的生日", "difficulty": 2, "time": 5, "impact": 5},
            {"text": "主动承担家务", "difficulty": 2, "time": 30, "impact": 4},
            {"text": "给家人写一封感谢信", "difficulty": 3, "time": 30, "impact": 5},
            {"text": "陪长辈聊天一小时", "difficulty": 2, "time": 60, "impact": 5},
            {"text": "帮朋友解决一个技术问题", "difficulty": 3, "time": 30, "impact": 4},
            {"text": "为室友/家人买早餐", "difficulty": 2, "time": 15, "impact": 4},
            {"text": "分享一本好书给朋友", "difficulty": 2, "time": 10, "impact": 4},
            {"text": "组织一次朋友聚会", "difficulty": 4, "time": 120, "impact": 5},
            {"text": "给老朋友发张旧照片回忆往昔", "difficulty": 2, "time": 10, "impact": 5},
            {"text": "帮邻居照看宠物/植物", "difficulty": 3, "time": 60, "impact": 4},
            {"text": "给朋友一个意外的惊喜", "difficulty": 3, "time": 30, "impact": 5},
            {"text": "主动和解一段紧张的关系", "difficulty": 4, "time": 30, "impact": 5},
            {"text": "为家人按摩放松", "difficulty": 2, "time": 20, "impact": 4},
            
            # 对社会 (41-60)
            {"text": "向慈善机构捐款", "difficulty": 2, "time": 10, "impact": 5},
            {"text": "参加志愿者活动", "difficulty": 4, "time": 180, "impact": 5},
            {"text": "献血", "difficulty": 3, "time": 60, "impact": 5},
            {"text": "捐赠旧衣物给需要的人", "difficulty": 2, "time": 30, "impact": 5},
            {"text": "在开源项目提交一个 PR", "difficulty": 4, "time": 120, "impact": 4},
            {"text": "分享专业知识帮助他人", "difficulty": 3, "time": 60, "impact": 5},
            {"text": "为公益项目转发宣传", "difficulty": 1, "time": 5, "impact": 3},
            {"text": "参与环保行动（植树/清理）", "difficulty": 4, "time": 180, "impact": 5},
            {"text": "帮助弱势群体找工作", "difficulty": 4, "time": 120, "impact": 5},
            {"text": "为社区做贡献（建议/反馈）", "difficulty": 3, "time": 30, "impact": 4},
            {"text": "捐赠书籍给图书馆/学校", "difficulty": 2, "time": 30, "impact": 5},
            {"text": "支持本地小商家", "difficulty": 2, "time": 30, "impact": 4},
            {"text": "在知乎/论坛回答他人问题", "difficulty": 3, "time": 30, "impact": 4},
            {"text": "为残障人士提供帮助", "difficulty": 3, "time": 30, "impact": 5},
            {"text": "参与众筹帮助有需要的人", "difficulty": 2, "time": 15, "impact": 4},
            {"text": "分享免费学习资源", "difficulty": 2, "time": 20, "impact": 4},
            {"text": "为公益组织提供专业技能", "difficulty": 4, "time": 180, "impact": 5},
            {"text": "帮助他人修改简历", "difficulty": 3, "time": 60, "impact": 5},
            {"text": "在灾难时提供援助", "difficulty": 3, "time": 60, "impact": 5},
            {"text": "推广环保生活方式", "difficulty": 3, "time": 30, "impact": 4},
            
            # 对自己 (61-80)
            {"text": "对自己说三句积极的话", "difficulty": 1, "time": 2, "impact": 3},
            {"text": "写下三件感恩的事", "difficulty": 1, "time": 5, "impact": 3},
            {"text": "冥想 10 分钟", "difficulty": 2, "time": 10, "impact": 3},
            {"text": "早睡一小时", "difficulty": 3, "time": 60, "impact": 4},
            {"text": "健康饮食一餐", "difficulty": 2, "time": 30, "impact": 3},
            {"text": "运动 30 分钟", "difficulty": 3, "time": 30, "impact": 4},
            {"text": "学习一项新技能", "difficulty": 4, "time": 60, "impact": 4},
            {"text": "整理房间/桌面", "difficulty": 2, "time": 30, "impact": 3},
            {"text": "读一本有意义的书", "difficulty": 3, "time": 60, "impact": 4},
            {"text": "写下自己的优点", "difficulty": 2, "time": 10, "impact": 3},
            {"text": "原谅一个曾经伤害你的人", "difficulty": 4, "time": 30, "impact": 4},
            {"text": "设定一个积极的目标", "difficulty": 2, "time": 15, "impact": 4},
            {"text": "减少刷手机时间", "difficulty": 3, "time": 120, "impact": 4},
            {"text": "喝一杯温水，照顾身体", "difficulty": 1, "time": 2, "impact": 2},
            {"text": "深呼吸，放松身心", "difficulty": 1, "time": 5, "impact": 3},
            {"text": "回顾并庆祝自己的成就", "difficulty": 2, "time": 15, "impact": 3},
            {"text": "制定明天的计划", "difficulty": 2, "time": 15, "impact": 3},
            {"text": "给自己一个小奖励", "difficulty": 2, "time": 30, "impact": 3},
            {"text": "写下对未来的期望", "difficulty": 2, "time": 20, "impact": 4},
            {"text": "练习一项爱好", "difficulty": 2, "time": 60, "impact": 4},
            
            # 创意善意 (81-100)
            {"text": "在便签上写鼓励话语贴在公共场所", "difficulty": 3, "time": 20, "impact": 4},
            {"text": "创建一个免费资源分享文档", "difficulty": 4, "time": 120, "impact": 5},
            {"text": "录制一个鼓励视频", "difficulty": 3, "time": 30, "impact": 4},
            {"text": "为陌生人付咖啡钱", "difficulty": 2, "time": 5, "impact": 5},
            {"text": "在图书馆书中夹鼓励纸条", "difficulty": 2, "time": 10, "impact": 4},
            {"text": "创建互助群组", "difficulty": 4, "time": 60, "impact": 5},
            {"text": "分享自己的失败经历鼓励他人", "difficulty": 3, "time": 30, "impact": 5},
            {"text": "为同事/同学准备小零食", "difficulty": 2, "time": 20, "impact": 4},
            {"text": "在雨天放置共享雨伞", "difficulty": 3, "time": 30, "impact": 5},
            {"text": "创建一个正能量歌单分享", "difficulty": 2, "time": 30, "impact": 3},
            {"text": "为陌生人画一幅画", "difficulty": 4, "time": 60, "impact": 5},
            {"text": "写一首诗送给朋友", "difficulty": 4, "time": 60, "impact": 5},
            {"text": "制作手工礼物送人", "difficulty": 4, "time": 120, "impact": 5},
            {"text": "为社区创建信息公告板", "difficulty": 4, "time": 90, "impact": 4},
            {"text": "组织一次公益活动", "difficulty": 5, "time": 240, "impact": 5},
            {"text": "创建一个免费教程", "difficulty": 4, "time": 180, "impact": 5},
            {"text": "为陌生人唱一首歌", "difficulty": 4, "time": 10, "impact": 5},
            {"text": "分享自己的成长故事", "difficulty": 3, "time": 30, "impact": 4},
            {"text": "创建一个互助基金", "difficulty": 5, "time": 120, "impact": 5},
            {"text": "用粉笔在地上画鼓励话语", "difficulty": 3, "time": 30, "impact": 4},
        ]
    
    def get_random_kindness(self):
        """随机获取一个善意建议"""
        return random.choice(self.kindness_list)
    
    def get_by_difficulty(self, difficulty):
        """根据难度获取善意建议"""
        filtered = [k for k in self.kindness_list if k["difficulty"] == difficulty]
        return random.choice(filtered) if filtered else self.get_random_kindness()
    
    def get_by_time(self, max_time):
        """根据时间限制获取善意建议"""
        filtered = [k for k in self.kindness_list if k["time"] <= max_time]
        return random.choice(filtered) if filtered else self.get_random_kindness()
    
    def get_total_count(self):
        """获取总数"""
        return len(self.kindness_list)
