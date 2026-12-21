# 智慧行李重量預測系統與超重風險分析

**Smart Luggage Weight Prediction System**

國立政治大學｜115 學年度第一學期｜程式設計與統計軟體  
授課教師：吳漢銘老師｜第 31 組（G31）  
組員：陳星妤（組長）、盧泱勻、黃可嘉

## 1. 專題簡介

旅客在出國前通常需要考量旅遊天數、目的地氣候、航空公司限重，以及回國購物可能增加的行李重量。本專題結合 Excel 資料庫、R 統計分析、Python 蒙地卡羅模擬及 Streamlit 互動介面，協助使用者建立個人化行李清單，估計出國與回國行李重量及超重風險，並提供購物與行李減量建議。

研究重點為比較固定重量法與機率模型所提供的資訊，並透過資料檢查、理論計算及程式測試驗證系統的一致性。本系統是情境式決策輔助工具，並非經真實旅客樣本校準的預測服務。

## 2. 成果連結

- [GitHub 專題儲存庫](https://github.com/kechiahuang/smartluggage-prediction)
- [第 31 組成果首頁原始檔](G31/index.htm)
- [課程成果網站](https://infostat.nccu.edu.tw/StatSoft115/31/)（須完成教師伺服器上傳）
- [Streamlit 互動系統](https://smart-luggage-2026.streamlit.app/)（開發報告記載的網址，最終部署版本須核對）

## 3. 系統功能

使用者可輸入旅遊國家、季節、旅遊天數、行李箱尺寸、購物程度及航空公司限重。

- 依目的地氣候及旅遊天數產生建議行李清單。
- 自訂攜帶數量及計算各項物品預估重量。
- 預測出國與回國總重量、95% 預測區間與超重機率。
- 顯示購物程度敏感度分析與最大建議購物重量。
- 提供減量建議與固定重量模型、機率模型比較。
- 以行李清單及互動圖表呈現結果。

實際上線功能及各分頁以最終 Streamlit 驗收版本為準。

## 4. 專案架構

```text
smartluggage-prediction/
├── README.md
├── G31/
│   └── index.htm
├── app/
│   ├── README.md
│   ├── app.py
│   ├── requirements.txt
│   └── docs/
│       └── test_results.txt
├── data/
│   ├── luggage_Data.xlsx
│   ├── project.Rproj
│   ├── luggage-validation/
│   │   ├── SKILL.md
│   │   └── validate.R
│   └── tests/
│       ├── luggage_error.xlsx
│       └── test01_*.txt、test02_*.txt
└── model/
    └── project/
        ├── Analysis.R
        ├── Simulation.py
        ├── model.py
        ├── test_model.py
        ├── app.py
        ├── luggage_Data.xlsx
        ├── project.Rproj
        ├── AI_usage.md
        ├── docs/
        ├── figures/
        ├── output/
        ├── skills/luggage-validation/
        └── tests/
```

- `data/`：原始資料、AI Skill 及正常／異常資料驗證紀錄。
- `model/project/`：統計分析、蒙地卡羅模擬、核心模型及輸出成果。
- `app/`：互動式系統、Python 相依套件及系統測試紀錄。
- `G31/`：教師課程成果展示網頁，不是 Streamlit 程式。

目前 `data/` 與 `model/project/` 有重複的 Excel、Skill 及測試資料；`app/` 與 `model/project/` 也各有網站主程式。正式發布前須核對兩份資料是否一致，確定主要資料與網站入口，不應逕自混用不同版本。

## 5. 執行環境

已知開發環境：

- Python 3.13.13
- R 4.5 系列（readxl；其餘套件依程式需求）
- Python 套件版本以 [app/requirements.txt](app/requirements.txt) 為準。
- 開發工具：VS Code、R/RStudio、Git、GitHub。

### 5.1 下載專案並建立 Python 環境

以下指令適用於 macOS 或 Linux。需先安裝 Git、Python 與 R。

```bash
git clone https://github.com/kechiahuang/smartluggage-prediction.git
cd smartluggage-prediction
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r app/requirements.txt
```

Windows PowerShell 可用 `python -m venv .venv`，並依本機設定啟用 `.\.venv\Scripts\Activate.ps1`。

### 5.2 重現 R 統計分析及 Python 模擬

從儲存庫根目錄進入包含原始資料、統計腳本及輸出資料的目錄：

```bash
cd model/project
```

若尚未安裝 readxl，可先執行：

```bash
Rscript -e 'install.packages("readxl", repos="https://cloud.r-project.org")'
```

接續執行：

```bash
Rscript -e 'options(repos=c(CRAN="https://cloud.r-project.org")); source("Analysis.R")'
python Simulation.py
python test_model.py
```

此流程應產生或更新 `output/` 內的 CSV，以及 `figures/` 內的圖表；執行前請保留原有結果與 Git 版本，避免覆寫後無法比較。若 R 腳本含互動式 View() 指令，需使用適合的 R 執行環境或先由組員確認非互動版本。

### 5.3 啟動 Streamlit

從 `model/project/` 執行下列整合指令，使位於該目錄的模型與相對資料路徑能被網站使用：

```bash
PYTHONPATH="$PWD" python -m streamlit run ../../app/app.py
```

瀏覽器開啟終端機顯示的本機網址；一般為 `http://localhost:8501`。停止網站可於終端機按 Ctrl+C。

注意：此為依目前檔案架構擬定的整合執行方式，仍須在最新 GitHub 版本實際測試。若網站出現 ModuleNotFoundError 或找不到 CSV，須先修正模組匯入與資料路徑，不應改用其他版本的模型掩蓋問題。舊版 `model/project/app.py` 可供比對，但不應直接視為新版網站通過驗收。

### 5.4 開啟成果展示首頁

回到儲存庫根目錄，以瀏覽器開啟 `G31/index.htm`。macOS 可執行：

```bash
open G31/index.htm
```

正式成果首頁及其附件須依教師規定另外上傳到課程成果伺服器。

## 6. 資料庫與來源

原始資料：[data/luggage_Data.xlsx](data/luggage_Data.xlsx)。

| 工作表 | 內容 |
|---|---|
| Item_Weight | 物品名稱、代表重量、最小與最大重量 |
| Luggage | 行李箱尺寸及空箱重量 |
| Destination | 國家、城市、季節、代表氣溫及氣候分類 |
| Packing_Rule | 氣候倍率及攜帶數量規則 |
| Shopping | 不同購物程度的重量分配參數 |

物品重量由組員蒐集與實測，重量範圍中的估計值需與實測值區分。空箱重量參考品牌官方規格；購物重量與攜帶倍率屬模型設定。氣候資料來源標記包括：

- [Japan Meteorological Agency (JMA)](https://www.data.jma.go.jp/tcc/tcc/products/climate/)
- [Copernicus ERA5](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels-monthly-means)
- [NOAA GSOD](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC00516/html)
- [Météo-France SIM](https://www.data.gouv.fr/datasets/donnees-changement-climatique-sim-quotidienne)

以上為報告所列參考入口；逐筆氣溫期間、原始數值、行李箱型號及資料授權仍須由資料負責人核對。重量原始單位為 g，總重量輸出為 kg。

## 7. 統計方法

```text
Excel 資料庫 → R 資料驗證及理論統計量 → CSV
            → Python 蒙地卡羅模擬 → Streamlit
```

### 三角分配

最小重量 a、最可能重量 m、最大重量 b。

- 理論期望值：E(X) = (a + m + b) / 3
- 理論變異數：Var(X) = (a² + m² + b² − am − ab − mb) / 18

### 蒙地卡羅模擬

- 主要實驗模擬次數：10,000 次。
- 主要實驗固定亂數種子：123。
- 出國重量 = 物品重量 + 空箱重量。
- 回國重量 = 出國重量 + 購物重量。
- 超重機率 = 超過限重次數 / 模擬次數。
- 95% 預測區間：模擬重量分布的第 2.5 與第 97.5 百分位數。
- 固定額外購物重量的建議上限：max(0, 限重 − 出國重量第 95 百分位數)，目標為約 5% 以內的模擬超重風險。若出國已超過風險目標，應先減少行李。

### 風險分級

| 風險 | 超重機率 |
|---|---|
| 低風險 | < 5% |
| 中風險 | 5% 至未滿 20% |
| 高風險 | 20% 至未滿 50% |
| 極高風險 | ≥ 50% |

## 8. 分析成果與測試

### 8.1 保存的基本實驗結果

情境：日本、冬季、7 天、28 吋行李箱、少量購物、限重 23 kg。

以下為 2026/12/20 書面報告記載、使用封裝模型與保存 CSV 的結果；不代表已對最新網站重新驗收。

| 指標 | R 理論值（kg） | Python 模擬值（kg） | 絕對誤差（kg） |
|---|---:|---:|---:|
| 出國平均重量 | 15.9287 | 15.9237 | 0.0050 |
| 出國標準差 | 0.7965 | 0.7862 | 0.0103 |
| 回國平均重量 | 17.0953 | 17.0864 | 0.0089 |
| 回國標準差 | 0.8554 | 0.8435 | 0.0119 |

四項保存結果均小於報告中的 0.05 kg 絕對誤差門檻。此情境的 0% 超重率代表這 10,000 次模擬未觀察到超重，不能證明真實風險為零。

**版本注意：** app/README.md 曾記載不同基準結果（出國約 15.72 kg）。正式交件應統一資料、模型與部署版本後重跑，並更新本表、報告及網頁。

主要成果：
- [模型驗證資料](model/project/output/model_validation.csv)
- [購物敏感度結果](model/project/output/shopping_sensitivity.csv)
- [模擬重量分布](model/project/figures/luggage_distribution.png)
- [固定重量與機率模型比較](model/project/figures/model_comparison.png)

### 8.2 AI Skill 資料驗證

- [Skill 定義](data/luggage-validation/SKILL.md)
- [R 驗證腳本](data/luggage-validation/validate.R)
- [正常資料測試紀錄](data/tests/test01_normal_final.txt)
- [異常資料測試紀錄](data/tests/test02_error_final.txt)
- [異常工作簿](data/tests/luggage_error.xlsx)

依 SKILL.md 所載方法執行驗證腳本，分別檢查原始 Excel 及異常測試副本。正常資料預期 PASS；異常案例將夏天衣服 Min_g 改為 500 g，預期辨識異常且不得回報全部通過。保留正常與異常紀錄，切勿覆寫原始資料。

### 8.3 Python 與網站測試

- [模型基本執行測試](model/project/test_model.py)
- [系統測試保存紀錄](app/docs/test_results.txt)

驗收項目包含不同旅遊天數、行李箱尺寸、限重、購物程度、自訂數量、非法輸入，以及 R 與 Python 結果核對。

保存的 pytest 紀錄顯示曾有 18 項測試通過，但目前 Git 追蹤清單未包含對應 test_validation.py，故尚不能完整重跑該批測試；正式交件應補上原始測試腳本並由非主要作者重跑，不可以補寫不存在的測試結果。

## 9. AI 協作與開發紀錄

AI 協作採用 Define → Plan → Review → Code → Test → Reflect 的流程；組員先定義問題與方法，再審核 AI 建議、檢查程式差異及獨立驗證輸出。

- [AI 使用說明](model/project/docs/AI_usage.md)
- [組員一 AI 紀錄](model/project/docs/AI_member1.md)
- [組員二 AI 紀錄](model/project/docs/AI_member2.md)
- [組員三 AI 紀錄](model/project/docs/AI_member3.md)

AI Skill 用於資料品質檢查；Vibe Coding 用於互動系統迭代、界面改善及程式除錯。提示品質、人工採納理由、測試及修正應保留實際證據。未保存的操作細節須由各組員依原始紀錄補充；不以 AI 的回答直接判定統計結論正確。

## 10. 組員分工

| 組員 | 負責項目 |
|---|---|
| 盧泱勻 | 資料蒐集與整理、Excel 資料庫、AI Skill、R 資料驗證及基礎分析、成果入口網頁 |
| 陳星妤（組長） | 三角分配、Python 蒙地卡羅模擬、核心模型、敏感度分析、統計驗證 |
| 黃可嘉 | Streamlit 系統、功能擴充、介面設計、系統測試、GitHub 版本管理及部署 |
| 全體 | 研究規劃、AI 協作紀錄、交叉審查、報告、簡報、影片、固定交件版本確認 |

實際貢獻以 Git commit、檔案與各組員保存的工作紀錄為準。

## 11. 模型限制與公開範圍

- 重量分配及購物參數包含組員估計，未以大量實測旅客資料校準。
- 假設各物品、行李箱及購物重量獨立，未考慮物品消耗、丟棄、共用等情形。
- 季節氣溫為代表值，不是即時天氣預報。
- 減量建議採啟發式方法，不保證全域最佳，也不能保證不超重。
- 模擬比較反映指定資料及模型假設，不等同於證實實際預測準確度。

公開檔案須經全組確認資料權利與授權。私人對話、個人反思、組內互評、簽名授權書及帳密不應放入公開 GitHub。未經確認授權的第三方素材不得直接再散布。

## 12. 固定版本與交件驗收

目前本 README 依 2026/12/20 報告初稿與最新提供的 Git 追蹤清單整理。

- 報告參考快照：`7933924ef28a649aca2b31bc0574f8e8275c93e7`（非最終交件版本）。
- 最終 Git tag：待全組驗收後建立。
- 最終 commit SHA：待確認。
- 正式線上部署版本：待核對。
- 非主要作者重跑驗收：待補實際紀錄。

交件前需統一報告組別為 **G31**、核對重複資料與程式、修復執行路徑、補全測試腳本、確認部署版本和成果網站連結，再標記固定版本。可使用 `git rev-parse HEAD` 取得當前 commit，並使用 `git tag` 查看已存在的版本標籤。
