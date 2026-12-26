#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
記事パッケージを保管箱(このリポジトリ)に追加して push するヘルパー。
Claudeの定期実行(クラウド)が、作った記事フォルダを渡して呼ぶ。

使い方:
  python3 tools/push_article.py --repo <リポジトリの絶対パス> --src <記事フォルダ> --id <記事ID> --site <marukou|gaiheki|yane|kouatsu>

<記事フォルダ> の中身:
  article.json （必須。title/slug/status/categories/excerpt/content_html/images を含む）
  画像ファイル（article.json の images[].filename と一致）

処理:
  1) <repo>/articles/<id>/ に記事フォルダの中身をコピー
  2) <repo>/manifest.json に {id, site, json} を追記（同一idがあれば更新）
  3) git add/commit/push（push は呼び出し側が実施してもよい。--no-push で停止）

※ 認証は呼び出し側セッションのgit権限(add_repo)を使う。鍵・トークンはこのスクリプトに書かない。
"""
import argparse, json, os, shutil, subprocess, sys

def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout.strip(), p.stderr.strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--site", required=True, choices=["marukou", "gaiheki", "yane", "kouatsu"])
    ap.add_argument("--no-push", action="store_true")
    a = ap.parse_args()

    repo = os.path.abspath(a.repo)
    src = os.path.abspath(a.src)
    if not os.path.isdir(repo) or not os.path.isdir(os.path.join(repo, ".git")):
        print("ERROR: repo is not a git clone: " + repo); sys.exit(1)
    aj = os.path.join(src, "article.json")
    if not os.path.isfile(aj):
        print("ERROR: article.json not found in src: " + src); sys.exit(1)
    # article.json 検査（最低限）
    with open(aj, encoding="utf-8") as f:
        art = json.load(f)
    for k in ("title", "content_html"):
        if not art.get(k):
            print("ERROR: article.json missing: " + k); sys.exit(1)
    # 画像の実在チェック
    for img in art.get("images", []):
        fn = img.get("filename") or ""
        if str(img.get("url", "")).startswith("http"):
            continue  # サイト上の既存画像(フルURL)はプラグインが直接取得する
        if not img.get("url"):
            print("ERROR: images[].url is empty (plugin skips it): " + fn); sys.exit(1)
        if fn and not os.path.isfile(os.path.join(src, fn)):
            print("ERROR: image file missing in src: " + fn); sys.exit(1)

    # 検査待ち(pending/)に置くだけ。manifest.json には載せない=公開されない。
    # 公開は会社PCの Codex 検査に合格した後だけ(codex_gate.py)。
    dst = os.path.join(repo, "pending", a.id)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)

    # 3) git
    run(["git", "add", "-A"], repo)
    rc, out, err = run(["git", "-c", "user.email=auto@marukou", "-c", "user.name=Marukou Auto",
                        "commit", "-m", "article %s (%s)" % (a.id, a.site)], repo)
    if rc != 0 and "nothing to commit" not in (out + err):
        print("WARN commit: " + out + " " + err)
    if a.no_push:
        print("OK (committed, no push): " + a.id); return
    rc, out, err = run(["git", "-c", "push.negotiate=true", "push", "origin", "HEAD:main"], repo)
    if rc != 0:
        print("ERROR push: " + out + " " + err); sys.exit(1)
    print("OK 検査待ちに送信(未公開): pending/" + a.id)
    print("Codex検査に合格するまで公開されません。manifest.json は編集しないこと。記録の状態は「検査待ち」。")

if __name__ == "__main__":
    main()
