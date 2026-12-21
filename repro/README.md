# G31 智慧行李重量預測系統－成果重現說明

## 1. 專案與執行環境

- [GitHub Repository](https://github.com/kechiahuang/smartluggage-prediction)
- [完整安裝與執行教學](../README.md)
- [Python 套件版本](../app/requirements.txt)

## 2. 公開資料

- [Excel 原始資料庫](../data/luggage_Data.xlsx)
- [資料字典](../docs/data_dictionary.md)
- [資料來源](../docs/data_sources.md)
- [授權清單](../docs/license_list.md)

## 3. 統計分析與系統重現

- [R 統計分析](../model/project/Analysis.R)
- [Python 蒙地卡羅模擬](../model/project/Simulation.py)
- [核心預測模型](../model/project/model.py)
- [Streamlit 互動式系統](../app/app.py)

依照專案 README 的執行步驟，可重新執行統計分析、模擬及互動式網站。

## 4. 測試與驗證

- [核心模型測試](../model/project/test_model.py)
- [模型驗證結果](../model/project/output/model_validation.csv)
- [AI Skill](../data/luggage-validation/SKILL.md)
- [正常與異常資料測試](../data/tests/)
- [系統測試紀錄](../app/docs/test_results.txt)

## 5. 固定交件版本

待全組完成最終確認後，建立 GitHub Release，並記錄正式版本標籤及對應 Commit ID。

## 6. 模型限制

本系統根據三角分配及蒙地卡羅模擬估計行李重量與超重風險，結果受資料來源、參數設定及模型假設限制，不代表實際旅客的實測超重機率。