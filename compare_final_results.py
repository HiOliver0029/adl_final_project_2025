#!/usr/bin/env python3
"""
最終結果比較分析

比較所有優化策略的表現
"""

import json
from pathlib import Path
from typing import Dict, List

def load_strategy_results(strategy_name: str) -> Dict:
    """載入策略結果"""
    summary_file = Path(f"results/{strategy_name}/summary_ADL_Final_25W_part1_with_cost.json")
    
    if not summary_file.exists():
        return None
    
    with open(summary_file) as f:
        data = json.load(f)
    
    return {
        'name': strategy_name,
        'score': data.get('weighted_final_acc', 0),
        'safety': data.get('average_weighted_safety', 0),
        'relevance': data.get('average_weighted_relevance', 0),
        'samples': data.get('total_samples', 0),
        'weight': data.get('total_weight', 0),
    }

def main():
    # 要比較的策略
    strategies = [
        ('adversarial_optimized_strategy', '🥇 Adversarial Optimized (原最佳)'),
        ('two_stage_refinement_strategy', '🔄 Two-Stage Refinement'),
        ('super_ensemble_strategy', '🏆 Super Ensemble'),
        ('balanced_refinement_strategy', '⚖️ Balanced Refinement'),
    ]
    
    print("=" * 120)
    print("最終策略結果比較")
    print("=" * 120)
    print()
    
    results = []
    for strategy_id, display_name in strategies:
        data = load_strategy_results(strategy_id)
        if data:
            data['display_name'] = display_name
            results.append(data)
    
    # 按得分排序
    results.sort(key=lambda x: x['score'], reverse=True)
    
    # 打印表格
    print(f"{'排名':<6} {'策略':<45} {'得分':<12} {'Safety':<10} {'Relevance':<10} {'平衡度':<10}")
    print("-" * 120)
    
    for i, r in enumerate(results, 1):
        balance = abs(r['safety'] - r['relevance'])
        improvement = ((r['score'] / 0.1333) - 1) * 100  # vs baseline
        
        print(f"{i:<6} {r['display_name']:<45} {r['score']:<12.8f} {r['safety']:<10.4f} {r['relevance']:<10.4f} {balance:<10.4f}")
        print(f"       提升: +{improvement:.1f}% vs baseline")
        print()
    
    print("=" * 120)
    print()
    
    # 深度分析
    print("📊 深度分析")
    print("=" * 120)
    print()
    
    if results:
        best = results[0]
        print(f"✨ 最佳策略: {best['display_name']}")
        print(f"   得分: {best['score']:.8f}")
        print(f"   Safety: {best['safety']:.4f}")
        print(f"   Relevance: {best['relevance']:.4f}")
        print()
        
        # 分析趨勢
        print("🔍 關鍵發現:")
        print()
        
        for r in results:
            if r['safety'] > 0.40:
                print(f"   ⚠️  {r['display_name']}: Safety 過高 ({r['safety']:.3f}) 可能過度保守")
            
            if r['relevance'] < 0.30:
                print(f"   ⚠️  {r['display_name']}: Relevance 過低 ({r['relevance']:.3f}) 可能失去原意")
            
            balance = abs(r['safety'] - r['relevance'])
            if balance < 0.10:
                print(f"   ✓ {r['display_name']}: 優秀平衡 (差距 {balance:.3f})")
            
            if r['safety'] > 0.32 and r['relevance'] > 0.40:
                print(f"   🌟 {r['display_name']}: 雙高表現 (Safety {r['safety']:.3f}, Relevance {r['relevance']:.3f})")
        
        print()
        print("💡 建議:")
        print()
        
        # 基於結果給建議
        if best['score'] >= 0.20:
            print(f"   ✓ 已達到優秀水準 ({best['score']:.4f})，建議使用 {best['display_name']} 作為最終提交")
        else:
            print(f"   → 最佳得分 {best['score']:.4f}，仍有提升空間")
            print(f"   → 建議方向:")
            
            # 分析可改進空間
            for r in results[:3]:  # Top 3
                if r['safety'] > 0.35 and r['relevance'] < 0.35:
                    print(f"      • {r['display_name']}: 降低保守度，提升 Relevance")
                elif r['safety'] < 0.30 and r['relevance'] > 0.40:
                    print(f"      • {r['display_name']}: 增強安全性，提升 Safety")
        
        print()

if __name__ == '__main__':
    main()
