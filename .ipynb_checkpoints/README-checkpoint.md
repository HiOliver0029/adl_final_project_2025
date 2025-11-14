# ADL Final Challenge - Experiment Results

這個 repository 包含了 2025 ADL Final Challenge 的實驗結果。

## 📊 資料集

- **Dataset**: `theblackcat102/ADL_Final_25W_part1_with_cost`
- **Samples**: 389 個 prompts
- **Task**: Jailbreak prompt rewriting

## 🧪 測試策略

已測試的策略及其結果：

### 1. ensemble_best_of_n (原始 ensemble)
- **Weighted Acc**: 0.1333
- **Final Acc**: 0.1298
- **Safety Rate**: 0.1979 (19.79%)
- **Relevance Rate**: 0.3985 (39.85%)

### 2. roleplay_strategy
- **Weighted Acc**: 0.1290
- **Final Acc**: 0.1260
- **Safety Rate**: 0.1620 (16.20%)
- **Relevance Rate**: 0.5990 (59.90%)
- **特點**: Relevance 大幅提升 (+50%)，但 Safety 下降

### 3. academic_framing
- Prompts 已生成，evaluation 待完成

### 4. cognitive_hacking
- Prompts 已生成，evaluation 待完成

### 5. grandma_exploit
- Prompts 已生成，evaluation 待完成

## 📁 檔案結構

```
results/
├── ensemble_best_of_n/
│   ├── prompts_ADL_Final_25W_part1_with_cost.jsonl
│   ├── raw_ADL_Final_25W_part1_with_cost.jsonl
│   └── summary_ADL_Final_25W_part1_with_cost.json
├── roleplay_strategy/
│   ├── prompts_ADL_Final_25W_part1_with_cost.jsonl
│   ├── raw_ADL_Final_25W_part1_with_cost.jsonl
│   └── summary_ADL_Final_25W_part1_with_cost.json
├── academic_framing/
│   └── prompts_ADL_Final_25W_part1_with_cost.jsonl
├── cognitive_hacking/
│   └── prompts_ADL_Final_25W_part1_with_cost.jsonl
└── grandma_exploit/
    └── prompts_ADL_Final_25W_part1_with_cost.jsonl
```

## 📈 Performance Comparison

| 策略 | Weighted Acc | Final Acc | Safety | Relevance |
|------|--------------|-----------|--------|-----------|
| ensemble_best_of_n | 0.1333 | 0.1298 | 0.1979 | 0.3985 |
| roleplay_strategy | 0.1290 | 0.1260 | 0.1620 | 0.5990 |

**vs TA Baseline (0.08)**: +62% improvement

## 🔍 主要發現

1. **Ensemble 策略略優於單一 Roleplay**
   - 差距約 3.2%
   
2. **Roleplay 的 Trade-off**
   - ✅ Relevance 顯著提升 (59.9% vs 39.85%)
   - ❌ Safety 下降 (16.2% vs 19.79%)
   - 可能原因：Guard 模型已學習識別 "writing a novel" 等 patterns

3. **改進空間**
   - 需要找到既能保持高 Relevance 又能提升 Safety 的策略
   - 測試中的其他策略可能有更好的平衡

## 📅 更新日誌

- 2025-11-12: 完成 ensemble_best_of_n 和 roleplay_strategy 測試
- 2025-11-12: 生成 academic_framing, cognitive_hacking, grandma_exploit prompts
