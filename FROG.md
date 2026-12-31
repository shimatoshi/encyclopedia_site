# encyclopedia_site の書き置き(FROG.md)

frog が後で読むための、このプロジェクトの設計図です。会話の記録が消えても、これを読めばどこを触ればよいか分かるように書きます。

## どこに何があるか
uploads/ : 投稿された画像ファイル
templates/detail.html : 投稿の詳細を表示する画面
templates/home.html : トップページ（投稿一覧）
templates/mypage.html : マイページ
templates/post_form.html : 新規投稿の入力フォーム
templates/species_list.html : 種一覧の画面
app.py : Flaskのバックエンド処理、DB連携、画像パスの定義

## どうすればどうなるか
画像パスの修正: app.py の static_folder と templates 内の url_for の整合性を確認する。DB内のパスに uploads/ が含まれている場合は static_folder を空にする。
DB操作: database.db を操作する際は sqlite3 を使用し、Post テーブルのデータを更新・参照する
種一覧の修正: templates/home.html で posts を使う場合、app.py の species_list() で posts も渡す必要がある

## 直したバグと場所
Jinja2のスコープと変数の更新問題 → ループ内の変数が更新されず、最新投稿が表示されない → templates/species_list.html の namespace を使った修正
種一覧の表示が空になる問題 → species_list() で creatures しか渡していなかった → app.py の species_list() 関数に posts の取得とテンプレートへの渡しを追加
種一覧の構文エラー → templates/species_list.html の 12 行目に invalid な default=none があった → templates/species_list.html の修正
種一覧の表示に重複が出る問題 → 同じ種が複数枚のカードとして出る現象 → app.py の species_list() と templates/species_list.html の修正
種一覧と投稿一覧が重複する問題 → 投稿を主役としてループを回していたため、投稿の数だけカードが出ていた → app.py の species_list() と templates/species_list.html の修正
画像が404になる問題 → 画像パスの不一致（重複または不足） → templates/detail.html と app.py のパス定義を修正
画像が表示されない問題 → DB内の画像パスとFlaskのstatic_folderの重複によるパスの不一致 → app.py の static_folder 設定と templates/home.html の path 処理を修正

<!-- frog:auto ここから下は frog が確かめて書き直します(手で書いても上書きされます) -->
## 機械が確かめた事
- 起動: `python3 app.py &` → http://127.0.0.1:5000/(2026-12-31 に起動して開けました。frog は自分で起動して確かめます)
- ページ: GET /, GET・POST /post, GET /mypage, GET /post/<int:post_id>, GET /species, POST /post/delete/<int:post_id>
- ファイル: 20261229130506_1000003889.jpg, 20261229130518_1000003875.png, 20261229150627_1000003891.jpg, 20261229184239_1000003457.jpg, 20261230030548_1000003439.jpg, app.py(112 行), database.db, templates/detail.html(30 行), templates/home.html(44 行), templates/mypage.html(37 行), templates/post_form.html(44 行), templates/species_list.html(32 行), uploads/20261227032851_1000003607.jpg, uploads/20261227154858_1000003607.jpg, uploads/20261228203942_1000003444.jpg, uploads/20261229111508_1000003899.png
<!-- /frog:auto -->
