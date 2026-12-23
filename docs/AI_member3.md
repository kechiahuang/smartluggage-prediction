# 組員三｜AI 協作與開發日誌：互動式系統與軟體工程

專題：智慧行李重量預測系統與超重風險分析  
組別：第三十一組  
負責組員：黃可嘉  
使用工具：ChatGPT、Python、Streamlit、NumPy、pandas、Matplotlib、openpyxl、pytest、GitHub、Streamlit Community Cloud  
AI 使用方案：ChatGPT（免費方案）
開發及查核：2026/12/11–12/20

紀錄方式：依實際開發流程整理 AI 協作、程式設計、人工判斷及測試證據。P01–P04、P06 為組員確認曾實際送出的原始提問；其餘為設計說明與成果查核。完整 AI 回應、人工採納理由與交叉審查者尚須本人核對。

分工範圍：工作 15–21（Streamlit 架構、功能整合、風險視覺化、介面改善、測試除錯、GitHub 與環境、網站部署）。統計模型由組員二提供；成果入口 index.htm 由組員一負責。

## C01（工作 15）｜Streamlit 互動式系統基礎架構

### Define / Plan：將統計模型轉為可操作系統

將資料與計算和網站呈現分開，以 model.py 負責資料讀取、推薦規則及蒙地卡羅模擬，app.py 負責輸入、顯示及下載。使用者從側邊欄選擇國家、季節、天數、行李箱尺寸、購物程度與重量限制。

### 設計推理：區分輸入的影響範圍

推薦物品由國家、季節與天數決定；行李箱尺寸影響空箱重量，購物程度影響回國重量，航空公司限重影響風險判定。若修改限重就重新改變推薦清單或重量分布，反而混淆了規則與風險的定義。將 get_packing_list() 與 predict_luggage() 分開，既能重複利用模型，也能逐項驗證介面行為。

### Code：新版系統架構

```python
climate, packing_list = get_packing_list(country, season, days)
prediction = predict_luggage(
    country=country, season=season, days=days, size=size,
    shopping_level=shopping_level, weight_limit=weight_limit,
    custom_quantities=custom_quantities
)
```

新版 app/app.py 已包含六個功能分頁：行李清單、重量與風險、購物分析、減量建議、模型比較、下載清單。程式結構已取得，模型函數測試見 C05。

---

## C02（工作 16）｜互動式系統功能擴充與整合

### 原始 Prompt P01｜個人化行李清單整合

> 目前智慧行李重量預測系統使用 Streamlit 建立互動式介面，但建議行李清單與物品重量表格的資訊重複，希望將兩者整合為一張可編輯表格。
>
> 請使用 Python 修改 `app.py`，保留 Item、Quantity、Mean_g 欄位，並新增各項物品預測總重量（kg）。使用者只能透過非負整數調整攜帶數量，其他欄位不得修改。
>
> 修改數量後，系統必須透過 `custom_quantities` 重新計算行李重量及超重機率。不得修改原始 Excel 資料、CSV 欄位或既有統計模型。
>
> 請提供完整修改程式碼、放置位置及修改理由，並設計數量增加、減少、設為零及輸入負數的測試，列出預期結果。

### Review / Code：個人化清單

P01 提出將推薦清單與重量表整合，只開放修改數量，不容許直接更改物品名稱或單件平均重量。最新版使用逐列四欄配置與 st.number_input，而非 st.data_editor，以加減按鈕實現非負整數輸入。

```python
quantity = st.number_input(
    label=f"{item_name}攜帶數量",
    min_value=0,
    value=int(row["Quantity"]),
    step=1, format="%d",
    key=f"qty_{country}_{season}_{days}_{index}"
)
custom_quantities[item_name] = int(quantity)
item_total = quantity * mean_weight / 1000
```

上段摘錄簡化顯示參數。由同一份 custom_quantities 重新計算預測，並以修改後的 edited_list 提供下載與分析，避免介面重量和模型數量採用不同資料。物品重量以 g 儲存，在顯示總重量時除以 1000 換算 kg，且不得直接更動 Excel 或 CSV。

### 原始 Prompt P02｜攜帶物品數量規則修正

> 目前行李清單依據旅遊天數與資料庫中的攜帶規則計算物品數量，但部分貼身衣物的建議數量可能不符合實際旅遊情境。
>
> 以七天六夜為例，假設使用者出發當天已穿著一套衣物，請檢查 `model.py` 中的 `base_quantity()` 函數及相關資料庫規則，判斷額外攜帶數量是否合理。
>
> 請區分需要每天更換的物品與可重複使用的物品，不得任意改動其他物品的攜帶規則。如存在不明確的旅行假設，應先提出澄清問題。
>
> 請列出修改前後的計算方式，並針對一天、七天及十四天的旅遊情境提供預期測試結果。

### 設計推理與查核：天數和攜帶數不同

若假設出發當天已穿著一套貼身衣物，額外準備數量可考慮 max(days - 1, 0)，但是否另備一套、是否洗衣等應先確認；不能把所有 Daily 物品無條件改為相同規則。

目前 GitHub 快照中的 model/project/model.py 的 base_quantity() 仍以 days、ceil(days/2)、ceil(days/3)、1 分別處理 Daily、Half、Third、Fixed。實測 Daily 在 1、7、14 天回傳 1、7、14；若目標是出發當天不計入貼身衣物，應為 0、6、13（此為待確認的設計目標，不是目前結果）。新版 README 的基本情境數值亦與封裝的模型不同，定稿需統一模型及資料版本。

### Code：行李減量與下載

新版 app.py 已實作貪婪減量：必要物品維持使用者數量、基本衣物至少保留一件（原本為零則維持零），在候選物品中選擇單件平均重量最大的減少一件，重算回國風險，直到風險 ≤ 5% 或無可減物品。使用 suggested_quantities = custom_quantities.copy() 避免直接覆寫使用者清單。

此方法不保證以最少件數或最低犧牲成本達到全域最佳解；無可減物品時也不保證能達標。程式另以 BytesIO 產生 Excel、以 UTF-8-SIG 產生 CSV，下載內容依自訂清單更新。完整介面操作及下載檔內容仍需由組員實際驗收。

成果：app/app.py；model/project/model.py。

---

## C03（工作 17）｜行李重量與超重風險視覺化

### Define / Plan：顯示統計結果而非單一重量

網站呈現出國及回國平均重量、標準差、95% 預測區間、超重機率與風險等級；透過 Matplotlib 顯示重量分布，並呈現購物敏感度、減量前後比較，以及固定重量與機率模型比較。

### 設計推理

超重機率以模擬重量大於限重的比例估計；95% 預測區間採模擬結果的第 2.5 與 97.5 百分位數，不是平均重量的信賴區間。固定重量只給單一估計，無法呈現隨機重量的不確定性。購物敏感度應固定其他輸入與 custom_quantities，只變購物程度，才容易解釋差異。

### Review / Test

新版 app.py 已有上述圖表與數字的顯示程式。基本情境中封裝模型輸出的回國超重率為 0%，這只表示 10,000 次模擬未見超重，不代表真實風險一定為零。線上畫面與圖表標籤須附組員實際操作截圖。

---

## C04（工作 18）｜使用者介面設計與操作流程改善

### 原始 Prompt P03｜網站介面與配色改善

> 請改善智慧行李重量預測系統的 Streamlit 使用者介面，使網站具有簡潔、清楚且容易操作的風格。
>
> 網站以米白色作為主要背景，搭配容易辨識的深色文字，保留原有旅遊條件輸入、行李清單、重量預測及風險分析功能。
>
> 請使用 Python 或 Streamlit 支援的主題設定進行修改，不得改變核心統計模型及資料內容。
>
> 請提供需要修改的檔案、設定內容及修改位置，並確認側邊欄、表格、按鈕、圖表及文字具有足夠辨識度。若有樣式設定無法套用，請說明原因及替代方案。

### Review / Code：版面及配色

新版 app.py 使用 CSS 設定主要米白背景 #FAF8F3、深色文字 #51463C、側邊欄 #F0E9DD，並以六個分頁區分操作目的。數量以加減按鈕調整，單件重量與衍生總重量保持唯讀，避免使用者誤改模型資料。

### Reflect：介面設計與限制

介面樣式獨立於統計模型，配色調整不應重寫三角分配或修改資料。CSS 依賴 Streamlit 元件標記，升級後可能失效；須確認桌面及手機的文字對比、表格、按鈕及圖表。現有程式證明樣式已設定，但本次未執行瀏覽器畫面驗收。

---

## C05（工作 19）｜系統自動化測試與除錯

### 原始 Prompt P04｜Python 模型除錯

> 執行 `python test_model.py` 時，Python 在匯入 `model.py` 的過程中出現 `NameError: name 'prediction' is not defined`。
>
> 請根據錯誤訊息及提供的程式碼，檢查變數作用範圍、函數回傳值與模組匯入時的執行流程，找出錯誤根本原因。
>
> 請採用最小修改原則，不得改變三角分配公式、蒙地卡羅模擬方法、隨機種子及既有資料內容。
>
> 請提供修改前後的程式碼、修改位置及重新測試指令，確認模型能正常匯入，並成功輸出出國與回國重量的平均數及標準差。不得在未執行測試的情況下宣稱修正成功。

### 設計推理：先定位錯誤範圍

模組匯入會執行頂層敘述；若在變數建立之前引用 prediction，可能觸發 NameError。應先依 traceback 列號與作用範圍定位，避免為了修正匯入問題而改動統計公式。現有 model.py 可正常匯入，app.py 在完成輸入與清單後才呼叫 predict_luggage()；原錯誤版本及完整 traceback 尚未取得，不能直接斷言當時根因或實際修改行數。

### Test：補充函數實測（2026/12/20，ChatGPT 查核）

使用最新 ZIP 中的 model/project/model.py 與同資料夾 output CSV；日本、冬天、7 天、28 吋、少量購物、23 kg、10,000 次，seed=123。未修改原始程式或資料。

| 測試 | 預期 | 實際結果 | 判定 |
|---|---|---|---|
| 匯入與基本預測 | 可取得平均及標準差 | 出/回國平均 15.92368 / 17.08643 kg；SD 0.78621 / 0.84348 kg | PASS |
| 28 吋改 24 吋 | 數量相同，平均重量改變 | 數量完全相同；出國平均 15.92368 → 15.33874 kg | PASS |
| 限重 23 改 17 kg | 重量分布不變，風險增加 | 回國模擬陣列相同；風險 0% → 53.77% | PASS |
| 內衣褲 7 → 8 組 | 出國平均增加 | 16.04692 kg | PASS |
| 內衣褲 7 → 6 組 | 出國平均減少 | 15.80084 kg | PASS |
| 內衣褲設為 0 | 可移除該物品 | 15.03097 kg | PASS |
| 內衣褲設為 -1 或 1.5 | 拒絕非法數量 | ValueError：物品數量必須為非負整數 | PASS |

這是對目前封裝模型的函數測試，不等同實際瀏覽器按鈕與最新部署驗收。

### Test：已保存自動化測試

app/docs/test_results.txt 記載 Python 3.13.13、pytest 9.2.0，18 項測試全部通過（0.40 秒）。包含理論平均與標準差、風險範圍、預測區間、可重現性、旅遊天數、零數量、不購物、限重變動及非法輸入。

> 18 passed in 0.40s

該結果為先前保存的測試輸出；此次 GitHub ZIP 未包含 test_validation.py，因此目前無法重跑完整 18 項。應補上實際測試腳本與對應版本，以便教師與非主要作者重現。新版 README 數值與封裝模型不同，不能將兩者當作相同版本的測試。

---

## C06（工作 20）｜GitHub 版本管理、README 與執行環境設定

### 原始 Prompt P06｜GitHub 版本管理與協作

> 本專題由三位組員共同開發，分別負責資料工程與 AI Agent、統計建模與模擬分析，以及互動式系統與軟體工程。
>
> 請根據目前專案資料夾建立 GitHub 協作架構，明確區分原始資料、分析程式、核心模型、Streamlit 網站、AI Skill、測試紀錄及專題文件。
>
> 請保留既有程式相依關係與資料讀取路徑，不得任意移動、刪除或覆蓋檔案。不得公開帳密、API 金鑰、個人資料及私密評量紀錄。
>
> 請逐步說明如何邀請組員、上傳個人負責的檔案、建立 commit、管理版本及製作固定交件版本，並提供 README 與環境設定檔的必要內容。
>
> 最後請設計驗收流程，由非主要作者依照 README 重新執行系統，確認資料完整性、套件版本及網站功能。

### Review / Code：目錄與重現性

GitHub：https://github.com/kechiahuang/smartluggage-prediction

12/20 提供之 GitHub ZIP 標記 commit：`8923b0f3a3ee74f4c7ba5c47c11b50a969eeeaeb`。

| 實際路徑 | 用途 |
|---|---|
| data/ | Excel、Skill、R 驗證與測試證據 |
| model/project/ | R 分析、Python 模型、CSV 與圖表、開發日誌 |
| app/app.py | 新版互動網站 |
| app/README.md | 功能、環境、執行與網站說明 |
| app/requirements.txt | Python 相依套件與版本 |
| app/docs/test_results.txt | 保存的 18 項測試結果 |

README 列明 Python 3.13 與 Streamlit、NumPy、pandas、Matplotlib、openpyxl、pytest 等依賴。設計重點是固定相依版本及資料路徑，讓他人不需要作者電腦的絕對路徑即可重現。

### Review / Test：重現性待修正事項

新版 app/app.py 直接 from model import，但 model.py 在 model/project/，app/ 內沒有相同模組。README 仍以舊的單一 project/ 目錄描述執行方式。可先在 repo 根目錄採以下指令（本次僅核對路徑，未執行 Streamlit）：

```sh
python -m pip install -r app/requirements.txt
PYTHONPATH="$PWD/model/project" python -m streamlit run app/app.py
```

部署版本應採一致的匯入路徑、測試腳本與 requirements 設定；避免新版 app 搭配舊版模型。補齊 test_validation.py、統一 README 數據及檔案架構；清除不必要的 __pycache__、避免兩份 AI_usage.md 空檔混用，並固定交件 commit／release。請非主要作者依定稿 README 重跑並保存具名結果。

---

## C07（工作 21）｜Streamlit Cloud 網站部署與線上測試

### Define / Plan

線上部署讓旅客無須安裝 Python 即可操作，入口網頁 index.htm 則負責連結報告、簡報及網站成果，兩者用途不同。

### Review / Test

新版 app/README.md 已記載部署網址：

https://smart-luggage-2026.streamlit.app/

README 記載已部署至 Streamlit Community Cloud；此次未實際開啟線上網站或取得部署日誌，因此不宣稱已完成線上驗收。應由另一位組員以瀏覽器測試六個分頁、數量修改、圖表、減量建議及 Excel／CSV 下載，並確認部署使用的 commit 與固定交件版本一致。

---

## C08｜Prompt 品質評量與改善

- 日期：2026/12/20 整理
- 負責組員：黃可嘉
- 評量主題：Streamlit 輸入與輸出連動

### 修改前 Prompt（原始摘錄）

> 我改變我的行李箱重量 為什麼東西沒有變

### 修改後 Prompt（預定使用）

> 我在做行李重量預測的 Streamlit 網站，改行李箱尺寸後清單沒有變。我想清單應只跟國家、季節、天數有關，尺寸會改變總重量，限重不應改變原始重量分布，但會影響超重機率、建議購物重量及減量建議。請幫我檢查 app.py 呼叫模型的方式。
>
> 不要改原始資料或重寫統計模型。用日本冬天7天、少量購物，先比較28吋和24吋，再把23 kg限重改成17 kg。列出應變及不應變的結果、實際錯誤及必要修改；測不到的介面先跟我確認。

### AI 審查與人工判斷／驗證

將原始「沒有變」拆解成清單數量、重量分布及超重風險三個輸出。C05 的實測顯示尺寸變動時清單相同但總重量改變；限重變動時重量陣列相同而回國超重率增加。這說明應先釐清預期行為，再決定是否修改程式。改善後提示為期末新擬文字，實際使用及 AI 回應待保存；自評不代表教師實際給分。

---

## AI 使用揭露與公開處理

- AI 主要用途：介面需求討論、程式語法、模型串接、除錯、版本管理與重現性。
- 人工驗證：以輸入依賴關係、單位換算、非負整數條件、測試輸出及固定版本查核 AI 建議。
- 證據：各節原始 Prompt、app/app.py、model/project/model.py、app/docs/test_results.txt、app/README.md、app/requirements.txt。
- 待補：實際 AI 模型／訂閱／API、原始回應及人工採納或拒絕理由、修改前後 commit、部署及非作者重跑驗收。
- 公開處理：不公開帳密、API 金鑰、完整學號、私人對話及未授權資料。
