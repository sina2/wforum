# 設定項目
## 掲示板タイトル名
$title = "Web Forum";

## タイトルの色
$t_color = "#004080";

## タイトルの大きさ（ポイント数:スタイルシート）
$t_point = '18';

## タイトル文字のタイプ
$t_face = 'ＭＳ Ｐゴシック';

## タイトル画像を使用するとき
$t_gif = ""; 
## タイトル画像の横サイズ（ピクセル）
$t_wid = 199;
## タイトル画像の縦サイズ（ピクセル）
$t_hgt = 33;

## 本文の文字大きさ（ポイント数:スタイルシート）
$pt = '10';

## 最大記事数
$max  = 10000;

## 戻り先のＵＲＬ(index.htmlなど)
$home = "../index.html";

## 説明ページ
$howto = "./index.html";
## 管理ファイル
$admin = "./wf_admin.cgi";

## 掲示板のファイル
$bbsurl  = './wforum.cgi';

## ログファイル名
$logfile = "./wforum.log";



# 壁紙・背景色・文字色など
## 壁紙の指定
$bground = "";
## テキスト色
$bgcolor = "#F1F1F1"; 
## 文字色
$text    = "#004080"; 
## リンク色（未訪問）
$link    = "#0000E3"; 
## リンク色（既訪問）
$vlink   = "#008080"; 
## リンク色（訪問中）
$alink   = "#DD0000"; 

## タグの許可 (0=no 1=yes)
$tagkey = 0;

## URL自動リンク (0=no 1=yes)
$autolink  = 1;

## 記事の [題名] の色
$sub_color = "#DD0000";

## 記事下地の色（一括表示時等）
$tbl_color = "#FFFFFF";

## 記事にNEWマークを付ける時間
$new_time  = 48;

## NEWマークの色
$new_color = "#FF80FF";

## 記事NOの色
$no_color = "#800000";

## 新着記事一括の記事数
$sortcnt = 10;

## 頁あたりツリー表示数
$p_tree = 40;

## リストに表示する「記事タイトル」の長さ（文字数：半角文字換算）
$sub_length = 32;

## メールアドレスの入力を必須 (0=no 1=yes)
$in_email = 0;

## レスがついたらツリー毎トップへ移動 (0=no 1=yes)
$top_sort = 1;

## 引用部色変更<br>  1) ここに色指定を行うと「引用部」を色変更します (その分表示動作が遅くなります) <br>2) 必ずタグは禁止処理にしてください ($tagkey=1;) <br>3) この機能を使用しない場合は何も記述しないで下さい ($refcolor="";)
$refcolor = "#804000";

## methodの形式 (POST/GET)
$method = 'POST';

## ツリーのヘッダー
$treehead = "★";

## ホスト名取得モード<br> 0 : $ENV{'REMOTE_HOST'} で取得できる場合 <br> 1 : gethostbyaddr で取得できる場合 
$get_remotehost = 0;



# ファイルロック
## ロックファイル機構 <br>0 : no <br>1 : yes : symlink関数 <br>2 : yes : open関数
$lockkey = 0;

## ロックファイル名 <br>  --->このディレクトリのパーミッションは777にすること
$lockfile  = "./wforum.lock";



# メール関係
## 投稿があるとメール通知する : sendmail必須 <br>0 : 通知しない <br>1 : 通知する（自分の記事は送信しない） <br>2 : 通知する（自分の記事も送信する）
$mailing = 0;

## メール通知する際のメールアドレス
$mailto = 'xxx@xxx.xxx';

## sendmailパス（メール通知する時）
$sendmail = '/usr/lib/sendmail';



# 過去ログ
## 過去ログ機能 (0=no 1=yes)
$pastkey = 0;

## 過去ログ用補助ファイル
$hojofile = "./index.cgi";

## 過去ログカウントファイル
$past_num = "./pastno.dat";

## 過去ログのディレクトリ
$past_dir = ".";

## 過去ログ１ページ当りの最大行数
$max_line = 170;


# 各種制限
## アクセス制限（ホスト名を記述）
@deny = (
  '*.hogehoge.ne.jp',
  'xxx.proxy.com',
  '',
  '',
  '',
  '',
  '');

#### SYSTEM
$adminPass = "";

#### SYSTEM wf_admin.cgi パスワード (半角英数字で) 
$pass = '0123';

