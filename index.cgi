#!/usr/bin/perl

## 過去ログ補助システム
## index.cgi v2.6 (00/05/20)
## Copyright(C) Kent Web 2000

#============#
#  基本設定  #
#============#

# 設定ファイル読み込み
if ( -f "./wforum_cnf.pl" ){
	require './wforum_cnf.pl';
}else{
	require './wforum_cnf.pl.md';
}

# スクリプト名
$script  = './index.cgi';

# 過去ログのディレクトリURL（http:// から記述）
$past_url = "http://www.host.ne.jp/~user/bbs";

# bodyタグ
$body = '<body bgcolor="#F1F1F1" text="#004080">';

#============#
#  設定完了  #
#============#

if ($ENV{'REQUEST_METHOD'} eq "POST") {
	read(STDIN, $buffer, $ENV{'CONTENT_LENGTH'});
} else { $buffer = $ENV{'QUERY_STRING'}; }

@pairs = split(/&/, $buffer);
foreach $pair (@pairs) {
	($name, $value) = split(/=/, $pair);
	$value =~ tr/+/ /;
	$value =~ s/%([a-fA-F0-9][a-fA-F0-9])/pack("C", hex($1))/eg;

	$in{$name} = $value;
}
$mode = $in{'mode'};
$page = $in{'page'};

# ジャンプ処理
if ($mode eq "jump") {
	if ($ENV{'PERLXS'} eq "PerlIS") {
		print "HTTP/1.0 302 Temporary Redirection\r\n";
		print "Content-type: text/html\n";
	}
	print "Location: $in{'url'}\n\n";
	exit;
}

# 過去ログディレクトリ調整
$past_url =~ s/\/$//;

# カウントファイル読み込み
open(IN,"$past_num") || &error("Open Error : $past_num");
$no = <IN>;
close(IN);

$no =~ s/\n//;

# メニューを表示
if ($mode eq "menu") { &menu; }
if ($mode eq "sita") { &sita; }

# フレーム部
print "Content-type: text/html\n\n";
print <<"HTML";
<html>
<head><title>過去ログ</title></head>
<frameset rows="88,*" FRAMEBORDER=no BORDER=0>
<frame name="ue" src="$script?mode=menu">
<frame name="sita" src="$past_url\/$no\.html">
<noframes>
<body>
<h3>フレーム非対応のブラウザの方は利用できません</h3>
</body></noframes></frameset>
</html>
HTML

exit;

#---------------------------#
#  上フレーム : メニュー部  #
#---------------------------#
sub menu {
	&header;
	print <<"HTML";
<table width="100%" cellspacing=0>
<tr bgcolor="#8080C0">
  <th width="90%">
    <font color="#FFFFFF">過去ログ一覧</font>
  </th>
  <td>
    <a href="$bbsurl" target="_top"><font color=#FFFFFF>掲示板</font></a>
    <a href="$bbsurl?mode=find#PAST" target="_top"><font color=#FFFFFF>検索</font></a>
  </td>
</tr>
</table>
<center>
<form action="$script" method="POST" target="sita">
<input type=hidden name=mode value="jump">
<select name="url">
<option value="$past_url\/$no\.html" selected>メニュー
HTML

	$temp = $no;
	foreach (1 .. $no) {
		print "<option value=\"$past_url\/$temp\.html\">過去ログ$temp\n";
		$temp--;
	}

	print "</select><input type=submit value=\" GO \"></form>\n";
	print "</center>\n";
	print "</body></html>\n";
	exit;
}

#------------------#
#  HTMLヘッダー部  #
#------------------#
sub header {
	print "Content-type: text/html\n\n";
	print "<html>\n<head>\n";
	print "<META HTTP-EQUIV=\"Content-type\" CONTENT=\"text/html; charset=Shift_JIS\">\n";
	print "<title>過去ログ</title></head>\n";
	print "$body\n";
}

#--------------#
#  エラー処理  #
#--------------#
sub error {
	&header;
	print "<center><hr width='75%'><h3>ERROR !</h3>\n";
	print "<P><font color=#DD0000><B>$_[0]</B></font>\n";
	print "<P><hr width='75%'></center>\n";
	print "</body></html>\n";
	exit;
}
