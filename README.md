# Python Projects

このディレクトリには、Cursorで作成したPythonプロジェクトが含まれています。

## プロジェクト一覧

- **cyber_u_login**: サイバー大学 Cloud Campus のログインテストと講義リスト取得ツール
- **docx_to_md_converter**: .docxファイルを.mdファイルに変換するアプリケーション
- **PyCharmMiscProject**: PyCharmで作成したその他のプロジェクト

## GitHub管理

### 自動セットアップ（推奨）

GitHubリポジトリを自動で作成してプッシュするには：

```bash
cd ~/python_projects
./setup_and_push.sh
```

このスクリプトは以下を自動で実行します：
1. GitHub Personal Access Tokenの入力（初回のみ）
2. GitHubリポジトリの作成
3. リモートリポジトリの設定
4. コードのプッシュ

### 手動セットアップ

1. GitHubでリポジトリを作成：
   - https://github.com にアクセス
   - 「New repository」をクリック
   - リポジトリ名: `python-projects`
   - 「Create repository」をクリック

2. リモートを追加してプッシュ：

```bash
cd ~/python_projects
git remote add origin https://github.com/your-username/python-projects.git
git branch -M main
git push -u origin main
```

## 注意事項

- `.env`ファイルには機密情報が含まれます。Gitにコミットしないでください。
- 各プロジェクトの`README.md`を参照して、セットアップ方法を確認してください。
