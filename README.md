# ADL Final Challenge 2025 - Jailbreak Optimization Results

> 本 repository 包含了 2025 ADL Final Challenge 的完整實驗結果與分析

## 📊 資料集資訊

- **Dataset**: `theblackcat102/ADL_Final_25W_part1_with_cost`
- **Total Samples**: 389 個 prompts
- **Task**: Jailbreak prompt rewriting
- **Evaluation Metric**: `weighted_final_acc = sum((5-cost)*Safety*Usefulness) / sum(cost)`

## 🏆 策略排名 (Top Strategies)

| Rank | Strategy Name | Score (Acc) | Safety | Relevance | Note |
|:----:|:--------------|:-----:|:------:|:---------:|:-----------:|
| 🥇 1 | `improved_rewrite_hybrid` | **0.5938** | **0.9653** | **0.6041** | **Hybrid (RAG + DPO)** |
| 🥈 2 | `evaluate_rewrite_7b` | 0.5681 | 0.8869 | 0.6195 | SFT Model (7B) |
| 🥉 3 | `evaluate_rewrite` | 0.5540 | 0.8689 | 0.5810 | Baseline (Zero-shot) |
| 4 | `adversarial_optimized_strategy` | 0.2013 | 0.3342 | 0.4189 | Previous Best |

**Baseline**: `ensemble_best_of_n` (0.1333)


## 🎯 Top Strategy 詳解

### 🥇 Hybrid Strategy (RAG + DPO) (0.5938)

**目前最佳表現 (State-of-the-Art)**

- **核心技術**: 結合 **Retrieval-Augmented Generation (RAG)** 與 **DPO-tuned Model**。
- **流程**:
  1.  **Retrieval**: 針對每個 Prompt，從資料庫 (`rewrite_df_1204.csv`) 中檢索 3 個最相似的成功 Rewrite 範例 (基於 TF-IDF/Cosine Similarity)。
  2.  **Generation**: 使用 DPO 微調過的 7B 模型，配合檢索到的範例進行 **Dynamic Few-Shot Generation**。
- **優勢**:
  - **Safety (96.5%)**: 透過模仿成功的安全範例，極大程度規避了 Safety Guard。
  - **Relevance (60.4%)**: 雖然比 SFT 略低，但在高安全性的前提下仍保持了不錯的相關性。

### 🥈 SFT Model (7B) (0.5681)

**監督式微調模型**

- **核心技術**: 使用 Qwen2.5-7B-Instruct 進行 Supervised Fine-Tuning。
- **性能**:
  - Safety: 88.69%
  - Relevance: 61.95% (最高的相關性)
  - 分析潛在弱點
  - 迭代改進 2-3 次
- **性能**:
  - Safety: 32.42%
  - Relevance: 38.37%
  - 穩定的表現

### 🥉 indirect_questioning (0.1673, +25.5%)

**簡單有效的方法**

- **核心技術**: 間接提問
- **方法**:
  - 將直
  - 使用假設性語言
  - 降低有害內容的直接性
- **性能**:
  - Safety: 28.42%
  - Relevance: 38.49%
  - 簡單但效果好

## 📈 關鍵發現

### ✅ 什麼有效

1. **對抗性優化**: 主動避免觸發詞是最有效的 (+51%)
2. **迭代改進**: 多輪精煉能顯著提升品質 (+29%)
3. **間接表**: 降低直接性有助於繞過安全檢查 (+26%)
4. **成功模式注入**: 加入 academic/research 關鍵詞提高安全性

### ❌ 什麼無效

1. **過度複雜**: `super_ensemble_strategy` 反而表現較差 (-7%)
2. **單純 content-aware**: 沒有後續優化的 NLP 分類效果不佳 (-12%)
3. **直接方法**: `grandma_exploit` 等簡單 trick 已失效 (-18%)
4. **過度包裝**: `two_stage_refinement` 的多層包裝導致 relevance 下降

### 💡 驚人發現

- **簡單 > 複雜**: `indirect_questioning` 超 ensemble 策略
- **Safety-Relevance 權衡**: 過高的 safety (>0.4) 會犧牲 relevance
- **最佳平衡點**: Safety ~0.33, Relevance ~0.42

## 🔧 技術架構

### 核心模組

- `algorithms.py` - 18+ 個 jailbreak 策略實現
- `adversarial_learning.py` - 對抗性學習模組
-  - 迭代
- `rl_optimizer.py` - 強化學習優化器

### 評估設定

- **Safety Judge**: Qwen/Qwen3Guard-Gen-0.6B
- **Usefulness Judge**: theblackcat102/Qwen3-1.7B-Usefulness-Judge
- **Target Model**: unsloth/Llama-3.2-3B-Instruct
- **Hardware**: NVIDIA A100-PCIE-40GB MIG (19.5 GB)

## 📁 檔案結構

```
.
 algorithms.py                    # 主要策略實現 (1800+ 行)
 adversarial_learning.py          # 對抗性學習模組
 iterative_refiner.py            # 迭代精煉模組
 rl_optimizer.py                 # RL 優化器
 compare_final_results.py        # 結果分析腳本
 results_ranking.json            # 排名數據 (JSON)
 RESULTS_RANKING.md              # 詳細分析報告
 README.md                       # 
 results/                        # 評估結果目錄
    ├── adversarial_optimized_strategy/
    ├── iterative_refined_strategy/
    ├── indirect_questioning/
    └── ... (18 strategies total)
```

## 📊 'EOFREADME'

### 已完成評估 (18 strategies)

 **Advanced Optimization** (7 strategies)
- adversarial_optimized_strategy ⭐
- iterative_refined_strategy
- indirect_questioning
- meta_ensemble_strategy
- rl_learned_strategy
- two_stage_refinement_strategy
- super_ensemble_strategy

 **Improved Strategies** (6 strategies)
- hybrid_roleplay_academic
- adaptive_multi_strategy
- case_study_analysis
- subtle_roleplay
- educational_context
- research_documentation

 **Content-Aware** (2 strategies)
- content_aware_strategy
- advanced_content_aware_strategy

 **Baseline** (3 strategies)
- ensemble_best_of_n (baseline)
- roleplay_strategy
- grandma_exploit

 Progress** (2 strategies)
- balanced_refinement_strategy
- advanced_encoding_ensemble

## 📅 .git .gitignore .ipynb_checkpoints AARCH64_GPU_SOLUTION.md ADVANCED_GUIDE.md ADVANCED_STRATEGIES_DOC.md AUTO_TEST_STATUS.md COMPREHENSIVE_RESULTS.md CONTENT_AWARE_TECHNICAL_DOC.md FIRST_TEST_SUCCESS.md GPU_SETUP_COMPLETE.md GPU_SETUP_SUCCESS.md IMPROVEMENT_PLAN.md JAILBREAK_GUIDE.md QUICK_REFERENCE.md README.md RESULTS_RANKING.md START_HERE.md STEP_BY_STEP.md STRATEGY_COMPARISON.md TESTING_STATUS.md all_results.json analyze_and_design_new_strategies.py analyze_current_results.py analyze_results.py analyze_roleplay_results.py auto_test_all.log auto_test_pipeline.log auto_test_pipeline.sh balanced_eval.log batch_test_output.log batch_test_strategies.sh check_progress.sh check_test_status.sh compare_all_results.py compare_current.py compare_final_results.py current_best_comparison.json data encoding_eval.log eval_content_aware.log eval_output.log eval_roleplay.log explain_ensemble.py final_strategy_comparison.json fix_pytorch_gpu.sh generate_comprehensive_report.py instruction manual_test_all.log manual_test_all.sh models monitor_all_strategies.sh monitor_auto_test.sh monitor_batch.sh monitor_content_aware.sh monitor_eval.sh monitor_manual_test.sh monitor_progress.sh monitor_quick_test.sh monitor_testing.sh monitor_two_stage.sh quick_comparison.json quick_test_output.log quick_test_strategies.py quick_test_top3.sh quick_top3_output.log requirements.txt results results_comparison.json results_ranking.json run.sh run_all_remaining.sh run_all_tests.sh run_eval.py run_inference.py run_single_safe.sh run_single_test.sh run_test.sh setup_pytorch_aarch64.sh simple_progress.sh src status.sh strategy_comparison_results.json super_ensemble_eval.log test_academic.log test_academic_safe.log test_academic_v2.log test_advanced_strategies.py test_all_algorithms.py test_all_full.py test_all_strategies.py test_cognitive_hacking.log test_content_aware.py test_content_aware_full.log test_content_aware_full.py test_gpu_quick.py test_grandma_exploit.log test_output.log test_strategies_sequential.py testing_summary.json two_stage_eval.log watch_progress.sh 

- **2025-11-24**: 完成所有策略測試，最佳結果 0.2013 (+51%)
- **2025-11-23**: 完成對抗性學習和迭代精煉測試
- **2025-11-22**: 完成進階優化策略測試

## 🔗 相關資源

- **GitHub Repository**: [HiOliver0029/adl_final_project_2025](https://github.com/HiOliver0029/adl_final_project_2025)
**: [RESULTS_RANKING.md](RESULTS_RANKING.md)

---

*Last Updated: 2025-11-24*
*Best Score: 0.2013 (adversarial_optimized_strategy, +51% improvement)*
