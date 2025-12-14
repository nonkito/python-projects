#!/bin/bash
# 完全自動セットアップスクリプト

cd ~/python_projects

echo "============================================================"
echo "GitHubリポジトリ自動セットアップ"
echo "============================================================"

# GitHubトークンが設定されているか確認
if [ -z "$GITHUB_TOKEN" ]; then
    echo ""
    echo "GitHub Personal Access Tokenが必要です"
    echo ""
    echo "以下の手順でトークンを取得してください："
    echo "1. ブラウザで https://github.com/settings/tokens を開く"
    echo "2. 'Generate new token (classic)' をクリック"
    echo "3. 'repo' スコープを選択"
    echo "4. トークンを生成してコピー"
    echo ""
    read -p "GitHub Personal Access Tokenを入力してください: " TOKEN
    export GITHUB_TOKEN="$TOKEN"
fi

# 自動セットアップスクリプトを実行
./auto_setup_github.sh
