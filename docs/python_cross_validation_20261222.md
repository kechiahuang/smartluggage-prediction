# Python 統計模型交叉驗收紀錄（補充）

## 1. 基本資訊

- 專題：智慧行李重量預測系統與超重風險分析
- 驗收日期：2026/12/22
- 驗收方式：使用組員提供的 `smartluggage-prediction-main.zip` 解壓縮後，依 README 指定目錄執行 Python 程式。
- 執行目錄：`model/project`
- 驗收項目：`Simulation.py`、`test_model.py`

> 本次使用上傳的 ZIP 檔案，而非透過 `git clone` 取得工作目錄。ZIP 不包含 `.git` 版本控制資料，因此無法由此份檔案確認其對應的 GitHub commit。請勿直接將舊版紀錄中的 commit hash 當成本次版本。

## 2. 執行環境

| 項目 | 本次實際環境 |
|---|---|
| 作業系統 | Linux x86_64（核心 6.18.64，glibc 2.41） |
| Python | 3.13.5 |
| pip | 25.1.1 |
| NumPy | 2.3.5 |
| pandas | 2.2.3 |
| Matplotlib | 3.10.8 |
| openpyxl | 3.1.5 |
| pytest | 9.0.2 |
| Streamlit | 未安裝（本次 Python 模型測試不需要） |

### 套件安裝狀況

依 README 執行 `pip install -r app/requirements.txt` 時，因執行環境無法連線至套件索引（DNS／網路解析失敗），未能安裝 requirements.txt 指定版本。

因此，本次使用執行環境原先已安裝的 NumPy、pandas、Matplotlib 等套件版本完成測試；版本與 requirements.txt 不完全一致。這是環境限制，並非程式執行錯誤。若要完成嚴格的依賴版本重現，仍須在可連網環境安裝指定版本後再驗收一次。

## 3. 執行指令

在專案根目錄依 README 安裝套件後，進入：

```bash
cd model/project
```

本次執行：

```bash
MPLBACKEND=Agg python Simulation.py
python test_model.py
```

使用 `MPLBACKEND=Agg` 是為了在沒有圖形桌面的環境中執行繪圖程式；程式仍會產生圖檔，但不會開啟互動式圖表視窗。

## 4. Simulation.py 執行結果

- 結束代碼：`0`
- 模擬次數：10,000
- 物品資料：19 筆
- 行李箱資料：5 筆
- 目的地資料：40 筆
- 攜帶規則：19 筆
- 購物資料：4 筆
- 測試情境：日本、冬天、7 天、28 吋行李箱、少量購物、限重 23 kg
- 出國平均重量：15.92 kg（程式畫面四捨五入）
- 回國平均重量：17.09 kg（程式畫面四捨五入）
- 出國超重次數：0
- 回國超重次數：0
- 出國超重機率：0.00%
- 回國超重機率：0.00%

程式另輸出 R 與 Python 比較表，兩個階段的平均數與標準差誤差均小於 0.05 kg，驗證欄均為 `PASS`。

## 5. test_model.py 執行結果

- 結束代碼：`0`
- 出國預測平均重量：`15.923681889787193` kg
- 回國預測平均重量：`17.086426699203333` kg

程式正常執行並輸出兩項預測結果，未發生 Python traceback。

## 6. R 與 Python 一致性驗證

| 指標 | R 理論值（kg） | Python 模擬值（kg） | 絕對誤差（kg） | 判定 |
|---|---:|---:|---:|---|
| 出國平均 | 15.9286667 | 15.9236819 | 0.0049848 | PASS |
| 回國平均 | 17.0953333 | 17.0864267 | 0.0089066 | PASS |
| 出國標準差 | 0.7965325 | 0.7862139 | 0.0103186 | PASS |
| 回國標準差 | 0.8553866 | 0.8434801 | 0.0119065 | PASS |

四項誤差均低於 0.05 kg，符合專題設定的交叉驗收標準。

執行後產生／更新的 `model/project/output/model_validation.csv` 內容如下：

```csv
Stage,R_Mean,Python_Mean,R_SD,Python_SD,Mean_Error,SD_Error,Validation
出國,15.9286666666667,15.923681889787193,0.796532485213252,0.7862139306877355,0.004984776879506825,0.010318554525516554,PASS
回國,17.0953333333333,17.086426699203333,0.855386592262365,0.8434800685074172,0.008906634129967728,0.011906523754947829,PASS
```

## 7. 錯誤與注意事項

1. `Simulation.py` 與 `test_model.py` 均以結束代碼 0 完成。
2. `Simulation.py` 在非互動式繪圖環境下出現 Matplotlib `FigureCanvasAgg is non-interactive` 警告，原因是執行環境不支援 `plt.show()` 開啟互動視窗；不影響程式完成及 CSV／圖檔輸出。
3. Python 啟動時另有執行環境的 spreadsheet warmup 訊息；兩支腳本仍正常結束，且輸出結果完整。
4. requirements 指定套件版本安裝因網路限制未完成，故本次不是完全依指定版本建立的乾淨環境。
5. ZIP 不含 Git metadata，本次 commit hash 無法確認。
6. 本次只驗收指定的兩支 Python 程式及其 R/Python 數值一致性；不代表已執行完整 pytest 測試、R 分析或 Streamlit 網站驗收。

## 8. 驗收結論

在本次可用的 Python 執行環境中，`Simulation.py` 與 `test_model.py` 均成功執行，且 R 與 Python 的出國／回國平均重量及標準差四項比較誤差皆低於 0.05 kg，符合專題設定的數值一致性驗收門檻。

**本次 Python 指定程式交叉驗收：PASS（附環境版本差異及 commit 未確認之限制）。**

- 驗收日期：2026/12/22
- 驗收人：盧泱勻