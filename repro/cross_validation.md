
# 組員交叉驗收紀錄（Cross Validation）

## 1. 基本資訊

- 專題：智慧行李重量預測系統與超重風險分析
- 組別：第 31 組（G31）
- 驗收人：陳星妤
- 驗收日期：2026/12/21
- GitHub：https://github.com/kechiahuang/smartluggage-prediction
- 初始驗收版本：fe4a19fcdfc5a57ba9243b322f56be4d0782d3d6
- 驗收方式：重新下載 GitHub 專案，建立獨立執行環境，實際執行程式並操作網站。

本次由陳星妤驗收組員一的資料驗證及 R 分析，以及組員三的互動式網站。Python 統計模型為本人主要負責項目，故其測試屬重現性自我驗證，仍須由其他組員完成非原作者驗收。

## 2. 驗收環境

| 項目 | 版本 |
|---|---|
| 作業系統 | macOS 27.2.1 |
| R | 4.5.3 |
| Python | 3.13.6 |
| NumPy | 2.4.6 |
| pandas | 3.0.3 |
| Matplotlib | 3.10.9 |
| Streamlit | 1.68.0 |
| openpyxl | 3.1.5 |
| pytest | 9.2.0 |

使用 Python 虛擬環境安裝 requirements.txt 所列套件。

## 3. 專案重現流程

```bash
cd ~/Desktop
git clone https://github.com/kechiahuang/smartluggage-prediction.git G31_validation
cd G31_validation
git rev-parse HEAD
```

成功下載專案並取得版本編號。

## 4. R 資料品質驗證

原作者：盧泱勻  
驗收人：陳星妤

### 正常資料

```bash
Rscript data/luggage-validation/validate.R data/luggage_Data.xlsx
```

### 異常資料

```bash
Rscript data/luggage-validation/validate.R data/tests/luggage_error.xlsx
```

| 測試項目 | 預期結果 | 實際結果 | 判定 |
|---|---|---|---|
| 正常資料 | PASS | 七項邏輯檢查全部通過 | PASS |
| 異常資料 | FAIL | 成功辨識 ID=1 的重量錯誤 | PASS |
| 異常提示 | 顯示修正通知 | 請修正錯誤資料後重新檢查 | PASS |

異常資料的預期結果為 FAIL，因此成功攔截錯誤代表測試通過。

## 5. R 統計分析驗收

```bash
cd model/project
Rscript Analysis.R
```

成功讀取五張資料表，筆數分別為 19、5、40、19、4。

| 指標 | 實際結果 |
|---|---:|
| 出國固定重量 | 15.751 kg |
| 回國固定重量 | 16.751 kg |
| 出國理論平均 | 15.92867 kg |
| 回國理論平均 | 17.09533 kg |
| 出國理論標準差 | 0.79653 kg |
| 回國理論標準差 | 0.85539 kg |

初次執行曾顯示警告訊息，後續重新執行並保存紀錄，程式結束代碼為 0。初次警告的具體原因尚未確認。

驗收結果：統計計算成功完成。

## 6. Python 模擬與理論結果一致性

由專案根目錄執行：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r app/requirements.txt

cd model/project
MPLBACKEND=Agg python Simulation.py
python test_model.py
```

測試情境：

- 日本、冬天
- 旅遊 7 天
- 28 吋行李箱
- 少量購物
- 限重 23 kg
- 模擬次數 10,000
- 隨機種子 123

| 指標 | R 理論值 | Python 模擬值 | 絕對誤差 | 判定 |
|---|---:|---:|---:|---|
| 出國平均 | 15.92867 | 15.92368 | 0.00498 | PASS |
| 出國標準差 | 0.79653 | 0.78621 | 0.01032 | PASS |
| 回國平均 | 17.09533 | 17.08643 | 0.00891 | PASS |
| 回國標準差 | 0.85539 | 0.84348 | 0.01191 | PASS |

所有誤差皆小於專題設定的 0.05 kg 驗收容差。

本次基本模型測試成功，但不代表已重新執行完整的 18 項 pytest 測試，也不代表模型已完成真實旅客行李重量的外部效度驗證。

## 7. Streamlit 網站功能驗收

原作者：黃可嘉  
驗收人：陳星妤

由專案根目錄啟動：

```bash
python -m streamlit run app/app.py
```

除特別調整的變數外，採用日本冬天、7 天、28 吋行李箱、少量購物、限重 23 kg 的基本情境。

| 測試項目 | 實際結果 | 判定 |
|---|---|---|
| 網站啟動 | 成功開啟互動式系統 | PASS |
| 基本重量預測 | 出國 15.92 kg、回國 17.09 kg | PASS |
| 限重由 23 改為 17 kg | 平均重量不變，出國風險升至 8.70%，回國升至 53.77% | PASS |
| 行李箱由 28 改為 24 吋 | 出國 15.34 kg、回國 16.50 kg | PASS |
| 內衣褲由 7 改為 8 組 | 出國 16.05 kg、回國 17.22 kg | PASS |
| 少量改為大量購物 | 回國平均 24.24 kg，超重風險 77.22% | PASS |
| 自動減量 | 回國平均降至 20.13 kg，風險降至 3.33% | PASS |
| 行李清單下載 | 成功取得旅遊條件及行李清單，內容與測試情境一致 | PASS |

Excel 與 CSV 兩種下載格式是否皆已獨立驗收，仍待逐一確認。

大量購物情境下，自動減量建議預計減少約 4.10 kg，模擬超重風險由 77.22% 降至 3.33%，符合本專題設定的 5% 風險目標。

上述結果為模擬估計，並非真實旅行重量或超重機率的保證。

## 8. 介面問題發現與修正

### 問題描述

本機執行 Streamlit 時，未選取的分頁文字顏色過淺，與米白色背景缺乏對比，影響功能辨識。

### 修正過程

1. 使用 ChatGPT 協助分析介面樣式。
2. 在 app/app.py 新增分頁 CSS 顏色設定。
3. 同步 GitHub 版本 83dc385，確認新增 CSS 已存在，但實際顯示問題仍未解決。
4. 改以 Streamlit 啟動參數指定淺色主題及深色文字，測試成功。
5. 建立 .streamlit/config.toml，將主題設定永久保存於 GitHub。
6. 重新同步專案，不加額外參數再次啟動 Streamlit，確認分頁文字正常顯示。

### 修正結果

| 項目 | 修正前 | 修正後 |
|---|---|---|
| 分頁文字 | 顏色過淺 | 清楚可辨識 |
| 主題設定 | 原有 CSS | 新增 Streamlit 主題設定 |
| 統計模型 | 維持原有設計 | 未更動 |
| 本機介面驗收 | FAIL | PASS |

此為人工操作發現問題、AI 協助除錯及人工重新驗收的實際紀錄。最終修正版本須依 GitHub commit 補登。

## 9. 成果入口網頁驗收

原作者：盧泱勻  
驗收人：陳星妤

```bash
open index.htm
```

| 驗收項目 | 結果 |
|---|---|
| 成果入口網頁正常開啟 | PASS |
| 組別與組員資訊 | PASS |
| 首頁重量數據與 Python 結果一致 | PASS |
| Word 報告連結 | PASS |
| PDF 報告連結 | PASS |
| PowerPoint 簡報連結 | PASS |
| PDF 簡報連結 | PASS |
| GitHub 與 README 連結 | PASS |
| 資料來源與資料字典連結 | PASS |
| AI 協作紀錄連結 | PASS |
| 授權清單連結 | PASS |
| 示範影片及字幕 | 尚待完成 |

文件連結測試通過表示檔案可正常開啟，不代表文件內容、資料來源及授權均已完成全面審核。

## 10. 驗收證據

- GitHub 專案下載及版本確認紀錄
- R 正常與異常資料測試輸出
- G31_R_analysis_log.txt
- G31_Python_simulation_log.txt
- model/project/output/model_validation.csv
- Streamlit 重量預測操作截圖
- 超重風險與減量建議截圖
- 行李清單下載截圖
- 介面修正前後截圖
- index.htm 入口網頁截圖

上述本機紀錄及截圖須另行整理至驗收證據資料夾。本文件未填造未記錄的執行時間。

## 11. 驗收結論與待辦事項

本次成功從 GitHub 專案重新建立環境，執行 R 資料驗證、理論統計分析、Python 蒙地卡羅模擬及 Streamlit 網站操作。

驗收過程發現介面文字對比問題，經主題設定修正後，本機重新驗收通過。

尚待完成：

- 由其他組員獨立驗收陳星妤負責的 Python 核心模型。
- 確認完整 pytest 測試腳本及執行結果。
- 確認線上部署網站與修正後版本一致。
- 確認 Excel 與 CSV 兩種下載格式。
- 完成示範影片與字幕連結驗收。
- 確認報告、簡報及網站的全部統計數字與版本一致。
- 補齊 R 環境重現紀錄。
- 固定最終交件版本後，完成全組驗收確認。

本次確認人：陳星妤  
日期：2026/12/21
