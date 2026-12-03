# 体調不良お助けサイト 5案 — 実装ブリーフ（全案共通）

日本旅行中の外国人が風邪などで体調を崩したとき、スマホで開くお助けサイトのモック。英語UI。
「症状をタップ → おすすめ市販薬（日本語の商品名つき）→ 薬局で店員にそのまま見せる画面」まで実際にタップで進めること。この「見せる画面」が核。

## ファイル
- 自分の担当は `<k>/index.html` 1枚だけ（CSS/JSは中にインライン）＋ `tools/flow_<k>.py`。**他の案のディレクトリ・shared.css・data.js は編集禁止**（他の人が同時に作業中）。
- 読み込み: `<link rel="stylesheet" href="../shared.css">` と `<script src="../data.js"></script>`。中身は全部 `window.HELP` から描く（薬名・フレーズ・電話番号を案の中に手書きしない）。
- Google Fonts: Inter(400,500,600,700) と Noto Sans JP(400,500,700)。`<link rel="icon" href="../favicon.svg">`、`<meta name="robots" content="noindex">`、viewport。

## 必須コンテンツ（全部入れる）
1. 症状から選ぶ（HELP.symptoms 8件・複数選択可）→ 薬（med.ja を大きく、what/ing を英語で小さく）
2. 店員に見せる画面: 選んだ症状の `say.ja` を並べ＋`HELP.ask.ja`、その下に薬の日本語名リスト。日本語は28px以上、白地に墨。ローマ字(ro)は小さく添える。要素に `class="showcard"`、各薬名に `class="med-ja"` を付ける（自動チェックが数える）。
3. 薬局フレーズカード（HELP.phrases: 英語・日本語・ローマ字）
4. 受診の目安（HELP.wait / clinic / sos の3段。sosは赤、clinicは黄土、waitは緑）＋各症状の `see` 行
5. 緊急連絡先（HELP.contacts、`<a href="tel:...">`）。**最初の画面から1タップで緊急連絡先に行ける**こと。その要素に `data-sos` 属性。
6. 免責 HELP.disclaimer を薬の結果画面と見せる画面の近くに必ず出す。診断めいた断定の言い回しは書かない（"You have X" ×、"Common choices" ○）。

## 見た目のルール（デザイン担当・赤瀬ミナの基準）
- 配色は shared.css の変数だけ（白/墨/薬局グリーン --acc 1色、緊急だけ --sos 赤、注意 --warn）。グラデ・影の多用・装飾禁止。「足すな、引け」。
- 文字は最小12px。タップ領域は44px以上。角丸は1種類に揃える（例: 14px）。左端の揃えを全画面で1本に。
- 絵文字禁止。アイコンが要るならインラインSVGの線アイコン（stroke 1.75・round）で統一、数は最小限。
- 丸ゴシック禁止。動きは控えめ（200ms前後のフェード/スライド程度）。
- iPhone幅390pxで1画面目に「何をするサイトか」「症状を選ぶ入口」「緊急」の3つが見えること。
- 英語は平易で短く。

## 検証（自分でやる）
- リポジトリ直下で `python3 -m http.server 8770 &`（既に立っていれば流用）。Playwright(Python) の webkit + `devices['iPhone 13']` で `http://localhost:8770/<k>/` を開く。
- `tools/flow_<k>.py` に `def run(pg, shot):` を書く: 最初の画面→症状「fever」と「throat」を選ぶ→薬の結果→見せる画面まで進み、途中で `shot('名前')` を呼ぶ。最後は `.showcard` が表示された状態で終わる。セレクタは自分の案で決めてよい。
- 撮ったスクショを自分の目で見て（Readで画像を開く）、ズレ・はみ出し・12px未満・揃っていない左端を直す。最大3周。pageerror ゼロ。
- 最後に、作った骨格の要点と「弱いところ」を各2〜3行で報告。
