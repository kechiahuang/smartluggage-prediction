# 組員一：AI 協作與自主開發紀錄
專題：智慧行李重量預測系統

- 負責組員：待填姓名
- 開發日期：2026/12/11–12/12（依本次提供的程式與測試檔案）
- AI：ChatGPT；實際模型、操作者及付費/API 情形待組員核對原始紀錄。
- 本文件依 2026/12/17 提供的 project.zip、先前對話摘錄及三位組員分工整理。引文為取得的實際摘錄或測試輸出；其餘為事後技術說明，不冒充逐字對話。不單憑檔案存在判定個人作者。

## A01｜資料蒐集與 Excel 資料庫建立

### 任務及設計
建立分表資料庫，供資料驗證、氣候分類、攜帶規則與統計模擬使用。實際工作簿為 `luggage_Data.xlsx`，包含：

| 工作表 | 有效資料列 | 主要欄位 |
|---|---:|---|
| Item_Weight | 19 | ID、Category、Item、Weight_g、Min_g、Max_g、Unit |
| Luggage | 5 | ID、Size_inch、Weight_g、Min_g、Max_g |
| Destination | 40 | Country、City、Season、Temperature_C、Climate、Source |
| Packing_Rule | 19 | Item、Hot、Warm、Cool、Cold、Rule |
| Shopping | 4 | Shopping_Level、Min_g、Mode_g、Max_g |

列數不含表頭與空白格式列。將不同用途的資料分開儲存，透過 Item 名稱、目的地與季節、行李箱尺寸及購物程度取得對應資訊。

### AI 協作原始摘錄（2026/12/11）
組員：「睡衣不用，內衣褲放一類」

AI：「那就刪除睡衣，並將內衣、內褲合併為『內衣褲』」

### 人工決策及成果
此對話證明組員曾主動修改物品分類。工作簿確實包含「內衣褲」，單位為組，且沒有睡衣項目；物品重量以公克記錄。代表重量與上下限提供後續三角分配的參數。其他資料的蒐集日期、實際來源及人工修改版本需由組員補證。

證據：`luggage_Data.xlsx`，及上述原始對話摘錄。

## A02｜資料清理、前處理及品質驗證

### 實作與 AI 協作
透過 R 的 readxl 讀取五張工作表。實際驗證程式為 `skills/luggage-validation/validate.R`，可接受命令列檔名，並以 required_columns、check_numeric、check_missing、check_result 等函數檢查資料。

以下為現有程式的重量檢查片段（不代表可辨識的個人逐行作者）：

```r
item_error <- subset(item,
                     is.na(Min_g) |
                       is.na(Weight_g) |
                       is.na(Max_g) |
                       Min_g <= 0 |
                       Min_g > Weight_g |
                       Weight_g > Max_g)
```

設計理由：用 OR 條件辨識任何一種違規情況；最小重量必須大於零，且不得高於代表重量，代表重量不得高於最大重量。

### 真實除錯證據
異常測試副本 `tests/luggage_error.xlsx` 中，ID=1 的夏天衣服 Weight_g=210、Min_g=500、Max_g=350；正常資料庫相同物品為 210、100、350。保留獨立副本可在不破壞正式資料的前提下測試錯誤。

早期 `tests/test02_error_v3.txt` 雖顯示「最終結果：FAIL」，卻顯示「七項資料邏輯檢查全部通過。」此矛盾已於 `tests/test02_error_v4.txt` 與最終版本修正為「請修正錯誤資料後重新檢查。」

現有修正版程式：

```r
if (all(results)) {
  cat("最終結果：PASS\n")
  cat("七項資料邏輯檢查全部通過。\n")
} else {
  cat("最終結果：FAIL\n")
  cat("請修正錯誤資料後重新檢查。\n")
}
```

這能使總結依七項邏輯檢查結果選擇正確訊息。現行程式的缺失值檢查區塊重複，仍可整理，但不影響已保存的 PASS/FAIL 判定。原始 AI 對話與修改操作者待核對。

## A03｜資料來源與資料字典

### 現有資料與欄位說明
Destination 的 Source 欄實際包含 JMA、ERA5、Meteo-France SIM、NOAA GSOD 等名稱。這些是工作簿中的來源標記，不代表已核實每筆來源或授權。其餘重量與攜帶規則須區分量測、參考或自行假設。

| 欄位 | 說明 | 單位/型態 |
|---|---|---|
| Weight_g | 代表重量（模型作為眾數參數） | g、數值 |
| Min_g、Max_g | 最小與最大重量 | g、數值 |
| Unit | 每件物品的數量單位 | 文字 |
| Size_inch | 行李箱尺寸 | inch、數值 |
| Temperature_C | 目的地季節氣溫 | °C、數值 |
| Climate | 氣候分類 | 文字 |
| Source | 氣溫來源標記 | 文字 |
| Hot、Warm、Cool、Cold | 氣候對應攜帶數量倍率 | 0、1、2 |
| Rule | 攜帶數量規則 | Daily、Half、Third、Fixed |
| Mode_g | 購物重量的眾數參數 | g、數值 |

程式要求必要欄位不可缺失，物品名應唯一且兩張表一致；購物允許零重量。完整來源網址、下載日期、權利及參數設定依據仍應補齊。本次 ZIP 沒有獨立的 data_sources.md 或 data_dictionary.md。此節為依實際欄位整理的事後說明，非原始對話。

## A04｜AI Agent Skill 建立與應用

實際文件：`skills/luggage-validation/SKILL.md`。其目的為確保 Excel 格式與邏輯符合後續運算需求。

文件明確列出輸入、輸出、九步驟流程、重量限制、氣候分類、名稱與攜帶規則及失敗處理。技能也限制不得捏造缺失資料、不得未經同意修改原始 Excel、未執行不得宣稱通過，並承認格式驗證不能證明重量或氣溫來源的真實性。

依 Skill 文件，在專案根目錄執行：
```sh
Rscript skills/luggage-validation/validate.R luggage_Data.xlsx
Rscript skills/luggage-validation/validate.R tests/luggage_error.xlsx
```
以上為對應現有檔案的重現指令，而非宣稱本次重新執行。

原始建立 Skill 時的完整 Prompt 未取得。可用 Skill 文件、驗證程式、測試副本及實際輸出佐證成果；個別組員的 AI 啟用對話須另核對。

## A05｜正常與異常資料驗證測試

| 測試 | 輸入 | 預期 | 保存的實際結果 |
|---|---|---|---|
| T01 | luggage_Data.xlsx | PASS | tests/test01_normal_final.txt：PASS，七項邏輯檢查通過 |
| T02 | tests/luggage_error.xlsx | FAIL | tests/test02_error_final.txt：FAIL，指出 ID=1 的重量異常 |
| T03 | 異常資料的輸出提示 | FAIL 時不得宣告全數通過 | v3 有矛盾提示；v4、final 已改為修正後重查 |

T01 的必要欄位、數值型態及缺失值檢查也通過；T02 的其他六項邏輯檢查仍通過，唯獨物品重量檢查失敗。

T02 最終輸出摘錄：
> 物品重量檢查 ：FAIL
>
> 最終結果：FAIL
>
> 請修正錯誤資料後重新檢查。

測試檔名與內容相互印證，但本次是查閱已保存輸出，未重新執行 R。原始 AI 啟用過程、測試人員及原始對話需組員確認，不能將程式測試直接等同兩次已取得的 AI agent 對話。

## A06｜R 探索性資料分析與視覺化

實際檔案為 `Analysis.R`，使用 readxl 讀取資料，計算重量的三角分配理論期望值、變異數及標準差，並使用 ggplot2 呈現物品重量分布及不確定性。

實際程式片段：
```r
item$Mean_g <- (item$Min_g +
                  item$Weight_g +
                  item$Max_g) / 3
item$SD_g <- sqrt(item$Var_g2)
```

例如夏天衣服最小重量為100 g、代表重量210 g、最大重量350 g，因此理論平均數為 (100+210+350)/3 = 220 g；與 `output/item_statistics.csv` 一致，理論標準差約51.15 g。

依輸出檔，化妝品的理論標準差約252.79 g，大衣外套約247.16 g，冬天衣服約245.13 g。這些是基於設定分配的重量不確定性，不是實際旅客調查的樣本標準差。

已建立的分析成果：

- output/item_statistics.csv
- output/luggage_statistics.csv
- output/shopping_statistics.csv
- output/destination.csv
- figures/triangular_distribution.png
- figures/weight_uncertainty.png

另有模型比較圖、行李總重量分布、購物敏感度圖及模型一致性結果，屬組員二統計建模工作與組員一 R 分析的銜接成果，應依三人實際貢獻標示。原始 R 圖表開發對話未完整取得。

重現提醒：Analysis.R 使用 Luggage_Data.xlsx，但壓縮檔實際名為 luggage_Data.xlsx；區分大小寫的系統可能讀取失敗。建議在最終版本統一大小寫，並將 install.packages 與分析腳本分離。

## A07｜期末成果入口網頁（index.htm）製作

本項為組員一分工，目的為整合專題摘要、分工、展示、統計圖表、報告、PPT、影片、GitHub、AI 協作及資料來源等連結。入口網頁與 Streamlit 運算系統為不同成果。

本次 project.zip 未包含 index.htm 或 assets，故無法核實網頁的實際實作、AI 協作與連結測試。若成果在另一位組員電腦或另一個交件資料夾，請補入實際檔案與測試結果。

## 開發證據與待補事項

已查核：Excel 五張表、最終正常/異常測試資料及輸出、v3 到 v4 的錯誤提示修正、Skill 文件、R 分析程式及 CSV/圖表成果。

需核對：個人署名、實際操作者、AI 模型與原始 Prompt、完整資料來源與授權、兩次 AI Skill 啟用對話、index.htm 及其驗收紀錄。不得將事後分析說明、程式存在與人工貢獻當成同一件事。

公開 GitHub 時建議排除 .Rhistory、.Rproj.user、.DS_Store、__MACOSX、__pycache__ 等開發暫存與可能含私密資訊的檔案。
