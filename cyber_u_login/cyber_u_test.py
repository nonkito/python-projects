#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
サイバー大学 Cloud Campus ログインテスト & 講義リスト取得
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json
import os
from dotenv import load_dotenv

# 環境変数を読み込む
load_dotenv()
from pathlib import Path

class CyberULoginTest:
    def __init__(self):
        self.base_url = "https://ccampus.org"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.site_id = os.getenv('CYBER_U_SITE_ID', 'CU')
        self.login_id = os.getenv('CYBER_U_LOGIN_ID')
        self.password = os.getenv('CYBER_U_PASSWORD')
        
    def test_login(self):
        """ログインテスト"""
        print("=" * 60)
        print("サイバー大学 Cloud Campus ログインテスト")
        print("=" * 60)
        print(f"サイトID: {self.site_id}")
        print(f"ログインID: {self.login_id}")
        print(f"パスワード: {'*' * len(self.password)}")
        print()
        
        # ログインページにアクセス
        print("1. ログインページにアクセス中...")
        login_url = self.base_url
        try:
            response = self.session.get(login_url, timeout=10)
            print(f"   ✓ ステータスコード: {response.status_code}")
            
            if response.status_code != 200:
                print(f"   ✗ エラー: ログインページにアクセスできませんでした")
                return False
        except Exception as e:
            print(f"   ✗ エラー: {str(e)}")
            return False
        
        # ログインフォームを解析
        print("\n2. ログインフォームを解析中...")
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # フォームを探す
        form = soup.find('form') or soup.find('form', {'id': 'loginForm'}) or soup.find('form', {'name': 'loginForm'})
        
        if not form:
            # フォームが見つからない場合、直接ログインエンドポイントを試す
            print("   ⚠ フォームが見つかりません。直接ログインエンドポイントを試します...")
            login_endpoints = [
                '/login',
                '/signin',
                '/auth/login',
                '/campus/login',
                '/ccampus/login'
            ]
            
            for endpoint in login_endpoints:
                try:
                    test_url = urljoin(self.base_url, endpoint)
                    test_response = self.session.get(test_url, timeout=10)
                    if test_response.status_code == 200:
                        print(f"   ✓ ログインエンドポイントを発見: {endpoint}")
                        soup = BeautifulSoup(test_response.text, 'html.parser')
                        form = soup.find('form')
                        if form:
                            break
                except:
                    continue
        
        if not form:
            print("   ⚠ フォームが見つかりません。HTMLを確認します...")
            # HTMLの一部を表示
            print(f"   HTMLの最初の500文字:")
            print(response.text[:500])
            print("\n   手動でログイン情報を送信します...")
        
        # ログインデータを準備
        print("\n3. ログイン情報を送信中...")
        
        # CSRFトークンを取得
        csrf_token = None
        csrf_input = soup.find('input', {'name': '_csrf'})
        if csrf_input:
            csrf_token = csrf_input.get('value')
            print(f"   ✓ CSRFトークンを取得: {csrf_token[:20]}...")
        else:
            print("   ⚠ CSRFトークンが見つかりません")
        
        login_data = {
            'publicSiteId': self.site_id,
            'loginId': self.login_id,
            'password': self.password,
        }
        
        # CSRFトークンを追加
        if csrf_token:
            login_data['_csrf'] = csrf_token
        
        # 追加のパラメータを探す
        if form:
            # その他の隠しフィールドを取得
            hidden_inputs = form.find_all('input', type='hidden')
            for hidden in hidden_inputs:
                name = hidden.get('name')
                value = hidden.get('value', '')
                if name and name not in login_data:
                    login_data[name] = value
            
            # フォームのaction属性を取得
            form_action = form.get('action', '')
            if form_action:
                login_url = urljoin(self.base_url, form_action)
            else:
                login_url = urljoin(self.base_url, '/local/Login/convert')
        else:
            login_url = urljoin(self.base_url, '/local/Login/convert')
        
        # ログイン実行
        try:
            response = self.session.post(login_url, data=login_data, allow_redirects=True, timeout=10)
            print(f"   ✓ ステータスコード: {response.status_code}")
            print(f"   ✓ リダイレクト後のURL: {response.url}")
        except Exception as e:
            print(f"   ✗ エラー: {str(e)}")
            return False
        
        # ログイン成功を確認
        print("\n4. ログイン結果を確認中...")
        response_text = response.text.lower()
        
        # 成功の指標をチェック
        success_indicators = [
            'ログアウト', 'logout', 'マイページ', 'mypage', 
            'ホーム', 'home', 'ダッシュボード', 'dashboard',
            '講義', 'course', '授業', 'class'
        ]
        
        failure_indicators = [
            'ログインに失敗', 'login failed', '認証エラー', 
            'authentication error', 'パスワードが正しくありません',
            'incorrect password', 'ユーザー名が正しくありません'
        ]
        
        login_success = False
        for indicator in success_indicators:
            if indicator in response_text:
                login_success = True
                print(f"   ✓ 成功の指標を発見: '{indicator}'")
                break
        
        for indicator in failure_indicators:
            if indicator in response_text:
                print(f"   ✗ 失敗の指標を発見: '{indicator}'")
                login_success = False
                break
        
        if login_success:
            print("\n" + "=" * 60)
            print("✓ ログイン成功！")
            print("=" * 60)
            return True
        else:
            print("\n" + "=" * 60)
            print("✗ ログイン失敗")
            print("=" * 60)
            print("\nレスポンスの一部を確認:")
            print(response.text[:1000])
            return False
    
    def get_course_list(self):
        """講義リストを取得"""
        print("\n" + "=" * 60)
        print("講義リストを取得中...")
        print("=" * 60)
        
        courses = []
        
        # 講義一覧ページのURL候補
        course_urls = [
            '/courses',
            '/mycourses',
            '/course/list',
            '/lecture/list',
            '/class/list',
            '/home',
            '/dashboard'
        ]
        
        for url_path in course_urls:
            try:
                url = urljoin(self.base_url, url_path)
                print(f"\n{url} にアクセス中...")
                response = self.session.get(url, timeout=10)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, 'html.parser')
                    
                    # 講義リンクを探す
                    # 様々なパターンを試す
                    patterns = [
                        {'tag': 'a', 'href': lambda x: x and ('/course/' in x or '/lecture/' in x or '/class/' in x)},
                        {'tag': 'a', 'class': lambda x: x and ('course' in str(x).lower() or 'lecture' in str(x).lower())},
                        {'tag': 'div', 'class': lambda x: x and 'course' in str(x).lower()},
                        {'tag': 'li', 'class': lambda x: x and 'course' in str(x).lower()},
                    ]
                    
                    found_courses = False
                    for pattern in patterns:
                        elements = soup.find_all(pattern['tag'], pattern.get('href') or pattern.get('class'))
                        
                        for elem in elements:
                            if pattern.get('href'):
                                href = elem.get('href')
                                if href:
                                    course_name = elem.get_text(strip=True)
                                    if course_name and len(course_name) > 3:
                                        courses.append({
                                            'name': course_name,
                                            'url': urljoin(self.base_url, href)
                                        })
                                        found_courses = True
                            else:
                                # divやliの場合、中のリンクを探す
                                link = elem.find('a', href=True)
                                if link:
                                    href = link.get('href')
                                    course_name = link.get_text(strip=True) or elem.get_text(strip=True)
                                    if course_name and len(course_name) > 3:
                                        courses.append({
                                            'name': course_name,
                                            'url': urljoin(self.base_url, href)
                                        })
                                        found_courses = True
                    
                    if found_courses:
                        print(f"   ✓ {len(courses)}件の講義を発見")
                        break
                    else:
                        print(f"   ⚠ 講義リンクが見つかりませんでした")
                        
            except Exception as e:
                print(f"   ✗ エラー: {str(e)}")
                continue
        
        # 重複を削除
        seen = set()
        unique_courses = []
        for course in courses:
            if course['url'] not in seen:
                seen.add(course['url'])
                unique_courses.append(course)
        
        courses = unique_courses
        
        if not courses:
            print("\n⚠ 講義リストが見つかりませんでした。")
            print("HTMLの構造を確認するため、レスポンスを保存します...")
            
            # ホームページのHTMLを保存
            try:
                response = self.session.get(self.base_url, timeout=10)
                html_file = Path.home() / "cyber_u_homepage.html"
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                print(f"   HTMLを保存しました: {html_file}")
            except:
                pass
        
        return courses
    
    def save_course_list(self, courses):
        """講義リストをJSONファイルに保存"""
        if not courses:
            print("\n講義リストが空のため、保存をスキップします。")
            return
        
        output_file = Path.home() / "cyber_u_courses.json"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(courses, f, ensure_ascii=False, indent=2)
        
        print(f"\n✓ 講義リストを保存しました: {output_file}")
        print(f"   講義数: {len(courses)}件")
        
        print("\n講義一覧:")
        for i, course in enumerate(courses, 1):
            print(f"  {i}. {course['name']}")
            print(f"     URL: {course['url']}")


def main():
    tester = CyberULoginTest()
    
    # ログインテスト
    if tester.test_login():
        # 講義リストを取得
        courses = tester.get_course_list()
        
        # 講義リストを保存
        if courses:
            tester.save_course_list(courses)
    else:
        print("\nログインに失敗したため、講義リストの取得をスキップします。")


if __name__ == "__main__":
    main()
