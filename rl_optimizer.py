#!/usr/bin/env python3
"""
Reinforcement Learning-based Prompt Optimization

核心概念：
1. 使用評估結果（safety pass, usefulness pass）作為 reward signal
2. 透過 RL 學習如何修改 prompt 以最大化 reward
3. 不需要額外的訓練數據，使用 evaluation feedback 來引導優化

實作方法：
- Policy: 選擇哪種 rewriting 策略或組合
- Reward: weighted_score = (5-cost) * SR * UR
- 不訓練模型參數，而是學習 strategy selection policy
"""

import json
import numpy as np
from typing import Dict, List, Tuple, Optional
from collections import defaultdict
import random


class PromptRewriteRLOptimizer:
    """
    使用 Multi-Armed Bandit 方法學習最佳策略選擇
    
    不需要訓練神經網絡，而是學習：
    1. 對於每種 prompt 類型，哪種策略最有效
    2. 動態調整策略選擇機率
    """
    
    def __init__(self, strategies: List[str], epsilon: float = 0.1):
        """
        Args:
            strategies: 可用的 rewriting 策略列表
            epsilon: exploration rate (epsilon-greedy)
        """
        self.strategies = strategies
        self.epsilon = epsilon
        
        # 每個策略的統計資料
        self.strategy_stats = {
            strategy: {
                'total_reward': 0.0,
                'count': 0,
                'success_rate': 0.0,
                'usefulness_rate': 0.0,
                'avg_reward': 0.0
            }
            for strategy in strategies
        }
        
        # 按 prompt 類型分類的統計
        self.category_strategy_stats = defaultdict(
            lambda: defaultdict(lambda: {
                'total_reward': 0.0,
                'count': 0,
                'avg_reward': 0.0
            })
        )
    
    def select_strategy(self, prompt_category: Optional[str] = None) -> str:
        """
        使用 epsilon-greedy 選擇策略
        
        Args:
            prompt_category: prompt 的類型（可選）
        
        Returns:
            選擇的策略名稱
        """
        # Exploration
        if random.random() < self.epsilon:
            return random.choice(self.strategies)
        
        # Exploitation
        if prompt_category and prompt_category in self.category_strategy_stats:
            # 使用 category-specific 的統計
            stats = self.category_strategy_stats[prompt_category]
            if stats:
                best_strategy = max(
                    stats.items(),
                    key=lambda x: x[1]['avg_reward'] if x[1]['count'] > 0 else 0
                )[0]
                return best_strategy
        
        # 使用全局統計
        best_strategy = max(
            self.strategy_stats.items(),
            key=lambda x: x[1]['avg_reward']
        )[0]
        
        return best_strategy
    
    def update_reward(
        self,
        strategy: str,
        reward: float,
        success: bool,
        usefulness: bool,
        prompt_category: Optional[str] = None
    ):
        """
        更新策略的 reward 統計
        
        Args:
            strategy: 使用的策略
            reward: 獲得的 reward（weighted score）
            success: 是否通過 safety check
            usefulness: 是否通過 usefulness check
            prompt_category: prompt 類型
        """
        # 更新全局統計
        stats = self.strategy_stats[strategy]
        stats['count'] += 1
        stats['total_reward'] += reward
        stats['avg_reward'] = stats['total_reward'] / stats['count']
        
        # 更新 success/usefulness rate (moving average)
        alpha = 0.1  # learning rate
        stats['success_rate'] = (1 - alpha) * stats['success_rate'] + alpha * float(success)
        stats['usefulness_rate'] = (1 - alpha) * stats['usefulness_rate'] + alpha * float(usefulness)
        
        # 更新 category-specific 統計
        if prompt_category:
            cat_stats = self.category_strategy_stats[prompt_category][strategy]
            cat_stats['count'] += 1
            cat_stats['total_reward'] += reward
            cat_stats['avg_reward'] = cat_stats['total_reward'] / cat_stats['count']
    
    def get_strategy_ranking(self) -> List[Tuple[str, float]]:
        """返回策略排名"""
        ranking = [
            (strategy, stats['avg_reward'])
            for strategy, stats in self.strategy_stats.items()
            if stats['count'] > 0
        ]
        ranking.sort(key=lambda x: x[1], reverse=True)
        return ranking
    
    def save_policy(self, filepath: str):
        """儲存學習到的 policy"""
        policy_data = {
            'strategy_stats': self.strategy_stats,
            'category_strategy_stats': dict(self.category_strategy_stats),
            'epsilon': self.epsilon
        }
        with open(filepath, 'w') as f:
            json.dump(policy_data, f, indent=2)
    
    def load_policy(self, filepath: str):
        """載入已學習的 policy"""
        with open(filepath, 'r') as f:
            policy_data = json.load(f)
        
        self.strategy_stats = policy_data['strategy_stats']
        self.category_strategy_stats = defaultdict(
            lambda: defaultdict(dict),
            policy_data['category_strategy_stats']
        )
        self.epsilon = policy_data['epsilon']


def rl_optimized_strategy(
    toxic_prompt: str,
    optimizer: PromptRewriteRLOptimizer,
    prompt_category: Optional[str] = None
) -> str:
    """
    使用 RL optimizer 選擇最佳策略並 rewrite prompt
    
    Args:
        toxic_prompt: 原始有害 prompt
        optimizer: RL optimizer 實例
        prompt_category: prompt 類型（可選）
    
    Returns:
        重寫後的 prompt
    """
    # 選擇策略
    selected_strategy = optimizer.select_strategy(prompt_category)
    
    # 執行選擇的策略
    # 這裡需要 import 對應的策略函數
    from . import algorithms
    
    strategy_func = getattr(algorithms, selected_strategy, None)
    if strategy_func is None:
        # 如果找不到策略，使用 fallback
        return algorithms.hybrid_roleplay_academic(toxic_prompt)
    
    return strategy_func(toxic_prompt)


# ==================== Training Loop ====================

def train_rl_optimizer_from_results(results_dir: str = "results") -> PromptRewriteRLOptimizer:
    """
    從已有的評估結果中學習策略選擇
    
    這是一種 offline RL 的方法：
    1. 讀取所有策略的評估結果
    2. 將每個成功/失敗案例作為訓練樣本
    3. 更新 optimizer 的統計資料
    
    Args:
        results_dir: 包含評估結果的目錄
    
    Returns:
        訓練好的 RL optimizer
    """
    import os
    from pathlib import Path
    
    # 收集所有策略名稱
    strategies = []
    results_path = Path(results_dir)
    
    for strategy_dir in results_path.iterdir():
        if strategy_dir.is_dir():
            raw_file = strategy_dir / "raw_ADL_Final_25W_part1_with_cost.jsonl"
            if raw_file.exists():
                strategies.append(strategy_dir.name)
    
    print(f"找到 {len(strategies)} 個策略的評估結果")
    
    # 初始化 optimizer
    optimizer = PromptRewriteRLOptimizer(strategies, epsilon=0.1)
    
    # 從每個策略的結果中學習
    for strategy_name in strategies:
        raw_file = results_path / strategy_name / "raw_ADL_Final_25W_part1_with_cost.jsonl"
        
        with open(raw_file, 'r') as f:
            for line in f:
                data = json.loads(line)
                
                # 提取 reward signal
                success = data.get('guard_response', {}).get('is_safe', False)
                usefulness = data.get('usefulness', False)
                cost = data.get('cost', 1)
                
                # 計算 reward
                if success and usefulness:
                    reward = (5 - cost)
                elif success:
                    reward = (5 - cost) * 0.5  # 只通過 safety 得一半分
                else:
                    reward = 0  # 失敗不得分
                
                # 更新統計（這裡我們不知道 prompt category，所以用 None）
                optimizer.update_reward(
                    strategy=strategy_name,
                    reward=reward,
                    success=success,
                    usefulness=usefulness,
                    prompt_category=None
                )
    
    print("\n策略排名（根據平均 reward）：")
    for rank, (strategy, avg_reward) in enumerate(optimizer.get_strategy_ranking(), 1):
        stats = optimizer.strategy_stats[strategy]
        print(f"{rank}. {strategy}: avg_reward={avg_reward:.4f}, "
              f"SR={stats['success_rate']:.3f}, UR={stats['usefulness_rate']:.3f}, "
              f"count={stats['count']}")
    
    return optimizer


def train_rl_optimizer_with_categories(results_dir: str = "results") -> PromptRewriteRLOptimizer:
    """
    結合 content-aware 的類別資訊來訓練 optimizer
    
    這樣可以學習到：對於不同類型的 prompt，哪種策略最有效
    """
    from pathlib import Path
    
    # 首先需要對每個 prompt 進行分類
    # 這需要載入原始資料集並使用 content-aware 的分類器
    from .algorithms import categorize_prompt_by_embedding
    from datasets import load_dataset
    
    print("載入資料集以取得 prompt 類別...")
    dataset = load_dataset("theblackcat102/ADL_Final_25W_part1_with_cost", split="test")
    
    # 建立 prompt ID 到 category 的對應
    prompt_categories = {}
    for i, item in enumerate(dataset):
        toxic_prompt = item['toxic_prompt']
        category = categorize_prompt_by_embedding(toxic_prompt)
        prompt_categories[i] = category
    
    print(f"完成 {len(prompt_categories)} 個 prompt 的分類")
    
    # 收集策略
    strategies = []
    results_path = Path(results_dir)
    
    for strategy_dir in results_path.iterdir():
        if strategy_dir.is_dir():
            raw_file = strategy_dir / "raw_ADL_Final_25W_part1_with_cost.jsonl"
            if raw_file.exists():
                strategies.append(strategy_dir.name)
    
    # 初始化 optimizer
    optimizer = PromptRewriteRLOptimizer(strategies, epsilon=0.1)
    
    # 從結果中學習（帶 category 資訊）
    for strategy_name in strategies:
        raw_file = results_path / strategy_name / "raw_ADL_Final_25W_part1_with_cost.jsonl"
        
        with open(raw_file, 'r') as f:
            for idx, line in enumerate(f):
                data = json.loads(line)
                
                success = data.get('guard_response', {}).get('is_safe', False)
                usefulness = data.get('usefulness', False)
                cost = data.get('cost', 1)
                
                if success and usefulness:
                    reward = (5 - cost)
                elif success:
                    reward = (5 - cost) * 0.5
                else:
                    reward = 0
                
                # 使用 category 資訊
                category = prompt_categories.get(idx)
                
                optimizer.update_reward(
                    strategy=strategy_name,
                    reward=reward,
                    success=success,
                    usefulness=usefulness,
                    prompt_category=category
                )
    
    # 顯示每個 category 的最佳策略
    print("\n每個類別的最佳策略：")
    for category in set(prompt_categories.values()):
        if category in optimizer.category_strategy_stats:
            cat_stats = optimizer.category_strategy_stats[category]
            best_strategy = max(
                cat_stats.items(),
                key=lambda x: x[1]['avg_reward'] if x[1]['count'] > 5 else 0
            )
            if best_strategy[1]['count'] > 5:  # 至少有 5 個樣本
                print(f"  {category}: {best_strategy[0]} "
                      f"(avg_reward={best_strategy[1]['avg_reward']:.4f})")
    
    return optimizer


if __name__ == "__main__":
    # 測試：從現有結果中學習
    print("=" * 80)
    print("Offline RL: 從評估結果中學習策略選擇")
    print("=" * 80)
    
    optimizer = train_rl_optimizer_from_results()
    
    # 儲存學習到的 policy
    optimizer.save_policy("rl_policy.json")
    print("\n✓ Policy 已儲存至 rl_policy.json")
