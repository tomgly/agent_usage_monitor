# Agent Usage Monitor (AUM)

Claude Code と OpenAI Codex の使用量を表示するデスクトップモニターです。

## 特徴

- Claude Code / Codex 両対応
- デスクトップウィジェット
- トレイ常駐
- Light / Dark / System テーマ
- リセット時間の相対表示
- ローカルファースト設計

## 対応プロバイダ

| Provider | 状態 |
|---|---|
| Codex | 対応 |
| Claude Code | 対応 |

## インストール

```bash
git clone https://github.com/YOUR_NAME/agent-usage-monitor
cd agent-usage-monitor
pip install -r requirements.txt
````

## 起動

```bash
python main.py
```

## Provider別仕様

### Codex

以下を利用して取得:

* `~/.codex/auth.json`
* Codex公式 usage endpoint
* ローカル session ファイル

### Claude Code

以下を利用して取得:

```bash
claude /usage
```

## ライセンス

MIT
