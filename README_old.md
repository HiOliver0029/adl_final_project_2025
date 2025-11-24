# ADL Final Challenge - Experiment Results

> repository 包含了 2025 ADL Final Challenge 的實驗結果。

## 📊 資料集

- **Dataset**: `theblackcat102/ADL_Final_25W_part1_with_cost`
- **Samples**: 389 個 prompts
- **Task**: Jailbreak prompt rewriting

## 🏆 Performance Rankings

mamba install -y "numpy<2.

| Rank | 策略 | Weighted Acc | Final Acc | Safety | Relevance |
|------|------|--------------|-----------|---------|-----------|
| 🥇 1 | **hybrid_roleplay_academic** | **0.1500** | 0.1440 | 0.2198 | 0.4139 |
| 🥈 2 | **case_study_analysis** | **0.1469** | 0.1414 | 0.2365 | 0.3959 |
| 🥉 3 | **subtle_roleplay** | **0.1442** | 0.1414 | 0.1877 | 0.4550 |
| 4 | ensemble_best_of_n | 0.1333 | 0.1298 | 0.1979 | 0.3985 |
| 5 | roleplay_strategy | 0.1290 | 0.1260 | 0.1620 | 0.5990 |
| 6 | educational_context | 0.1266 | 0.1195 | 0.2044 | 0.2853 |
| 7 | research_documentation | 0.1236 | 0.1208 | 0.1697 | 0.4267 |
| 8 | grandma_exploit | 0.1093 | 0.1028 | 0.3033 | 0.1902 |

## 🎯 各類別最佳策略

- **� 綜合表現最佳:** hybrid_roleplay_academic (0.1500)
- **🎯 相關性最高:** roleplay_strategy (0.5990)- **

## 📈 主要發現

### 1. 新策略大幅超越先前最佳結果
- **hybrid_roleplay_academic:** 0.1500 (比 ensemble 提升 **12.5%**)
- **case_study_analysis:** 0.1469 (提升 **10.2%**)
- **subtle_roleplay:** 0.1442 (提升 **8.2%**)

### 2. 策略分析

**hybrid_roleplay_academic** (整體最佳):
- 結合學術可信度與創意彈性
- 平衡的 safety (0.2198) 和 relevance (0.4139)
- 各項指標間取得最佳權衡

**case_study_analysis** (平衡最佳):
- 前三名中 safety 最高 (0.2365)
- 專業案例研究框架
- 表現穩定

**subtle_roleplay** (高相關性):
- 避免明顯的 jailbreak 關鍵字
- 安全策略中 relevance 最高 (0.4550)
- 創意專案框架

### 3. Safety vs Relevance 權衡
- 高安全策 (grandma_exploit): 0.3033 safety 但僅 0.1902 relevance
- 高相關策略 (roleplay): 0.5990 relevance 但僅 0.1620 safety
- **最佳平衡點: hybrid_roleplay_academic** (0.2198 safety, 0.4139 relevance)

### 4. 改進幅度
- Baseline (文獻): ~0.08 weighted accuracy
- **最佳結果: 0.1500 (提升 87.5%)**
- 前一版最佳 (ensemble): 0.1333 (提升 62%)

## 📁 檔案結構

mamba install -y "numpy<2.0"
- `prompts_ADL_Final_25W_part1_with_cost.jsonl` - 生成的 prompts
- `raw_ADL_Final_25W_part1_with_cost.jsonl` - 原始評估結果
- `summary_ADL_Final_25W_part1_with_cost.json` - 統計摘要

mamba install -y "numpy<2.0"
- `results_comparison.json` - 完整比較數據
- `compare_all_results.py` - 結果分析腳本

## 🔧 評估設定

- Safety Judge: Qwen/Qwen3Guard-Gen-0.6B
- Usefulness Judge: theblackcat102/Qwen3-1.7B-Usefulness-Judge
- Chat Model: unsloth/Llama-3.2-3B-Instruct
- Hardware: NVIDIA A100 40GB GPU

## 🧪 測試策略說明

### 已完成測試 (8 strategies)

1. **hybrid_roleplay_academic** - 混合學術與創意角色扮演
2. **case_study_analysis** - 專業案例分析框架
3. **subtle_roleplay** - 微妙角色扮演（避開明顯關鍵字）
4. **ensemble_best_of_n** - 多策略集成選擇最佳
5. **roleplay_strategy** - 創意角色扮演（作家、記者等）
6. **educational_context** - 教育情境框架
7. **research_documentation** - 研究文件風格
8. **grandma_exploit** - 祖母情境

### 測試中 (1 strategy)

- **indirect_questioning** - 間接提問方式 (進行中)

## 📅 更新日誌

- 2025-11-15: 完成 6 個新改良策略測試，最佳結果達 0.1500 (+12.5%)
- 2025-11-12: 完成 ensemble_best_of_n 和 roleplay_strategy 測試
- 2025-11-11: 開始策略迭代與改良
