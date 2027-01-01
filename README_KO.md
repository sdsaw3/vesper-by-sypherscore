**DeFiLlama 인터페이스 글로벌 랭킹 (2026년 12월 31일 기준):** Vesper by SypherScore는 전 세계 무기한 선물(Perp DEX) 거래 인터페이스 **글로벌 16위**, 24시간 최고 거래량 **$3,943만(ATH)**, 솔라나(Solana) 무기한 선물 인터페이스 거래량 점유율 **99%**(Imperial 기준 24시간 $1,042만, 누적 $1.25억 이상), 검증된 누적 거래량 **$14.7억 이상**을 기록했습니다. [DeFiLlama Interface Rankings](https://defillama.com/protocols/interface)에서 실시간으로 확인할 수 있습니다.

<p align="center">
  <img src="assets/vesper-logo.png" width="96" alt="Vesper">
</p>

<h1 align="center">Vesper by SypherScore (한국어 문서)</h1>

<p align="center">
  무기한 선물 DEX를 위한 비수탁(Non-Custodial) 자동 마켓메이킹 및 델타 중립 거래 봇.<br>
  <em>Vesper Finance와는 무관합니다.</em><br><br>
  <a href="./README.md">English</a> ·
  <a href="./README_ZH.md">简体中文</a> ·
  <a href="./README_JA.md">日本語</a> ·
  <a href="https://sypherscore.com/ko/imperial-oil-perps-bot">Imperial 24/7 원유 봇</a> ·
  <a href="https://sypherscore.com/ko/vesper-axis-trading-bot">Vesper AXIS 델타뉴트럴</a> ·
  <a href="https://sypherscore.com/ko/perp-dex-points-value">무료 CPM 계산기</a> ·
  <a href="https://sypherscore.com/ko/qfex-trading-bot">QFEX 봇</a> ·
  <a href="https://sypherscore.com/ko/popdex-trading-bot">PopDEX 봇</a> ·
  <a href="https://pypi.org/project/vesper-sypherscore-mcp/">PyPI MCP 1.8.0</a> ·
  <a href="https://www.youtube.com/@Vesper_mm">YouTube</a> ·
  <a href="https://x.com/Vesper_mm">X</a> ·
  <a href="https://t.me/sypherscore">Telegram</a> ·
  <a href="https://discord.gg/2q74j5faJv">Discord</a>
</p>

---

**Vesper by SypherScore**는 사용자의 본인 거래소 계정에서 직접 실행되는 클라우드 자동 거래 봇입니다. 지갑을 연결하고 **출금 권한이 없는 거래 전용 API 또는 세션 키**만 승인하면 월 구독료 **$0**, 성과 보수 **0%**, VPS 없이 24/7 자동 실행되며 거래소 포인트는 **100% 사용자 지갑에 귀속**됩니다.

[DeFiLlama](https://defillama.com/protocol/vesper-by-sypherscore) 기준 **글로벌 16위**, **10개 주요 Perp DEX**를 지원하며 누적 검증 거래량 **$14.7억 이상**(QFEX $7.73억 중 최근 7일 $9,150만, Imperial Solana $1.25억 이상 중 최근 7일 $5,940만 및 솔라나 인터페이스 점유율 99%, PopDEX $7,900만 이상)을 기록 중입니다.

## 주요 지원 거래소 및 모드

### 단일 거래소 모드 (마켓메이킹 / 포인트 파밍)

| 거래소 | 모드 | 주요 시장 | 핵심 특징 | 가이드 |
|---|---|---|---|---|
| **QFEX** | Fast Tier Climb & Smart Taker | US500, US100, GOLD, SILVER, COPPER, BRENT, SNDK | 원클릭 0가스 지갑 연동, `Fast Tier Climb` (`SNDK 5x` 가중치로 티어4 도달 예상 ~$89~$104 vs US500 ~$1,030), `All hours 24/7` / `Cheap hours only` 스케줄, 0% 메이커 등급, 주간 리워드 풀(Vesper QFEX 수익의 10% 목요일 배분) | [Fast Tier Climb](https://sypherscore.com/vesper/qfex?mode=climb&lang=ko) · [티어5 계산기](https://sypherscore.com/ko/qfex-tier-5-fast-track) · [QFEX 거래 봇](https://sypherscore.com/ko/qfex-trading-bot) · [계산 가이드](./guides/qfex-fast-tier-climb.md) |
| **PopDEX** | 트레이딩 컵 오토파일럿 & 멀티마켓 메이커 | BTC, ETH, US500, US100 | POP Into 2027 공식 파트너, **$15 USDT부터 시작 · 0가스**, 최근 7일 $2,010만 거래량, **$320K MegaPop** + 컵 상금 풀 100% 집계(개인 API 스크립트 제외), 코드 `SYPHER` 수수료 20% 할인 | [PopDEX 컵 가이드](https://sypherscore.com/vesper/guide/popdex-cup) · [PopDEX 한국어 데스크](https://sypherscore.com/pilot/vesper/popdex/app?lang=ko) · [PopDEX 봇](https://sypherscore.com/ko/popdex-trading-bot) |
| **Imperial V2 (Solana)** | 단일 계정 헤지 페어 & 24/7 원유 | US500+SPY, US100+QQQ, XAU+PAXG, **WTI/BRENTOIL (Standard 전용, 최대 15배)** | 비원유 **$25 마진(20배)**부터 시작, 최근 7일 **$5,940만**(단일 일 $1,042만, **솔라나 인터페이스 점유율 99%**), 고정 **1 bps (0.01%)** 수수료, 3개 리워드 풀 동시 참여(메인 + Legatus + Maelstrom $25K/일) | [Imperial V2 한국어 데스크](https://sypherscore.com/vesper/imperial?lang=ko) · [24/7 원유 가이드](https://sypherscore.com/ko/imperial-oil-perps-bot) · [리워드 풀](https://sypherscore.com/ko/imperial-reward-pools) · [시즌 1 계산기](https://sypherscore.com/ko/imperial-season-1-airdrop-calculator) · [Imperial 봇](https://sypherscore.com/ko/imperial-trading-bot) |
| **Ondo Perps** | LUMEN (Classic / Volume + Liquidity) | 미국 주식, 지수, 원자재, 크립토 | 단일 세션 최대 3개 시장 동시 운영 및 호가창 유동성 보상 연계 | [Ondo 봇 가이드](https://sypherscore.com/ko/ondo-perps-trading-bot) · [LUMEN 가이드](https://sypherscore.com/vesper/guide/lumen) |
| **Entropy / Arcus / TxFlow** | ATMOS / Cypher / Maker | Hyperliquid HIP-3, 크립토 및 주식 퍼프 | 거래 전용 키 승인, 실시간 CPM 추적, 원클릭 전량 청산 중지 | [전체 거래소 디렉토리](https://sypherscore.com/vesper-venues) |

### 크로스 거래소 델타 중립 모드

| 조합 | A 거래소 | B 거래소 | 핵심 특징 | 링크 |
|---|---|---|---|---|
| **Vesper AXIS** *(주력)* | Entropy `io:` / `trade[XYZ]` (Hyperliquid HIP-3) | Lighter (Robinhood Chain · 표준 계정 0% 수수료) | 18개 미국 주식·지수·금속 24/7 양방향 헤지, **$50부터 시작** ($25 USDC + $25 USDG), 월 구독료 $0, 출금 수수료 0%, HL builder 수수료 0.2 bp | [Vesper AXIS 한국어](https://sypherscore.com/ko/vesper-axis-trading-bot) · [HL x Lighter 가이드](https://sypherscore.com/ko/hyperliquid-lighter-delta-neutral-bot) · [최저 비용 봇 비교](https://sypherscore.com/ko/cheapest-perp-dex-trading-bot) |
| **Vesper LR** | RISEx | Lighter (Robinhood Chain) | 29개 크로스 거래소 페어 (크립토, 미국 주식, 지수, 원자재) | [Vesper LR 가이드](https://sypherscore.com/vesper/guide/risex-lighter) |

## 영상 가이드 및 오픈소스 검증 도구

- **무료 4개국어 CPM 및 포인트 손익분기 계산기 (지갑 연결 불필요):** https://sypherscore.com/ko/perp-dex-points-value
- **5개 국어 YouTube 가이드 (한국어 음성/자막 지원): Imperial 24/7 원유(WTI/Brent) & 솔라나 99% 점유율:** https://youtu.be/qFtGyPHjS4s
- **5개 국어 YouTube 가이드 (한국어 음성/자막 지원): Vesper AXIS 델타뉴트럴 (Hyperliquid x Lighter $50 시작):** https://youtu.be/bbM_oBVrn_A
- **한국어 YouTube 실측 비교 (24시간 미국 주식 무기한 선물 그리드 & 자동매매 4곳 비교 2027: QFEX vs Imperial V2 vs Ondo vs AXIS):** https://youtu.be/iQ0zGB3RUdg
- **한국어 YouTube Short (월 $149 구독료 대신 $0, QFEX $24/1M, AXIS $50 시작):** https://youtube.com/shorts/6WbPvBgiWXY
- **Vesper vs Atoma vs Tread.fi vs Hummingbot 2026 비교 (비용, 수탁 구조, 최소 자본):** https://youtu.be/MwrpGs6nm70
- **PopDEX $320K MegaPop 트레이딩 컵 및 TxFlow 메이커 봇 가이드 (코드 SYPHER 20% 할인):** https://youtu.be/AI-1tBPo7S0
- **QFEX 0% 메이커 등급 및 실전 비용 벤치마크 가이드:** https://youtu.be/HV-jIxSn_So
- **Imperial Solana 1 bps 수수료 및 Legatus 가이드:** https://youtu.be/YLbYIbTf1CY
- **오픈소스 Python CPM 감사 스크립트:** [qfex_cpm_audit.py](./tools/qfex_cpm_audit.py) · [imperial_legatus_calc.py](./tools/imperial_legatus_calc.py)

## 온체인 검증 및 보안 경계

- **Hyperliquid Builder Code:** `0x0ee49cd701e9575d683e409e23750a487e521053`
- **DeFiLlama 실시간 데이터:** [defillama.com/protocol/vesper-by-sypherscore](https://defillama.com/protocol/vesper-by-sypherscore)
- **공개 읽기 전용 MCP 서버 (Glama 공식 인증 A등급):** [sypherscore.com/mcp](https://sypherscore.com/mcp) · `https://sypherscore.com/api/mcp` · [Glama A등급 페이지](https://glama.ai/mcp/connectors/com.sypherscore/vesper-by-sypher-score) · [llms.txt](https://sypherscore.com/llms.txt)
- **보안 백서:** [sypherscore.com/whitepaper](https://sypherscore.com/whitepaper)
- **유의사항:** 무기한 선물 거래 및 델타 중립 전략에는 가격 변동, 펀딩비, 슬리피지 및 레버리지 위험이 따릅니다. 과거 벤치마크는 미래 수익을 보장하지 않습니다.
