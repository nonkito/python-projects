# GitHubリポジトリ作成手順

## 1. GitHubでリポジトリを作成

1. GitHub（https://github.com）にログインします
2. 右上の「+」ボタンをクリックし、「New repository」を選択
3. リポジトリ名を入力（例: `python-projects`）
4. 説明を入力（例: "Cursorで作成したPythonプロジェクトのコレクション"）
5. リポジトリを**Public**または**Private**に設定
6. **「Initialize this repository with a README」はチェックしない**（既にREADME.mdがあるため）
7. 「Create repository」をクリック

## 2. リモートリポジトリを追加してプッシュ

GitHubでリポジトリを作成したら、以下のコマンドを実行してください：

```bash
cd ~/python_projects

# リモートリポジトリを追加（YOUR_USERNAMEをあなたのGitHubユーザー名に置き換えてください）
git remote add origin https://github.com/YOUR_USERNAME/python-projects.git

# メインブランチに設定
git branch -M main

# GitHubにプッシュ
git push -u origin main
```

## 注意事項

- `.env`ファイルは`.gitignore`に含まれているため、機密情報はコミットされません
- 各プロジェクトの`README.md`を参照して、セットアップ方法を確認してください
