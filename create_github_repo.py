#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHubリポジトリを作成してプッシュするスクリプト
"""

import subprocess
import json
import os
import sys
from pathlib import Path
import requests

def create_github_repo_via_api(repo_name, description="Python projects collection", private=False, token=None):
    """GitHub APIを使ってリポジトリを作成"""
    if not token:
        token = os.getenv('GITHUB_TOKEN')
    
    if not token:
        print("エラー: GitHub Personal Access Tokenが必要です")
        print("\n以下のいずれかの方法でトークンを設定してください：")
        print("1. 環境変数として設定: export GITHUB_TOKEN=your_token")
        print("2. このスクリプトの引数として渡す")
        print("\nトークンの取得方法：")
        print("1. https://github.com/settings/tokens にアクセス")
        print("2. 'Generate new token (classic)' をクリック")
        print("3. 'repo' スコープを選択")
        print("4. トークンを生成してコピー")
        return None
    
    # GitHubユーザー名を取得
    headers = {
        'Authorization': f'token {token}',
        'Accept': 'application/vnd.github.v3+json'
    }
    
    try:
        # ユーザー情報を取得
        user_response = requests.get('https://api.github.com/user', headers=headers)
        if user_response.status_code != 200:
            print(f"エラー: GitHub認証に失敗しました (ステータスコード: {user_response.status_code})")
            return None
        
        username = user_response.json()['login']
        print(f"GitHubユーザー名: {username}")
        
        # リポジトリを作成
        repo_data = {
            'name': repo_name,
            'description': description,
            'private': private,
            'auto_init': False
        }
        
        create_response = requests.post(
            f'https://api.github.com/user/repos',
            headers=headers,
            json=repo_data
        )
        
        if create_response.status_code == 201:
            repo_url = create_response.json()['clone_url']
            print(f"✓ リポジトリ '{repo_name}' を作成しました")
            print(f"  URL: {create_response.json()['html_url']}")
            return username, repo_url
        elif create_response.status_code == 422:
            # リポジトリが既に存在する可能性
            print(f"リポジトリ '{repo_name}' は既に存在するか、名前が無効です")
            repo_url = f"https://github.com/{username}/{repo_name}.git"
            return username, repo_url
        else:
            print(f"エラー: リポジトリの作成に失敗しました (ステータスコード: {create_response.status_code})")
            print(f"レスポンス: {create_response.text}")
            return None
            
    except Exception as e:
        print(f"エラー: {str(e)}")
        return None

def setup_remote_and_push(repo_url, branch='main'):
    """リモートリポジトリを設定してプッシュ"""
    try:
        # 現在のリモートを確認
        result = subprocess.run(['git', 'remote', 'get-url', 'origin'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"既存のリモート: {result.stdout.strip()}")
            subprocess.run(['git', 'remote', 'remove', 'origin'], check=False)
        
        # リモートを追加
        subprocess.run(['git', 'remote', 'add', 'origin', repo_url], check=True)
        print(f"✓ リモートリポジトリを追加しました: {repo_url}")
        
        # プッシュ
        print("\nGitHubにプッシュ中...")
        push_result = subprocess.run(['git', 'push', '-u', 'origin', branch], 
                                    capture_output=True, text=True)
        
        if push_result.returncode == 0:
            print("✓ GitHubへのプッシュが完了しました！")
            return True
        else:
            print(f"エラー: プッシュに失敗しました")
            print(push_result.stderr)
            return False
            
    except Exception as e:
        print(f"エラー: {str(e)}")
        return False

def main():
    repo_name = "python-projects"
    description = "Cursorで作成したPythonプロジェクトのコレクション"
    
    print("=" * 60)
    print("GitHubリポジトリ作成スクリプト")
    print("=" * 60)
    
    # GitHubトークンを確認
    token = os.getenv('GITHUB_TOKEN')
    
    if not token:
        print("\n⚠ GitHub Personal Access Tokenが設定されていません")
        print("\n以下の手順でトークンを取得してください：")
        print("1. https://github.com/settings/tokens にアクセス")
        print("2. 'Generate new token (classic)' をクリック")
        print("3. 'repo' スコープを選択")
        print("4. トークンを生成してコピー")
        print("\nその後、以下のコマンドを実行してください：")
        print(f"export GITHUB_TOKEN=your_token")
        print(f"python3 {sys.argv[0]}")
        return
    
    # リポジトリを作成
    print(f"\n1. GitHubリポジトリ '{repo_name}' を作成中...")
    result = create_github_repo_via_api(repo_name, description, private=False, token=token)
    
    if not result:
        return
    
    username, repo_url = result
    
    # リモートを設定してプッシュ
    print(f"\n2. リモートリポジトリを設定してプッシュ中...")
    if setup_remote_and_push(repo_url):
        print("\n" + "=" * 60)
        print("✓ 完了！")
        print("=" * 60)
        print(f"\nリポジトリURL: https://github.com/{username}/{repo_name}")
    else:
        print("\nプッシュに失敗しました。手動で実行してください：")
        print(f"git remote add origin {repo_url}")
        print(f"git push -u origin main")

if __name__ == "__main__":
    main()
