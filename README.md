# 交通事故データ分析・可視化ツール

このプロジェクトは、交通事故データをPythonで分析・可視化するツールです。  
**地図上で事故地点を可視化**し、**発生傾向をグラフ化・Excelレポート化**までを自動で行います。  

---

## 概要

事故発生の傾向を多角的に可視化します。  
pandas によるデータ処理、matplotlib による統計グラフ作成、folium による地図描画、openpyxl によるExcelレポート出力を組み合わせ、 「**事故分析業務の自動化**」をテーマに構成しています。
**実際の業務で使用する為に作成したので、データ内の事故内容や発生場所などは一部加工しております。**

---

##  機能一覧

| 機能 | 内容 | 出力先 |
|------|------|--------|
| ・事故地点マップ | Foliumで事故発生地点を地図上に可視化 | `output/html/accident_map.html` |
| ・事故発生月推移グラフ | 月ごとの事故件数を折れ線グラフ化 | `output/images/accident_trend.png` |
| ・事故発生場所ランキング | 発生件数の多い場所を棒グラフで表示 | `output/images/accidents_by_location.png` |
| ・ドライバー別事故件数 | 2件以上事故を起こしたドライバーを抽出 | `output/images/driver_accidents.png` |
| ・損傷部位TOP5 | 損傷が多い車両部位を集計 | `output/images/damaged_parts_top5.png` |
| ・Excelレポート | すべてのグラフをExcelに自動貼付 | `output/excel/Accident_Report.xlsx` |

---

##  使用技術

| 分類 | ライブラリ / 技術 |
|------|------------------|
| データ処理 | pandas |
| 可視化 | matplotlib, folium |
| ファイル出力 | openpyxl |
| フォルダ操作 | pathlib |
| フォント対応 | Yu Gothic（日本語フォント） |

---

## ディレクトリ構成

accident_analysis_project/
│
├─ data/
│ └─ accident_data_dummy.xlsx # ダミー交通事故データ
│
├─ src/
│ ├─ car_accident_map.py # 地図生成スクリプト
│ └─ car_accident_report.py # グラフ＆Excel出力スクリプト
│
├─ output/
│ ├─ html/ # 地図出力
│ ├─ images/ # グラフ画像出力
│ └─ excel/ # Excelレポート出力
│
└─ README.md

---

## 実行方法

### ① 必要ライブラリのインストール

pip install pandas folium matplotlib openpyxl

### ② スクリプト実行
1. 地図生成
python src/car_accident_map.py

2. レポート生成
python src/car_accident_report.py

## 工夫したポイント

・出力フォルダを自動生成（pathlib使用）
・Excelファイルにグラフを自動貼付し、報告資料を自動生成
・フォント設定により日本語グラフも崩れない
・地図 + グラフの2方向可視化で、現場向けの分析を再現

## 出力結果
・accident_map.html　⇒　地図上に事故地点がマッピングされた地図
・output/excel/Accident_Report.xlsx　⇒　月別事故件数や損傷部位TOP5をまとめたExcelファイル 

## 作成目的
実際の業務で事故データを集計・報告するために作成しました。
可視化した報告書作成を自動化し、効率化と精度向上を目的としています。

その上で、Pythonによるデータ分析・可視化スキルの証明として
ポートフォリオ形式でGitHubに公開しています。

## ライセンス
このリポジトリは個人業務および学習目的で作成しています。
実データは含まず、すべてダミーデータを使用しています。

## 制作者
GitHub: sa-104