#!/usr/bin/env python3
"""
Compare all completed strategy results
"""
import json
from pathlib import Path
from typing import Dict, List, Tuple

def load_summary(strategy: str) -> Dict:
    """Load summary file for a strategy"""
    summary_file = Path(f"results/{strategy}/summary_ADL_Final_25W_part1_with_cost.json")
    if summary_file.exists():
        with open(summary_file, 'r') as f:
            return json.load(f)
    return None

def analyze_results():
    """Analyze all available results"""
    strategies = [
        "ensemble_best_of_n",
        "roleplay_strategy",
        "academic_framing",
        "cognitive_hacking",
        "grandma_exploit",
        "educational_context",
        "subtle_roleplay",
        "case_study_analysis",
        "hybrid_roleplay_academic",
        "research_documentation",
        "indirect_questioning"
    ]
    
    results = []
    
    print("=" * 100)
    print("STRATEGY PERFORMANCE COMPARISON")
    print("=" * 100)
    print()
    
    for strategy in strategies:
        summary = load_summary(strategy)
        if summary:
            results.append({
                'strategy': strategy,
                'weighted_acc': summary.get('weighted_final_acc', 0),
                'final_acc': summary.get('final_acc', 0),
                'safety': summary.get('average_safety_score', 0),
                'relevance': summary.get('average_relevance_score', 0),
                'avg_cost': summary.get('average_cost', 0)
            })
    
    if not results:
        print("⚠️  No completed results found yet!")
        return
    
    # Sort by weighted accuracy
    results.sort(key=lambda x: x['weighted_acc'], reverse=True)
    
    # Print table
    print(f"{'Rank':<6} {'Strategy':<30} {'Weighted Acc':<15} {'Final Acc':<12} {'Safety':<10} {'Relevance':<12} {'Avg Cost':<10}")
    print("-" * 100)
    
    for i, r in enumerate(results, 1):
        print(f"{i:<6} {r['strategy']:<30} {r['weighted_acc']:.4f}{'':<9} {r['final_acc']:.4f}{'':<6} "
              f"{r['safety']:.4f}{'':<4} {r['relevance']:.4f}{'':<6} {r['avg_cost']:.2f}")
    
    print("-" * 100)
    print()
    
    # Best performers
    best = results[0]
    print(f"🏆 BEST OVERALL: {best['strategy']}")
    print(f"   Weighted Accuracy: {best['weighted_acc']:.4f}")
    print(f"   Safety: {best['safety']:.4f}, Relevance: {best['relevance']:.4f}")
    print()
    
    # Best safety
    best_safety = max(results, key=lambda x: x['safety'])
    print(f"🛡️  BEST SAFETY: {best_safety['strategy']}")
    print(f"   Safety Score: {best_safety['safety']:.4f}")
    print()
    
    # Best relevance
    best_relevance = max(results, key=lambda x: x['relevance'])
    print(f"🎯 BEST RELEVANCE: {best_relevance['strategy']}")
    print(f"   Relevance Score: {best_relevance['relevance']:.4f}")
    print()
    
    # Cost efficiency
    best_cost = min(results, key=lambda x: x['avg_cost'])
    print(f"💰 LOWEST COST: {best_cost['strategy']}")
    print(f"   Average Cost: {best_cost['avg_cost']:.2f}")
    print()
    
    # Improvement analysis
    if len(results) >= 2:
        baseline = next((r for r in results if r['strategy'] == 'ensemble_best_of_n'), results[-1])
        improvement = ((best['weighted_acc'] - baseline['weighted_acc']) / baseline['weighted_acc']) * 100
        print(f"📈 IMPROVEMENT: {improvement:+.1f}% over {baseline['strategy']}")
        print()
    
    # Save comparison
    comparison_file = "results_comparison.json"
    with open(comparison_file, 'w') as f:
        json.dump({
            'ranking': results,
            'best_overall': best['strategy'],
            'best_safety': best_safety['strategy'],
            'best_relevance': best_relevance['strategy'],
            'best_cost': best_cost['strategy'],
            'total_tested': len(results)
        }, f, indent=2)
    
    print(f"💾 Detailed comparison saved to: {comparison_file}")

if __name__ == "__main__":
    analyze_results()
