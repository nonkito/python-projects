# Cyber U Login

サイバー大学 Cloud Campus のログインテストと講義リスト取得ツールです。

## セットアップ

1. 必要なライブラリをインストールします：

```bash
pip install -r requirements.txt
```

2. `.env`ファイルを作成し、認証情報を設定します：

```bash
cp .env.example .env
# .envファイルを編集して認証情報を設定
```

`.env`ファイルの例：

```
CYBER_U_SITE_ID=CU
CYBER_U_LOGIN_ID=your_login_id_here
CYBER_U_PASSWORD=your_password_here
```

## 使用方法

```bash
python cyber_u_test.py
```

## 注意事項

- `.env`ファイルには機密情報が含まれます。Gitにコミットしないでください。
- `.gitignore`に`.env`が含まれていることを確認してください。
