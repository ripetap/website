<p align="center">
  <a href="https://xulang.org/ja">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ripetap/website/main/brand/xu-profile-dark.svg">
      <img src="https://raw.githubusercontent.com/ripetap/website/main/brand/xu-profile-light.svg" alt="XU — 低レイヤに宿る秩序、制約なき表現力。" width="100%">
    </picture>
  </a>
</p>

<h1 align="center">Xu プログラミング言語</h1>

<p align="center">
  <strong>低レイヤに宿る秩序、制約なき表現力。</strong><br>
  所有権推論と決定論的解放によるゼロ GC（ライフタイム注釈不要）、関数カラーリングのない M:N コルーチンとセルフホスト AOT でベアメタルから AI・WebAssembly まで。
</p>

<p align="center">
  <a href="https://xulang.org/ja/playground"><strong>オンラインプレイグラウンド（インストール不要）</strong></a> &nbsp; · &nbsp;
  <a href="https://xulang.org/ja/docs/start">30秒クイックスタート</a> &nbsp; · &nbsp;
  <a href="https://xulang.org/ja/download">インストーラーのダウンロード</a> &nbsp; · &nbsp;
  <a href="https://github.com/ripetap/xu">コンパイラソース</a>
</p>

<p align="center">
  <a href="README.md">English</a> / <a href="README.zh-CN.md">简体中文</a> / <a href="README.zh-TW.md">繁體中文</a> / <strong>日本語</strong> / <a href="README.ko.md">한국어</a> / <a href="README.es.md">Español</a> / <a href="README.fr.md">Français</a> / <a href="README.de.md">Deutsch</a> / <a href="README.ru.md">Русский</a> / <a href="README.pt-BR.md">Português</a>
</p>

## 簡潔な言語、明快なフロー

XU はコンパイル時の所有権・借用チェック、軽量コルーチン、型付きチャネルをシームレスに統合したシステム言語です。ソースコードは AOT によりネイティブマシンコードまたは WebAssembly へとコンパイルされ、決定論的なライフサイクル管理によってリソースが解放されます。

| 言語機能 | 提供される体験 |
| :--- | :--- |
| **GC 不要の所有権モデル** | コンパイル時にムーブと借用を検証し、ライフタイムを自動推論。リソースを決定論的に回収。 |
| **言語組み込みの並行処理** | `xu` で軽量コルーチンを起動し、型付き `chan` チャネルを介して安全に値を送受信。 |
| **可視化された制御フロー** | `<<` で値を返し、`>>` でエラーを送出。呼び出し元の `>>> (err) { … }`（または `>>>`）で明示的にエラー処理。 |
| **統合ツールチェーン** | `xu` コマンドだけでビルド、実行、チェック、テスト、フォーマット、ドキュメント生成、言語サーバーを利用可能。 |

## XU コードを読む

2 つのワーカー、1 つのチャネル、そして明示的なエラー処理フロー：

```xu
@main
#errors

fn score(name string) int {
    if name.len == 0 { >> errors.new("empty name") }
    << name.len * 10
}

fn worker(name string, results chan int) {
    value := score(name) >>> (err) {
        results <- 0
        <<
    }
    results <- value
}

fn main() int {
    results := chan int{cap: 2}
    xu worker("hello", results)
    xu worker("world", results)
    println(<-results + <-results)
    << 0
}
```

`main.xu` として保存し、`xu run main.xu` を実行すると `100` が出力されます。

`#errors` でパッケージをインポートし、`xu worker(...)` でコルーチンを起動します。2 回のチャネル受信で結果を集約します。`score` が失敗した場合、`>>> (err) { … }` がフォールバック値 `0` をチャネルに送信し、現在のワーカーを終了します。

## ここから始める

インストール不要の [ブラウザプレイグラウンド](https://xulang.org/ja/playground) を試すか、ローカル開発用に [SDK をダウンロード](https://xulang.org/ja/download) してください。インストール後のコマンド：

```sh
xu --version
xu run main.xu
xu build main.xu -o hello
```

続いて [入門ガイド](https://xulang.org/ja/docs/start)、[言語リファレンス](https://xulang.org/ja/docs/lang/syntax)、または [公式サンプル集](https://github.com/ripetap/examples) をご覧ください。

XU は現在 **0.x シリーズ** として活発に進化を続けています。リリース済み SDK は [Releases](https://github.com/ripetap/xu/releases) を、プラットフォームおよびランタイム対応状況は [ステータスと制限](https://xulang.org/ja/docs/status) を参照してください。[ベンチマークダッシュボード](https://xulang.org/ja/benchmarks) では実測ワークロード、コンパイラバージョン、ソース出所を記録しています。

[API ドキュメント](https://xulang.org/api/) を開き、「API 検索」でパッケージの検索やページ内宣言へのジャンプが可能です。入力欄の外で `/` キーを押すと検索が開き、矢印キーと Enter で結果を操作、Escape で閉じます。モバイル表示では目次が自動的に折りたたまれ、本文に素早くアクセスできます。宣言の見出しは固定リンクとなっており、「リンクをコピー」で現在のページや宣言を共有できます。

API インデックスには、よく使うタスクへのショートカット、トピック解説、標準ライブラリ・UI・拡張パッケージのページ内検索が用意されています。パッケージページ冒頭には「宣言エクスプローラー」があり、名前、用途、種類で絞り込んで完全なシグネチャと説明へジャンプできます。関連ソースサンプルは必要に応じて展開可能です。

## エコシステムを探る

| プロジェクト | リンク |
| :--- | :--- |
| **言語とコンパイラ** | [xu](https://github.com/ripetap/xu) — セルフホスト AOT コンパイラ、標準ライブラリ、CLI ツール。 |
| **サンプルから学ぶ** | [examples](https://github.com/ripetap/examples) — 構文の基本、並行処理、ネットワーク、データベース、UI サンプル。 |
| **ライブラリと統合** | [packages](https://github.com/ripetap/packages) — 55 の公式拡張パッケージ（DB、メッセージング/RPC、AI/Agent/MCP/RAG プロトコル、マルチバックエンド GPU: `gpu`、`llm_metal`、`metal`、`cuda_native`、`vulkan_native`）。 |
| **オペレーティングシステム** | [XUOS](https://os.xulang.org) — 6 アーキテクチャ（x86_64、AArch64、RISC-V 64、ESP32-P4、RISC-V 32、Cortex-M4）対応のゼロ GC 6 層ケーパビリティマイクロカーネル OS（`--profile=freestanding`）。PID-1 `XuHerald` 配下の 11 デーモンと Linux/macOS/Windows ABI ブリッジを搭載。 |
| **コンテナエンジン** | [XuBox](https://xubox.xulang.org) — ゼロ GC 単一バイナリのクロスプラットフォームコンテナエンジン。内蔵 HVF/WHPX マイクロ VMM、`Ed25519 + ML-DSA-65` 耐量子署名、`cluster.xun` 宣言的 K8s オーケストレーション、ゼロ WebView デスクトップ GUI。 |
| **ローカル LLM エンジン** | [xullm](https://xullm.xulang.org) — 純 Xu 製ローカル LLM 推論・サービング・量子化・マルチモーダル VLM・GBNF/Schema・LoRA 学習エンジン（`mmap` マルチコア CPU + 純 Xu Metal `--gpu`、GGUF/SafeTensors、OpenAI/Anthropic/Ollama API）。 |
| **メディア & AI エンジン** | [xum](https://xum.xulang.org) — ゼロ GC・GPU ファーストの AOT マルチメディア、ライブゲートウェイ（RTMP/SRT/LL-HLS）、AI エンジン（ゼロコピーコンテナ、Metal HDR10/VFX、放送オーディオ DSP、MCP 2.0 173 ツール）。 |
| **2D/3D ゲームエンジン** | [Nexus Engine](https://nexus.xulang.org) — 純 Xu 製 2D/3D ゲームエンジン（`#gpu` + `#window`、Meshlet VisBuffer、Clustered Forward 1024 光源、XPBD 物理、並列 ECS、XuScript VM/AOT、ネイティブエディタ）。 |
| **ブラウザ & WebView** | [Horizon](https://horizon.xulang.org) — ゼロ依存の純 Xu ブラウザおよび組込み WebView エンジン（13 非巡回パッケージ、HTML5/CSS4、ES2026 バイトコード VM、Wasm 2.0 + SIMD128、WebGL、デスクトップ/XUOS/ヘッドレス）。 |
| **コード＆テキストエディタ** | [Forge](https://forge.xulang.org) — 純 Xu 製クロスプラットフォームエディタ（MIT）。Piece Table、30 言語ハイライト、UTF-8/GBK、Skin Studio（`.skin.xun`）、Metal GPU/ヘッドレス、XUOS Ring-3 対応。 |
| **ターミナル & Shell** | [Prompt](https://prompt.xulang.org) — 純 Xu 製クロスプラットフォーム GPU/フレームバッファ端末エミュレータ（MIT）。DEC VT500 + SIMD、POSIX/ConPTY/XUOS PTY、`#ui/widgets` 設定、POSIX 互換 `xush` シェル搭載。 |
| **ファイルエクスプローラー** | [Folio](https://folio.xulang.org) — タグ、ドラッグ＆ドロップ、Quick Look プレビュー、Trigram `FolioIdx` 検索キャッシュを備えた純 Xu 製エクスプローラー（MIT）。 |
| **アプリストア & 共有資産** | [Xu App Store & Assets](https://assets.xulang.org) — シンプルな Xu アプリストアと共有フォント、スキン、統一デフォルト設定、ブランド資産パッケージ（`xu-assets`）。 |
| **設定記法** | [XUN](https://xun.xulang.org) — 引用符不要のモダン設定記法（`.xun`、`application/xun`）。明示的な `!tag` 型、厳密な 2 スペースインデント、暗黙変換ゼロ、20 組み込みタグ、7 公式 SDK。 |
| **デザインシステム** | [XUUI](https://ui.xulang.org) — セマンティックライト/ダークトークン、60 SVG アイコン、18 の WCAG AA コンポーネント契約、`#ui/widgets` バインディングを提供する公式 UI 規約。 |
| **耐量子連合プロトコル** | [Fatext](https://fatext.com) — 人間と AI エージェント向けの連合 E2EE ソーシャルプロトコル＆P2P メッシュ（`ristretto255` リング署名、`X25519 + ML-KEM-768` `PQ-TreeKEM`、ゼロ JS 静的トラストアンカー、単一バイナリ `fatext-cli` ホームサーバー）。 |
| **プラットフォーム & GPU 層** | [xudl](https://github.com/ripetap/xudl) — 純 Xu・libSDL3 不要のプラットフォーム拡張＆クロスプラットフォーム孵化層（macOS/Linux/Windows/XUOS 向けウィンドウ、フレームバッファ、オーディオ、GPU/Vulkan/D3D12、ゲームパッド入力、システムダイアログ）。 |
| **エディタ対応 & Homebrew** | [vscode-xu](https://github.com/ripetap/vscode-xu) · [homebrew-tap](https://github.com/ripetap/homebrew-tap) — VS Code / Cursor 向け構文ハイライトと `xu-lsp` 言語サーバー、および公式 Homebrew フォーミュラ。 |
| **パフォーマンスとベンチマーク** | [bench](https://github.com/ripetap/bench) — 6 OS × アーキテクチャ対応の他言語比較ワークロードと再現可能なベンチマークソース。 |
| **公式サイトとドキュメント** | [website](https://github.com/ripetap/website) — [xulang.org](https://xulang.org/ja)、[エコシステム一覧](https://xulang.org/ecosystem/)、ドキュメントセンター、WebAssembly プレイグラウンド。 |

## 参考文献と謝辞

エコシステム全体の学術論文、技術仕様、オープン標準の総索引は [REFERENCES.md](REFERENCES.md) を参照してください（毎回の正式リリース前に監査・更新されます）。

## 一緒に XU を開発する

サンプルの実行、コンパイラの不具合報告、ドキュメントの改善、ライブラリの寄与など、どなたでも歓迎します。[コンパイラの Issues](https://github.com/ripetap/xu/issues) や [公式サイトの Issues](https://github.com/ripetap/website/issues) からご参加ください。

開発に参加する前に [貢献ガイド](CONTRIBUTING.md) および [共通リポジトリ規約](.github/REPOSITORY_RULES.md) をお読みください。メンテナーの方は [GitHub 設定チェックリスト](.github/GITHUB_SETTINGS.md) を参照してください。

[公式サイト](https://xulang.org/ja) · [GitHub](https://github.com/ripetap) · [X / @xulang_org](https://x.com/xulang_org) · [References](REFERENCES.md) · [Xu Commercial License 1.0](LICENSE)

---

<details>
<summary><strong>xulang.org の開発に参加する</strong> — Webサイトのビルド、プレイグラウンド、デプロイ</summary>

このホームページリポジトリには公式サイトのソースコードが含まれています。サイトは `VERSION` で指定された公式リリース済み **XU SDK** を使用しており、開発版ビルドとは分離されています。

### ローカルでのビルド

**Python 3.10+**（標準ライブラリのみ使用）が必要です。静的サイトのビルドと検証には XU、Node.js、隣接リポジトリは不要です。

```sh
make build                       # dist/ をビルドし、内部リンクとアセットを検証
make run                         # プレビュー：http://127.0.0.1:8080
make run PORT=18080               # 指定ポートでプレビュー
make check                       # 静的サイトのリグレッションテストを実行
make build BASE_PATH=/website  # プロジェクトのサブパス向けにビルド
make clean                       # dist/ と build/playground/ をクリーンアップ
```

| パス | 用途 |
| :--- | :--- |
| `content/{en,zh,ja,...}/` | ドキュメント、チュートリアル、ブログ、API 本文。 |
| `templates/` | ページテンプレート、API ガイド、サンプル選択設定。 |
| `www/` | スタイルシート、スクリプト、フォント、アイコン、静的アセット。 |
| `playground/typed/` | XU で書かれたブラウザ向け WebAssembly ランタイム。 |
| `scripts/` | 静的ビルダー、API 生成、リリース検証スクリプト。 |
| `tests/` | 静的サイト、プレイグラウンド、チャネルのリグレッションテスト。 |
| `brand/` | ブランドアセットとビジュアルアイデンティティガイドライン。 |

生成された出力は、Git 管理対象外の `dist/` および `build/` ディレクトリに配置されます。コンテンツフラグメントは `<!--title: ...-->` でタイトルを宣言し、`docs/start/index.html` などのディレクトリルートとしてレンダリングされます。

### 共有サイトメタデータ

ステータスページのパッケージ数は生成された `content/{en,zh}/api/index.html` インベントリから取得されます。ビルダーは両言語のインベントリ一致と各パッケージページの存在を検証します。

`templates/releases.json` はリリースノート、ブログの最新リリース一覧、サイドバーのリリースリンクを提供します。`templates/ecosystem.json` はエコシステムサイトと検索インデックスを管理し、`VERSION` はダウンロード・API リファレンス・プレイグラウンドが使用する公式 SDK を指定します。

手動で選択した言語設定は `localStorage` と 1 年有効な `SameSite=Lax` Cookie に保存され、`?lang=...` クエリパラメータでも指定できます。サイトマップは未変更の再ビルドで更新日時を偽装しないよう、意図的に `lastmod` を省略しています。

### API ドキュメントの生成

静的サイトは `VERSION` で指定されたリリース済み SDK のスナップショットを使用します。宣言とサンプルを更新するには、選択した SDK と `examples` チェックアウトおよびその完全なコミット SHA を指定します：

```sh
make api XU_ROOT=/path/to/selected-sdk XU_PACKAGES_ROOT=/path/to/selected-sdk/packages \
  XU_EXAMPLES_ROOT=../examples XU_EXAMPLES_REF=FULL_EXAMPLES_COMMIT_SHA
```

選択されたファイルはそのコミットと一致している必要があります。両方のサンプル変数が指定されていない場合、`make api` は既存のスナップショットを再利用して検証します。

### WebAssembly プレイグラウンド

適合する SDK と Node.js 22+ を使用して、XU ランナーを WebAssembly にコンパイルおよび最適化します。
ロックファイルによりビルド時に使用する Binaryen 最適化ツールのバージョンが固定されます。静的サイトのビルド自体には Python のみが必要です。

```sh
npm ci --ignore-scripts # 固定バージョンの WASM オプティマイザをインストール
make wasm XU_ROOT=/path/to/released-sdk
make check-playground  # Node.js 上で実際の WASM とサンプル実行を検証
make check-chan        # XU でネイティブチャネルサンプルを検証
make build             # ランナーを dist/ にバンドル
```

プレイグラウンドはブラウザクライアント上で動作します。通常のドキュメント閲覧やホームページアクセス時に WASM がプリロードされることはありません。初回実行時にページがモジュールをダウンロードして非同期コンパイルし、コンパイル結果をワーカーに渡してインスタンス化・実行します。

### ベンチマークとデプロイ

ベンチマークを更新する際は、同一の 6 プラットフォーム完全 Actions 成果物をダウンロードし、以下を実行します：

```sh
python3 scripts/import-benchmarks.py --artifacts DIR --bench-root PINNED_BENCH_CHECKOUT --commit FULL_SHA --run-id ID --date YYYY-MM-DD
python3 scripts/sync_all_benches.py --bench-root PINNED_BENCH_CHECKOUT
python3 scripts/gen-benchmarks.py
python3 scripts/gen_llms.py
```

インポート処理では、コンパイラの識別情報、ソースクロージャ、ブートストラップ固定点、完全なワークロード、標準出力を検証します。

`VERSION` はダウンロードページ、API ドキュメント、ブラウザランタイムが使用する公式 SDK を指定します。Cloudflare Pages ワークフローは SDK の SHA-256 を検証し、ビルド成果物をテストした上で、`main` へのプッシュ時に本番デプロイ、`dev` へのプッシュ時にプレビューデプロイを行います。

</details>

### UI API とサンプル

[日本語 UI ガイド](content/ja/docs/ui.html) と [英語ガイド](content/en/docs/ui.html) は、`VERSION` で選定された公式 Xu SDK に対応しています。`ui`、`ui/draw`、`ui/layout`、`ui/chart`、`ui/phone`、`ui/widgets`、`ui/webview`、`ui/font` の 8 パッケージすべてが公式 API ナビゲーションに含まれています。

公式の手書きガイドは `templates/api-guides/{en,zh}/ui*` にあり、セマンティック規約とフィールド説明は `templates/api-contracts.json` に配置されています。

ブラウザプレイグラウンドでは [3ページのコントロールギャラリー](https://xulang.org/ja/playground?example=ui-gallery) を提供しています。

Widgets ドキュメントは **API → UI → Widgets → コンポーネント** の階層で構成されています。`templates/widgets.json` で分類・用法・体験説明を管理し、`scripts/gen-widgets.py` が公式宣言と連動してページを生成します。
