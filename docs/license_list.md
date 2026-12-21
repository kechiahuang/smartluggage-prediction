# 授權與素材來源清單（License List）

- 專題：智慧行李重量預測系統與超重風險分析
- 組別：第三十一組（G31）
- 組員：盧泱勻、陳星妤、黃可嘉
- 整理及授權入口查詢日期：2026/12/21
- 對應查核版本：commit `3e1353cc397e6971fb81002e4c326e68a45476a1`
- 專案來源：https://github.com/kechiahuang/smartluggage-prediction
- 文件性質：全組素材與授權清單，不取代個人公開確認與授權表。

## 1. 小組自行製作的成果

| 項目 | 作者／提供者 | 檔案及來源 | 使用範圍與權利確認 |
|---|---|---|---|
| 物品重量實測、測試資料、資料字典 | 盧泱勻 | data/luggage_Data.xlsx、data/tests/、data_dictionary.md、data_sources.md | 自行實測與自訂資料可依作者同意作課程展示；混合的外部氣候資料另依第2節確認 |
| 攜帶及購物規則 | 第四組 | Packing_Rule、Shopping 工作表 | 專題自訂規則與模型假設；須確認全組公開範圍 |
| R 驗證與 AI Skill | 盧泱勻，AI 輔助 | data/luggage-validation/、model/project/Analysis.R | 課程專題程式；AI 使用依個別日誌揭露，公開授權待組員確認 |
| 統計模型與模擬 | 陳星妤，AI 輔助 | model/project/model.py、Simulation.py、test_model.py | 課程專題程式；公開授權待組員確認 |
| 互動網站 | 黃可嘉，AI 輔助 | app/app.py、README、requirements.txt | 課程專題程式；公開授權待組員確認 |
| 統計 CSV 與圖表 | 第四組 | model/project/output/、figures/ | 由專題資料與模型計算；衍生圖表應標示資料及程式來源，外部資料權利依第2節 |
| 報告、簡報及成果入口 | 第四組 | Word／PDF、PPT／PDF、index.htm | 原創內容與 AI 協作內容依使用紀錄揭露；完成後各組員確認版本與公開範圍 |
| AI 協作與開發日誌 | 三位組員 | AI_member1.md、AI_member2.md、AI_member3.md | 公開版僅留專題必要資訊，私人對話、學號及身分資料等另依教師規定保管 |

本次 ZIP 未發現獨立的專案 LICENSE 檔；因此不直接宣稱本組程式、文件或資料採 MIT、CC BY 或其他開放授權。僅在全部權利人確認後，按約定範圍公開；若另選開放授權，應經組員同意並排除非自己有權授權的第三方資料。

## 2. 外部資料與產品規格

作為行李箱重量參數的合理性比較依據，僅引用必要的產品重量規格及資料出處，不使用品牌照片、商標圖檔或行銷文案。原始重量參數的取得依據仍須確認。

| 來源／提供者 | 資料與用途 | 官方來源與授權 | 公開處理方式 |
|---|---|---|---|
| 日本氣象廳 JMA／Tokyo Climate Center | Destination 中東京、首爾、曼谷、紐約、北京、柏林的季節氣溫標記 | [氣候資料入口](https://www.data.jma.go.jp/tcc/tcc/products/climate/)、[Copyright & Disclaimer](https://ds.data.jma.go.jp/tcc/tcc/notice.html)。公告要求引用標明 JMA；網站素材及連結另有規範 | 未確認原始資料與版本前，不宣稱可自由再散布；核對各城市資料、適用條款與允許的連結方式 |
| Copernicus Climate Change Service／ECMWF | ERA5 單層月平均再分析資料；河內、雪梨標記 | [ERA5 monthly averaged data on single levels](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels-monthly-means?tab=download)，目前資料集頁標示 CC-BY licence | 若核實實際資料屬該資料集與授權版本，依其要求署名及說明處理方式；補原始子集及取用日期 |
| NOAA NCEI | Global Surface Summary of the Day（GSOD）；倫敦標記 | [官方 metadata／引用與使用限制](https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC00516/html)，列有建議引用及資料使用責任說明 | 補實際測站、資料子集及存取日期；遵循特定資料集使用條件，不自行推定所有資料均無限制 |
| Météo-France | SIM quotidienne；巴黎標記 | [data.gouv.fr 資料集](https://www.data.gouv.fr/datasets/donnees-changement-climatique-sim-quotidienne)，目前標示 Licence Ouverte / Open Licence 2.0 | 核實來源及版本後按適用條款標明提供者、來源及相關日期 |
| DAEBAC | PC防爆拉鍊行李箱（20吋）與仿生衣櫃行李箱（24、26、28、30吋） | [PC防爆拉鍊行李箱](https://www.daebac.com.tw/products/%E9%9D%92%E6%98%A5%E7%84%A1%E6%95%B5-%E4%B8%80%E7%9C%BC%E5%BF%83%E5%8B%95%F0%9F%92%98-%E7%99%BB%E6%A9%9F%E7%AE%B1-%E8%A1%8C%E6%9D%8E%E7%AE%B1-pc%E8%A1%8C%E6%9D%8E%E7%AE%B1-%E6%8B%89%E9%8F%88%E8%A1%8C%E6%9D%8E%E7%AE%B1-100-pc-%E9%98%B2%E7%88%86%E6%8B%89%E9%8F%88-20%E5%90%8B24%E5%90%8B26%E5%90%8B)、[仿生衣櫃行李箱](https://www.daebac.com.tw/products/%E4%BB%BF%E7%94%9F%E8%A1%A3%E6%AB%83-%E5%85%A7%E8%A3%A1%E5%B8%B6%E9%9A%94%E6%9D%BF-%E8%A1%8C%E6%9D%8E%E7%AE%B1-%E6%8B%89%E9%8D%8A%E8%A1%8C%E6%9D%8E%E7%AE%B1-%E6%93%B4%E5%85%85%E8%A1%8C%E6%9D%8E%E7%AE%B1-%E7%99%BB%E6%A9%9F%E7%AE%B1-%E6%97%85%E8%A1%8C%E7%AE%B1-20%E5%90%8B24%E5%90%8B26%E5%90%8B28%E5%90%8B30%E5%90%8B) | 2026/12/21補充重量規格比對，非原始建表來源；僅記錄必要的數值及出處，不使用品牌照片、商標圖檔或行銷文案，不宣稱取得其素材再散布授權 |

氣候表中的 40 筆數值尚未逐筆對應原始資料；詳細蒐集範圍見 [data_sources.md](data_sources.md)。正式公開版須先完成來源及權利核對；如無法確認，應經教師同意改用有明確權利的示例參數或受限交件，並保留必要查核證據。現有資料、程式及 GitHub 並未因本清單而變更。

## 3. 使用的開源程式套件

依 `app/requirements.txt` 及 `Analysis.R` 整理。以下為官方授權種類或說明入口；Python 版本以目前需求檔所列為準，R 套件實際安裝版本待補。若交件包含套件原始碼或二進位檔，應再依相應版本的 LICENSE、NOTICE 及相依套件條款處理；本清單不改變原套件權利。

| 套件／開發者 | 版本 | 用途 | 授權／官方來源 |
|---|---|---|---|
| NumPy／NumPy developers | 2.4.6 | 三角分配抽樣、向量運算 | BSD；[官方](https://numpy.org/about/) |
| pandas／pandas developers | 3.0.3 | CSV、資料合併與整理 | BSD 3-Clause；[官方授權說明](https://pandas.pydata.org/docs/getting_started/overview.html#license) |
| Matplotlib／Matplotlib developers | 3.10.9 | 重量分布與風險圖 | 基於 PSF 授權之 Matplotlib license；[官方](https://matplotlib.org/stable/project/license.html) |
| openpyxl／Eric Gazoni、Charlie Clark 等 | 3.1.5 | Excel 資料匯出 | MIT/Expat；[官方](https://openpyxl.readthedocs.io/en/latest/) |
| pytest／pytest contributors | 9.2.0 | 測試環境 | MIT；[官方](https://docs.pytest.org/en/stable/license.html) |
| Streamlit／Streamlit contributors | 1.68.0 | 互動網站 | Apache-2.0；[官方原始碼](https://github.com/streamlit/streamlit/blob/develop/lib/pyproject.toml) |
| readxl／tidyverse contributors | 待確認 | R 讀取 Excel | MIT + file LICENSE；[CRAN](https://cran.r-project.org/package=readxl) |
| ggplot2／tidyverse contributors | 待確認 | R 視覺化 | CRAN 目前列 MIT + file LICENSE；舊版本授權可能不同，須核對實際安裝版。[CRAN](https://cran.r-project.org/package=ggplot2) |

## 4. 圖片、字型、影片與 AI 內容

| 素材 | 提供者及來源 | 授權／使用處理 |
|---|---|---|
| 三角分配、重量不確定性、重量分布、基準比較、購物敏感度圖 | 第四組；model/project/figures/ 下五個 PNG，由統計程式產生 | 使用自有分析成果，標示資料來源、情境及單位；衍生資料權利依第2節 |
| 期末簡報內兩張圖 | 2026/12/20 提供的簡報內嵌 PNG；圖中文字標示來源為專題重量分布、weight_result.csv 與購物敏感度輸出 | 為專題結果的重新呈現，確認製圖者及數值版本；非原始 PNG 原封不動的副本 |
| Noto Sans TC | 簡報 XML 所載字型；[Google Fonts 字型資料](https://github.com/google/fonts/blob/main/ofl/notosanstc/METADATA.pb) | 官方標示 OFL；如另行附字型檔，保留適用授權與著作權標示 |
| 其他字型、網站圖片、圖示、Logo、簡報樣板 | 以最終交件版本為準 | 現有素材未逐一驗明，不宣稱無外部素材；若新增或包含第三方素材，補作者、來源、授權 |
| 成果示範影片、背景音樂、音效 | 影片尚未取得查核 | 建議採組員自錄畫面及聲音、不使用未授權音樂；使用第三方或 AI 生成素材時另行揭露及確認授權 |
| AI 生成及協作內容 | ChatGPT；三位組員 AI 使用日誌 | 依各自原始使用紀錄揭露；人工查核、保留必要引用，不將 AI 輸出視為外部資料已取得權利的證明 |
