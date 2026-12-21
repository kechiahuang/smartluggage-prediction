# 資料字典（Data Dictionary）

- 專題：智慧行李重量預測系統與超重風險分析
- 組別：第三十一組（G31）
- 資料負責人：盧泱勻
- 文件更新日期：2026/12/21
- 對應資料版本：commit `3e1353cc397e6971fb81002e4c326e68a45476a1`
- 原始資料：`data/luggage_Data.xlsx`
- 資料來源及權利：見 [data_sources.md](data_sources.md)。

## 1. 資料表概覽

| 工作表 | 分析單位 | 有效列數 | 欄位數 | 唯一鍵／查詢鍵 |
|---|---|---:|---:|---|
| Item_Weight | 一類物品的單位重量 | 19 | 7 | ID、Item（各自唯一） |
| Luggage | 一種行李箱尺寸 | 5 | 5 | ID、Size_inch（各自唯一） |
| Destination | 一個城市的一個季節 | 40 | 6 | Country + City + Season；現行系統以 Country + Season 查詢 |
| Packing_Rule | 一類物品的攜帶規則 | 19 | 6 | Item |
| Shopping | 一種購物程度 | 4 | 4 | Shopping_Level |

共 87 筆有效資料列，不含表頭、整列空白及格式列。不同表的分析單位不同，87 筆不能視為 87 位旅客或 87 次獨立觀測。

### 共通規範

- 型態為欄位的邏輯型態；Excel 數字讀入 R/Python 時可能為浮點型態。
- 原始表全部欄位皆應有值；空白、NA 或無法辨識的編碼不得直接填成 0。應追查來源並重新驗證。
- 重量及重量參數皆以公克（g）記錄；氣溫為攝氏（°C），行李箱尺寸為英吋（inch）。數量以 Unit 所定義的計量單位表示。
- 五表未包含姓名、學號、聯絡方式、帳密等個人識別資訊；本資料字典欄位敏感性均為非個人識別資料。資料是否可公開仍須另確認權利。

## 2. Item_Weight：物品重量

| 欄位 | 型態 | 單位／編碼 | 定義及允許值 | 缺失規則 |
|---|---|---|---|---|
| ID | 整數 | 識別碼 | 物品識別編號，現有 1–19；不可重複 | 不可缺 |
| Category | 文字 | 類別 | 夏天衣物、冬天衣物、通用衣物、生活用品 | 不可缺 |
| Item | 文字 | 物品名稱 | 唯一物品名稱，須與 Packing_Rule 一致 | 不可缺 |
| Weight_g | 數值 | g／Unit | 單位代表重量，作為三角分配眾數 | 不可缺 |
| Min_g | 數值 | g／Unit | 單位重量下限，大於 0 且不大於 Weight_g | 不可缺 |
| Max_g | 數值 | g／Unit | 單位重量上限，不小於 Weight_g | 不可缺 |
| Unit | 文字 | 件、組、雙、條、支、個 | 一單位物品的計量方式 | 不可缺 |

重量限制：0 < Min_g ≤ Weight_g ≤ Max_g。例如夏天的衣服為 100、210、350 g／件；內衣褲代表重量為 130 g／組，而非 130 g／件。代表重量不一定等於期望值。

## 3. Luggage：行李箱重量

| 欄位 | 型態 | 單位／編碼 | 定義及允許值 | 缺失規則 |
|---|---|---|---|---|
| ID | 整數 | 識別碼 | 行李箱資料識別編號，現有 1–5；不可重複 | 不可缺 |
| Size_inch | 整數 | inch | 行李箱尺寸，現有 20、24、26、28、30；不可重複 | 不可缺 |
| Weight_g | 數值 | g／箱 | 空箱代表重量，模型作為眾數 | 不可缺 |
| Min_g | 數值 | g／箱 | 空箱重量下限，大於 0 且不大於 Weight_g | 不可缺 |
| Max_g | 數值 | g／箱 | 空箱重量上限，不小於 Weight_g | 不可缺 |

例如 28 吋空箱設定為 3,800、5,200、6,000 g。這是空箱重量參數，不是航空公司的行李限重或最大可載重量。

## 4. Destination：旅遊目的地及氣候

| 欄位 | 型態 | 單位／編碼 | 定義及允許值 | 缺失規則 |
|---|---|---|---|---|
| Country | 文字 | 國家名稱 | 日本、韓國、泰國、美國、越南、中國、澳洲、英國、法國、德國 | 不可缺 |
| City | 文字 | 城市名稱 | 對應目的地城市；目前每國一城 | 不可缺 |
| Season | 文字 | 春天、夏天、秋天、冬天 | 季節標記；季節月份定義須由來源確認 | 不可缺 |
| Temperature_C | 數值 | °C | 季節代表氣溫；允許負值 | 不可缺 |
| Climate | 文字 | 炎熱、溫暖、涼爽、寒冷 | 由 Temperature_C 依門檻分類 | 不可缺 |
| Source | 文字 | JMA、ERA5、NOAA GSOD、Meteo-France SIM | 氣候資料來源標記；不等於已驗證的原始資料引用 | 不可缺（現行驗證腳本尚未將此欄納入必要欄位檢查） |

| 氣候分類 | 溫度條件 | Packing_Rule 對應欄位 |
|---|---|---|
| 炎熱 | T ≥ 25 | Hot |
| 溫暖 | 18 ≤ T < 25 | Warm |
| 涼爽 | 10 ≤ T < 18 | Cool |
| 寒冷 | T < 10 | Cold |

此為專題自訂分類，不是通用氣候分類或即時氣象預報。

## 5. Packing_Rule：攜帶規則

| 欄位 | 型態 | 單位／編碼 | 定義及允許值 | 缺失規則 |
|---|---|---|---|---|
| Item | 文字 | 物品名稱 | 與 Item_Weight.Item 一對一對應且唯一 | 不可缺 |
| Hot | 整數 | 0、1、2 | 炎熱環境的攜帶倍率 | 不可缺 |
| Warm | 整數 | 0、1、2 | 溫暖環境的攜帶倍率 | 不可缺 |
| Cool | 整數 | 0、1、2 | 涼爽環境的攜帶倍率 | 不可缺 |
| Cold | 整數 | 0、1、2 | 寒冷環境的攜帶倍率 | 不可缺 |
| Rule | 文字 | Daily、Half、Third、Fixed | 依天數計算基礎數量的規則 | 不可缺 |

旅遊天數 d 必須為正整數，推薦數量 = 基礎數量 × 氣候倍率。

| Rule | 基礎數量 | 7 天範例 |
|---|---|---:|
| Daily | d | 7 |
| Half | ceil(d / 2) | 4 |
| Third | ceil(d / 3) | 3 |
| Fixed | 1 | 1 |

倍率 0 表示預設不攜帶、1 表示基礎數量、2 表示基礎數量的兩倍。使用者可在模型支援的自訂數量中調整；不直接修改原始表。此表為建議規則而非實際旅行行為觀測。

## 6. Shopping：購物重量

| 欄位 | 型態 | 單位／編碼 | 定義及允許值 | 缺失規則 |
|---|---|---|---|---|
| Shopping_Level | 文字 | 不購物、少量購物、中量購物、大量購物 | 購物情境識別鍵，不可重複 | 不可缺 |
| Min_g | 數值 | g | 額外購物總重量下限，允許 0 | 不可缺 |
| Mode_g | 數值 | g | 額外購物總重量的最可能值（眾數） | 不可缺 |
| Max_g | 數值 | g | 額外購物總重量上限 | 不可缺 |

| 購物程度 | Min_g | Mode_g | Max_g |
|---|---:|---:|---:|
| 不購物 | 0 | 0 | 0 |
| 少量購物 | 500 | 1000 | 2000 |
| 中量購物 | 2000 | 4000 | 6000 |
| 大量購物 | 5000 | 8000 | 12000 |

限制：0 ≤ Min_g ≤ Mode_g ≤ Max_g。三值相同時為固定值。此欄已表示全部購物重量，不再乘旅遊天數。

## 7. 衍生資料與分析輸出

R 程式 model/project/Analysis.R 負責原始資料整理及理論統計量計算，Python 程式 model/project/Simulation.py 負責蒙地卡羅模擬、模型一致性驗證及購物敏感度分析。分析成果統一儲存於 model/project/output/。

| CSV | 新增欄位 | 定義、單位與型態 |
|---|---|---|
| item_statistics、luggage_statistics、shopping_statistics | Mean_g、Var_g2、SD_g | 三角分配期望值（g）、變異數（g²）、標準差（g）；數值 |
| destination | Expected_Climate | 依氣溫門檻重算的氣候；文字 |
| packing_rules | 無 | Packing_Rule 匯出 |
| packing_result | Multiplier、Base_Qty、Quantity | 選定氣候倍率、基礎數量、最終數量；非負整數 |
| packing_result | Total_Mean_g、Baseline_g、Total_Var_g2 | 數量 × 單件期望（g）、數量 × 代表重量（g）、獨立抽樣下數量 × 單件變異數（g²）；數值 |
| weight_result | Stage、Baseline_kg、Expected_kg、Remaining_kg、Variance_kg2、SD_kg、Difference_kg | 出／回國（文字）、固定重量、理論平均、限重減理論平均、變異數（kg²）、標準差、理論平均減固定重量；其餘皆 kg |
| model_validation | Stage、R_Mean、Python_Mean、R_SD、Python_SD、Mean_Error、SD_Error、Validation | 出／回國、兩法的平均及標準差、絕對誤差（皆 kg）、PASS／FAIL |
| shopping_sensitivity | Shopping_Level、Mean_kg、Overweight_Risk、Risk_Level | 購物程度、平均回國重量（kg）、超重比例（0–1，顯示百分比時乘100）、風險等級（文字） |

計算：a = Min_g、m = Weight_g 或 Mode_g、b = Max_g；Mean_g = (a+m+b)/3；Var_g2 = (a²+m²+b²−am−ab−mb)/18；SD_g = sqrt(Var_g2)。g 換算 kg 除以 1000，g² 換算 kg² 除以 1,000,000。衍生值不得以任意填補缺失參數生成。

## 8. 整合與品質規則

- Item_Weight.Item ↔ Packing_Rule.Item 為一對一合併，現有 19 對 19 完全匹配，雙向未配對比例均為 0/19。Python 使用一對一合併驗證。
- Destination 依 Country + Season 取唯一一列，再由 Climate 選擇攜帶倍率。目前國家與城市一對一，未來新增城市時須把 City 納入模型及介面。
- Luggage 依 Size_inch 查詢，Shopping 依 Shopping_Level 查詢；每次模擬各取一列。
- 本次 2026/12/20 直接讀取 Excel：五表有效列均無缺失值、無整列重複；現有資料鍵一致，氣候門檻與欄位規則符合。未修改資料。
- 保存的驗證腳本 `data/luggage-validation/validate.R` 檢查格式與七項邏輯規則；正式資料 PASS，異常副本 `data/tests/luggage_error.xlsx` FAIL。原始 R 輸出見 `data/tests/test01_normal_final.txt`、`data/tests/test02_error_final.txt`。
- 現行 R 腳本未將 Source 納入必要欄位／缺失值清單，且目的地鍵只檢查 Country + City + Season；未來須補查 Source 與模型所使用的 Country + Season。以上為文件規範與現有程式的差異，並未修改程式。
- 驗證只能確認格式與邏輯，不能證明實測、氣溫來源及假設具有代表性。
