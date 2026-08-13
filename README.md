
# 本山バイオマス 運転号機変更通知

毎年4月〜10月の毎月1日・10日・20日 朝9:00(JST)に、「運転号機を変更してください」という通知メールを自動送信します。

対応表:
- 1日 → 1号機
- 10日 → 2号機
- 20日 → 3号機

## セットアップ手順

### 1. このフォルダをGitHubリポジトリにする
1. GitHubで新しいリポジトリを作成(例: `biomass-gouki-notify`)
2. このフォルダの中身をそのリポジトリにpushしてください

### 2. Gmailのアプリパスワードを発行する
通常のGmailログインパスワードはこの用途では使えません。「アプリパスワード」という専用パスワードが必要です。

1. 送信元にしたいGoogleアカウントで https://myaccount.google.com/security を開く
2. 「2段階認証プロセス」を有効にする(まだの場合)
3. 「アプリ パスワード」を検索して開く(https://myaccount.google.com/apppasswords)
4. アプリ名を適当に入力(例: "biomass-notify")して生成
5. 表示される16桁のパスワードをコピーしておく(スペースなしでOK)

### 3. リポジトリにSecretsを登録する
GitHubリポジトリの `Settings` → `Secrets and variables` → `Actions` → `New repository secret` で、以下の3つを登録してください。

| Secret名 | 値 |
|---|---|
| `GMAIL_USER` | 送信元Gmailアドレス(例: xxxx@gmail.com) |
| `GMAIL_APP_PASSWORD` | 手順2で発行した16桁のアプリパスワード |
| `RECIPIENT_EMAIL` | 通知を受け取りたいメールアドレス |

### 4. 動作確認(手動実行)
GitHubリポジトリの `Actions` タブ → 「本山バイオマス運転号機変更通知」ワークフロー → `Run workflow` ボタンで、スケジュールを待たずに今すぐテスト送信できます。

## スケジュールの仕組み
`.github/workflows/notify.yml` 内で以下のように設定しています。

```
cron: "0 0 1,10,20 4-10 *"
```

これは「4月〜10月の毎月1日・10日・20日、UTC 0:00(=JST 9:00)」を意味します。時刻や日付、号機の対応を変更したい場合は、この行と `send_notification.py` 内の `GOUKI_BY_DAY` を書き換えてください。

※GitHub Actionsのスケジュール実行は、サーバー混雑状況により数分〜十数分遅れることがあります。
