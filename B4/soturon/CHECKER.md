# 卒論のTeX書式チェッカー

`B4/soturon` で次を実行する．Python 3.10以降が必要．

```powershell
.\check.ps1
```

`main.tex` の用語，句読点，括弧，数値，図表キャプションと，引用先の `bib.bib` のIEEE形式を検査する．用語規則は `writing_rules/forbidden_terms.json` で設定できる．`ERROR` があると終了コードは `1`，入力の読み込みや検査の実行に失敗すると `2` になる．`WARNING` と `INFO` は確認事項で，それだけでは不合格にならない．

チェッカー自身のテストも実行する場合は `.\check.ps1 -RunTests` を使う．`B4/soturon` をVS Codeで開くと，「ターミナル」→「タスクの実行」→「Check TeX format」から実行できる．

卒論PDFを生成するには `.\build.ps1` を実行する．チェッカーはTeXとBibTeXのソースを検査する．

参考論文のPDFや資料は `ref/` に置く．引用に使う文献情報は `bib.bib` に登録する．
