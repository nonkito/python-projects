#!/bin/bash
# GitHubリポジトリを自動で作成してプッシュするスクリプト

set -e

REPO_NAME="python-projects"
DESCRIPTION="Cursorで作成したPythonプロジェクトのコレクション"
BRANCH="main"

echo "============================================================"
echo "GitHubリポジトリ自動セットアップ"
echo "============================================================"

# 現在のディレクトリを確認
if [ ! -d ".git" ]; then
    echo "エラー: このディレクトリはGitリポジトリではありません"
    exit 1
fi

# GitHubトークンを確認
if [ -z "$GITHUB_TOKEN" ]; then
    echo ""
    echo "⚠ GitHub Personal Access Tokenが必要です"
    echo ""
    echo "以下の手順でトークンを取得してください："
    echo "1. https://github.com/settings/tokens にアクセス"
    echo "2. 'Generate new token (classic)' をクリック"
    echo "3. 'repo' スコープを選択"
    echo "4. トークンを生成してコピー"
    echo ""
    read -p "GitHub Personal Access Tokenを入力してください: " GITHUB_TOKEN
    export GITHUB_TOKEN
fi

# GitHubユーザー名を取得
echo ""
echo "GitHubユーザー情報を取得中..."
USERNAME=$(curl -s -H "Authorization: token $GITHUB_TOKEN" https://api.github.com/user | grep -o '"login": "[^"]*' | cut -d'"' -f4)

if [ -z "$USERNAME" ]; then
    echo "エラー: GitHub認証に失敗しました"
    exit 1
fi

echo "✓ GitHubユーザー名: $USERNAME"

# リポジトリを作成
echo ""
echo "GitHubリポジトリ '$REPO_NAME' を作成中..."
RESPONSE=$(curl -s -w "\n%{http_code}" -X POST \
    -H "Authorization: token $GITHUB_TOKEN" \
    -H "Accept: application/vnd.github.v3+json" \
    -d "{\"name\":\"$REPO_NAME\",\"description\":\"$DESCRIPTION\",\"private\":false}" \
    https://api.github.com/user/repos)

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" = "201" ]; then
    REPO_URL=$(echo "$BODY" | grep -o '"clone_url": "[^"]*' | cut -d'"' -f4)
    HTML_URL=$(echo "$BODY" | grep -o '"html_url": "[^"]*' | cut -d'"' -f4)
    echo "✓ リポジトリ '$REPO_NAME' を作成しました"
    echo "  URL: $HTML_URL"
elif [ "$HTTP_CODE" = "422" ]; then
    echo "⚠ リポジトリ '$REPO_NAME' は既に存在します"
    REPO_URL="https://github.com/$USERNAME/$REPO_NAME.git"
    HTML_URL="https://github.com/$USERNAME/$REPO_NAME"
else
    echo "エラー: リポジトリの作成に失敗しました (HTTP $HTTP_CODE)"
    echo "$BODY"
    exit 1
fi

# リモートリポジトリを設定
echo ""
echo "リモートリポジトリを設定中..."
if git remote get-url origin >/dev/null 2>&1; then
    git remote remove origin
fi
git remote add origin "$REPO_URL"
echo "✓ リモートリポジトリを追加しました"

# プッシュ
echo ""
echo "GitHubにプッシュ中..."
if git push -u origin "$BRANCH"; then
    echo ""
    echo "============================================================"
    echo "✓ 完了！"
    echo "============================================================"
    echo ""
    echo "リポジトリURL: $HTML_URL"
else
    echo ""
    echo "⚠ プッシュに失敗しました"
    echo "手動で実行してください:"
    echo "  git push -u origin $BRANCH"
    exit 1
fi
