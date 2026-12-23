# G31 完整重現性驗收紀錄

## 1. 基本資訊

- 專題名稱：智慧行李重量預測系統與超重風險分析
- 組別：第三十一組（G31）
- 驗證人員：陳星妤
- 驗證日期：2026/12/24
- 作業系統：macOS（Apple Silicon）
- 測試來源：重新下載 GitHub 專案 ZIP
- R 版本：4.5.3
- renv 版本：1.3.1
- Python 版本：3.13.6
- Python 環境：獨立 .venv 虛擬環境
- 最終 Release：待建立
- Commit SHA：待確認

## 2. R 環境還原

執行 renv::restore()，成功還原 29 個套件。

執行 renv::status()，結果如下：

No issues found -- the project is in a consistent state.

驗收結果：PASS

## 3. 資料品質驗證

### 3.1 正常資料測試

測試檔案：data/luggage_Data.xlsx

七項資料檢查結果均為 TRUE。

驗收結果：PASS

### 3.2 異常資料測試

測試檔案：data/tests/luggage_error.xlsx

異常資料設定：

- ID：1
- 物品：夏天的衣服
- Weight_g：210
- Min_g：500
- Max_g：350

驗證程式成功偵測重量範圍異常，
物品重量檢查及最終結果均回報 FAIL。

符合預期異常偵測結果。

驗收結果：PASS

## 4. R 統計分析重跑

執行程式：model/project/Analysis.R

測試情境：

- 目的地：日本東京
- 季節：冬天
- 氣溫：6.4°C
- 氣候分類：寒冷（Cold）

| 項目 | 出國 | 回國 |
|---|---:|---:|
| 基準重量（kg） | 15.751 | 16.751 |
| 預期重量（kg） | 15.92867 | 17.09533 |
| 標準差（kg） | 0.79653 | 0.85539 |

程式正常執行，重新產生 7 個 CSV 檔案
及 3 張 PNG 圖表。

驗收結果：PASS

## 5. Python 環境還原

建立獨立 Python 虛擬環境：

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r app/requirements.txt

指定套件安裝結果：

| 套件 | 版本 | 結果 |
|---|---|---|
| matplotlib | 3.10.9 | PASS |
| numpy | 2.4.6 | PASS |
| openpyxl | 3.1.5 | PASS |
| pandas | 3.0.3 | PASS |
| pytest | 9.2.0 | PASS |
| streamlit | 1.68.0 | PASS |

所有指定套件均成功安裝。

驗收結果：PASS

## 6. Python 蒙地卡羅模擬

執行程式：model/project/Simulation.py

出國及回國各進行 10,000 次模擬。

| 項目 | 出國 | 回國 |
|---|---:|---:|
| 平均重量（kg） | 15.9237 | 17.0864 |
| 標準差（kg） | 0.7862 | 0.8435 |
| 模擬超重機率 | 0.00% | 0.00% |
| 風險等級 | 低風險 | 低風險 |
| 95% 預測區間（kg） | 14.39–17.46 | 15.44–18.74 |

驗收結果：PASS

## 7. R 與 Python 交叉驗證

誤差容許門檻：0.05 kg

| 項目 | R | Python | 絕對誤差 | 結果 |
|---|---:|---:|---:|---|
| 出國平均數 | 15.9287 | 15.9237 | 0.0050 | PASS |
| 回國平均數 | 17.0953 | 17.0864 | 0.0089 | PASS |
| 出國標準差 | 0.7965 | 0.7862 | 0.0103 | PASS |
| 回國標準差 | 0.8554 | 0.8435 | 0.0119 | PASS |

四項誤差均低於容許門檻，
顯示 R 理論計算與 Python 模擬結果具有良好一致性。

驗收結果：PASS

## 8. 購物敏感度分析

| 購物程度 | 平均重量（kg） | 模擬超重機率 |
|---|---:|---:|
| 不購物 | 15.9237 | 0.00% |
| 少量購物 | 17.0904 | 0.00% |
| 中量購物 | 19.9212 | 0.12% |
| 大量購物 | 24.2521 | 76.82% |

- 可接受超重機率：5%
- 出國重量第 95 百分位數：17.22 kg
- 最大建議購物重量：5.78 kg
- 建議重量下的模擬超重機率：5.00%

驗收結果：PASS

## 9. Python 模型測試

執行程式：model/project/test_model.py

執行結果：

    15.923681889787193
    17.086426699203333

程式結束狀態（Exit Code）：0

輸出數值與蒙地卡羅模擬結果一致。

驗收結果：PASS

## 10. 輸出檔案確認

透過檔案最後修改時間確認以下檔案
均於本次重跑過程中重新產生。

### CSV 檔案（9 個）

- destination.csv
- item_statistics.csv
- luggage_statistics.csv
- model_validation.csv
- packing_result.csv
- packing_rules.csv
- shopping_sensitivity.csv
- shopping_statistics.csv
- weight_result.csv

### PNG 圖表（5 張）

- luggage_distribution.png
- model_comparison.png
- shopping_sensitivity.png
- triangular_distribution.png
- weight_uncertainty.png

共確認 14 個輸出檔案成功更新。

驗收結果：PASS

## 11. 驗收總表

| 驗收項目 | 結果 |
|---|---|
| R 套件環境還原 | PASS |
| R 環境一致性確認 | PASS |
| 正常資料驗證 | PASS |
| 異常資料驗證 | PASS |
| R 統計分析重跑 | PASS |
| R 輸出檔案確認 | PASS |
| Python 環境還原 | PASS |
| Python 蒙地卡羅模擬 | PASS |
| R 與 Python 交叉驗證 | PASS |
| Python 模型測試 | PASS |
| Python 輸出檔案確認 | PASS |

本機重跑驗收：11/11 項通過。

## 12. 結論與限制

本次測試透過重新下載 GitHub 專案，
還原 R 套件環境及建立獨立 Python 虛擬環境，
成功執行資料品質驗證、統計分析、
蒙地卡羅模擬及模型測試。

R 與 Python 的平均數及標準差誤差
均低於 0.05 kg，且所有預期輸出檔案
均成功重新產生。

本次結果支持專案在上述測試環境中的可重現性。

本次測試由組員執行，並非外部第三方驗證。
模擬超重機率為 0% 不代表實際風險絕對為零。
最終 Release 及 Commit SHA 尚待確認，
因此目前紀錄為正式版本發布前的本機重跑驗收。

最終本機驗收結果：PASS
