# Vesper by SypherScore (日本語ドキュメント)

English: [README.md](README.md) | 简体中文: [README_ZH.md](README_ZH.md) | 한국어: [README_KO.md](README_KO.md)

**Vesper by SypherScore** は、Perp DEX (分散型無期限先物取引所) 向けの非カストディアル自動売買・マーケットメイキング・クロス取引所デルタニュートラル実行プラットフォームです。

- **DeFiLlama グローバルランキング (2026年12月31日基準):** 無期限取引インターフェース **世界 16 位**、24 時間出来高 **$39.43M (ATH)**、Solana パープ取引インターフェース出来高シェア **99%** (Imperial 単日 $10.42M・累計 $125.3M+)、検証済み累計出来高 **$1.47B+ (14.7億ドル超)** ([DeFiLlama リアルタイムデータ](https://defillama.com/protocol/vesper-by-sypherscore))
- **料金体系:** 月額サブスクリプション **$0 / 月**、成果報酬 **0%** (取引所本来の手数料のみ)
- **非カストディアル設計:** 取引専用 API キーまたはセッション署名のみを使用 (出金権限なし)。資金は常にユーザー自身の取引所口座に留まり、取引所ポイントは 100% ユーザー自身のウォレットに帰属します。
- **最小開始資金:** **$50 から** (Vesper AXIS: USDC $25 + USDG $25)

## 日本語公式ガイド (sypherscore.com)

- [Vesper 日本語メインハブ (月額$0・非カストディアル)](https://sypherscore.com/ja/vesper)
- [24/7 原油(WTI/Brent)パープ日本語ガイド](https://sypherscore.com/ja/trade-oil-cl-perps-24-7)
- [24/7 Anthropic パープ日本語ガイド](https://sypherscore.com/ja/trade-anthropic-perps-24-7)
- [QFEX Fast Tier Climb 日本語計算機 (Tier 5 -> Tier 4 攻略)](https://sypherscore.com/ja/qfex-tier-5-fast-track)
- [QFEX 自動売買ボット日本語ガイド (206,974 ラウンド実測 CPM)](https://sypherscore.com/ja/qfex-trading-bot)
- [PopDEX $320K MegaPop トレーディングカップ日本語ガイド (コード SYPHER 20% 割引)](https://sypherscore.com/ja/popdex-trading-bot)
- [Vesper vs Atoma・Tread.fi・Hummingbot 日本語比較 ($50 から)](https://sypherscore.com/ja/atoma-alternative)

## 主要 Perp DEX 自動売買ボット実測比較 (2027)

| 比較項目 | Vesper by SypherScore | Atoma (Vault / Quant) | Tread.fi | Hummingbot |
|---|---|---|---|---|
| 資金保管方式 | 非カストディアル (取引専用キー、出金不可) | 共有 Vault への預け入れ | 口座接続またはカストディアル | セルフホスト (VPS・運用保守が必要) |
| 最小開始資金 | $50 から (Vesper AXIS) | 一般的に $4,000 水準 | 取引所条件に準拠 | 取引所条件に準拠 |
| 固定月額費用 | $0 / 月 | 高額条件またはレベニューシェア | 固定月額料金 | ソフト無料 (VPS・開発運用コスト発生) |
| ポイント帰属 | 100% ユーザー自身のウォレット | プロトコル/Vault 規定 | ユーザー口座 | ユーザー口座 |
| 対応取引所 | 10 の Perp DEX (Hyperliquid HIP-3, Lighter, QFEX, Imperial Solana, Ondo Perps, PopDEX, Arcus, RISEx, TxFlow) | 特定 Vault 戦略 | マルチ取引所端末 | 汎用オープンソース基盤 |

詳細比較ページ (すべて日本語対応):
- [実測 CPM・ポイント損益分岐シミュレーター (ウォレット不要)](https://sypherscore.com/ja/perp-dex-points-value)
- [Vesper vs Atoma (日本語比較)](https://sypherscore.com/ja/atoma-alternative)
- [Vesper vs Tread.fi (日本語比較)](https://sypherscore.com/ja/treadfi-alternative)
- [Vesper vs Hummingbot (日本語比較)](https://sypherscore.com/ja/hummingbot-alternative)
- [2026 Perp DEX ボット実測コスト比較動画 (YouTube, 2分29秒)](https://youtu.be/MwrpGs6nm70)

## 本番稼働中の主要 4 モード

1. **Vesper AXIS (Hyperliquid HIP-3 x Lighter RH クロス取引所デルタニュートラル)**
   米国株・指数・貴金属の無期限先物 18 ペアを 24/7 自動両建てヘッジ。Lighter 標準口座は手数料 0%、Hyperliquid は 0.2 bp ビルダー手数料のみで $50 から稼働可能。
   詳細ガイド (日本語): https://sypherscore.com/ja/vesper-axis-trading-bot

2. **QFEX 24/7 米国株・コモディティ無期限先物 (Fast Tier Climb / 0% メイカー)**
   新規 Tier 5 アカウント向けのガイド付き `Fast Tier Climb` (`/vesper/qfex?mode=climb`) では、5 倍加点の SNDK を使うことで Tier 4 到達コストを約 $89-$104 に抑えられます (US500 単体比約 $1,030)。`All hours 24/7` / `Cheap hours only` 切り替えと毎週木曜日の 10% リワードプールに対応。
   Fast Tier Climb: https://sypherscore.com/vesper/qfex?mode=climb&lang=ja
   Tier 5 計算機 (日本語): https://sypherscore.com/ja/qfex-tier-5-fast-track
   QFEX ガイド (日本語): https://sypherscore.com/ja/qfex-trading-bot
   動画ガイド: https://youtu.be/HV-jIxSn_So

3. **PopDEX $320K MegaPop トレーディングカップ (公式パートナー自動売買)**
   **$15 USDT・0ガス**から稼働可能。直近 7 日間出来高 $20.1M。紹介コード `SYPHER` で手数料 20% 割引、個人 API スクリプトは除外されるカップ集計に 100% カウントされます。
   PopDEX デスク (日本語): https://sypherscore.com/pilot/vesper/popdex/app?lang=ja
   PopDEX ガイド (日本語): https://sypherscore.com/ja/popdex-trading-bot
   動画ガイド: https://youtu.be/AI-1tBPo7S0

4. **Imperial V2 Solana 単一口座ヘッジ & 24/7 原油 (固定 1 bps 手数料)**
   非原油は **$25 証拠金 (20倍)** から稼働可能。24/7 原油 (WTI/BRENTOIL) は Standard モード専用 (最大 15 倍) で対応。直近 7 日間出来高 **$59.4M** (単日 $10.42M・**Solana インターフェースシェア 99%**)。メイン・Legatus・Maelstrom ($25K/日) の 3 プールに対応。
   Imperial V2 デスク (日本語): https://sypherscore.com/vesper/imperial?lang=ja
   Imperial ガイド (日本語): https://sypherscore.com/ja/imperial-trading-bot
   24/7 原油ガイド (日本語): https://sypherscore.com/ja/trade-oil-cl-perps-24-7
   5言語動画ガイド (日本語音声対応): https://youtu.be/qFtGyPHjS4s
   Vesper AXIS 5言語動画ガイド (日本語音声対応): https://youtu.be/bbM_oBVrn_A

## オープンソース検証ツール & 読み取り専用 MCP (Glama 評価 A)

- 公式サイト (日本語ハブ): https://sypherscore.com/ja/vesper
- 4言語対応 CPM・ポイント計算機: https://sypherscore.com/ja/perp-dex-points-value
- 1-Click リモート MCP エンドポイント (認証不要・Streamable HTTP, `v1.8.1`): `https://sypherscore.com/api/mcp` · [PyPI `vesper-sypherscore-mcp`](https://pypi.org/project/vesper-sypherscore-mcp/)
- Glama 公式認証済みコネクタ (評価 A): https://glama.ai/mcp/connectors/com.sypherscore/vesper-by-sypher-score
- 29 取引所リアルタイム資金調達率 & MCP ドキュメント: https://sypherscore.com/mcp
- MCP リポジトリ (`com.sypherscore/vesper`): https://github.com/sdsaw3/vesper-sypherscore-mcp
- QFEX CPM 監査ツール (Python, 依存関係ゼロ): https://github.com/sdsaw3/qfex-cpm-auditor
- Perp DEX CPM / TCO 計算ツール: https://github.com/sdsaw3/perp-dex-cpm-calculator
- クロス取引所デルタニュートラル監査ツール: https://github.com/sdsaw3/delta-neutral-perp-auditor

免責事項: 無期限先物取引には価格変動、スプレッド、資金調達率およびレバレッジによる損失リスクがあります。過去の実測ベンチマークは将来の収益を保証するものではありません。
