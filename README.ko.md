<p align="center">
  <a href="https://xulang.org/ko">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ripetap/website/main/brand/xu-profile-dark.svg">
      <img src="https://raw.githubusercontent.com/ripetap/website/main/brand/xu-profile-light.svg" alt="XU — 밑바탕에 깃든 질서, 거침없는 표현." width="100%">
    </picture>
  </a>
</p>

<h1 align="center">Xu 프로그래밍 언어</h1>

<p align="center">
  <strong>밑바탕에 깃든 질서, 거침없는 표현.</strong><br>
  컴파일 타임 소유권 추론과 제로 GC(수명 주석 불필요), 함수 컬러링 없는 M:N 코루틴과 셀프호스팅 네이티브 AOT로 베어메탈 커널부터 AI·WebAssembly까지.
</p>

<p align="center">
  <a href="https://xulang.org/ko/playground"><strong>온라인 플레이그라운드 (무설치)</strong></a> &nbsp; · &nbsp;
  <a href="https://xulang.org/ko/docs/start">30초 빠른 시작</a> &nbsp; · &nbsp;
  <a href="https://xulang.org/ko/download">설치 프로그램 다운로드</a> &nbsp; · &nbsp;
  <a href="https://github.com/ripetap/xu">컴파일러 소스</a>
</p>

<p align="center">
  <a href="README.md">English</a> / <a href="README.zh-CN.md">简体中文</a> / <a href="README.zh-TW.md">繁體中文</a> / <a href="README.ja.md">日本語</a> / <strong>한국어</strong> / <a href="README.es.md">Español</a> / <a href="README.fr.md">Français</a> / <a href="README.de.md">Deutsch</a> / <a href="README.ru.md">Русский</a> / <a href="README.pt-BR.md">Português</a>
</p>

## 간결한 언어, 명확한 흐름

XU는 컴파일 타임 소유권 및 대여 검사, 경량 코루틴, 타입 안전 채널을 유기적으로 결합한 현대 시스템 프로그래밍 언어입니다. 소스 코드는 AOT를 통해 네이티브 머신 코드 또는 WebAssembly로 컴파일되며, 리소스 수명 주기는 결정론적으로 관리됩니다.

| 언어 설계 | 제공하는 가치 |
| :--- | :--- |
| **GC 없는 소유권 모델** | 컴파일 타임 이동 및 대여 검사, 수명 주기 자동 추론, 결정론적 리소스 정리. |
| **언어 내장 동시성** | `xu`로 경량 코루틴을 시작하고 타입 안전 `chan` 채널을 통해 안전하게 값을 교환. |
| **눈에 보이는 제어 흐름** | `<<`로 값을 반환하고, `>>`로 오류를 발생시키며, 호출부에서 `>>> (err) { … }`로 명시적 처리. |
| **통합 도구 체인** | `xu` 명령어 하나로 빌드, 실행, 검사, 테스트, 포맷팅, 문서 생성 및 언어 서버 지원. |

## XU 코드 읽어보기

두 개의 작업자 코루틴, 하나의 채널, 명시적인 오류 처리 경로:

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

`main.xu`로 저장한 뒤 `xu run main.xu`를 실행하면 `100`이 출력됩니다.

`#errors`로 패키지를 임포트하고, `xu worker(...)`로 코루틴을 시작합니다. 두 번의 채널 수신으로 결과를 집계하며, `score`가 실패할 경우 `>>> (err) { … }`가 기본값 `0`을 채널로 전송하고 해당 작업자를 종료합니다.

## 여기서 시작하기

설치 없이 브라우저에서 바로 [온라인 플레이그라운드](https://xulang.org/ko/playground)를 체험하거나 로컬 개발을 위해 [SDK를 다운로드](https://xulang.org/ko/download)하세요. 설치 후 다음 명령어를 실행합니다:

```sh
xu --version
xu run main.xu
xu build main.xu -o hello
```

이어서 [시작하기 가이드](https://xulang.org/ko/docs/start), [언어 레퍼런스](https://xulang.org/ko/docs/lang/syntax), 또는 [실행 가능한 공식 예제](https://github.com/ripetap/examples)를 확인하세요.

XU는 현재 **0.x 시리즈**에서 활발히 진화하고 있습니다. 출시된 SDK는 [Releases](https://github.com/ripetap/xu/releases)를, 지원 플랫폼 및 런타임 현황은 [상태 및 제한 사항](https://xulang.org/ko/docs/status)을 확인하세요. [벤치마크 대시보드](https://xulang.org/ko/benchmarks)에는 실측 워크로드, 컴파일러 버전, 소스 출처가 기록되어 있습니다.

[API 문서](https://xulang.org/api/)를 열고 "API 검색"을 통해 패키지를 찾거나 페이지 내 선언으로 바로 이동할 수 있습니다. 입력창 밖에서 `/` 키를 눌러 검색창을 열고 방향키와 Enter로 결과를 탐색하며 Escape로 닫습니다. 모바일에서는 목차가 자동으로 접혀 본문을 쾌적하게 읽을 수 있습니다. 선언 제목은 영구 링크이며 "링크 복사"로 현재 페이지나 선언을 공유할 수 있습니다.

API 색인은 자주 찾는 작업 바로가기, 주제별 설명, 표준 라이브러리·UI·확장 패키지 인라인 검색을 제공합니다. 패키지 상세 페이지 상단에는 이름, 목적, 선언 종류별로 필터링할 수 있는 선언 탐색기가 포함되어 있습니다.

## 생태계 둘러보기

| 프로젝트 | 바로가기 |
| :--- | :--- |
| **언어 및 컴파일러** | [xu](https://github.com/ripetap/xu) — 자체 호스팅 AOT 컴파일러, 표준 라이브러리, CLI 도구. |
| **예제로 배우기** | [examples](https://github.com/ripetap/examples) — 언어 기초, 동시성, 네트워킹, 데이터베이스, UI 예제. |
| **라이브러리 및 연동** | [packages](https://github.com/ripetap/packages) — 55개 공식 확장 패키지(DB, 메시징/RPC, AI/Agent/MCP/RAG 프로토콜, 멀티 백엔드 GPU: `gpu`, `llm_metal`, `metal`, `cuda_native`, `vulkan_native`). |
| **운영체제** | [XUOS](https://os.xulang.org) — 6개 아키텍처(x86_64, AArch64, RISC-V 64, ESP32-P4, RISC-V 32, Cortex-M4)를 지원하는 제로 GC 6계층 역량 마이크로커널 OS(`--profile=freestanding`). PID-1 `XuHerald`가 관리하는 11개 데몬과 Linux/macOS/Windows ABI 브리지 포함. |
| **컨테이너 엔진** | [XuBox](https://xubox.xulang.org) — 제로 GC 단일 바이너리 크로스플랫폼 컨테이너 엔진, 내장 HVF/WHPX 마이크로 VMM, 혼합 `Ed25519 + ML-DSA-65` PQ 서명, 선언형 `cluster.xun` K8s 오케스트레이션 및 제로 WebView 네이티브 GUI. |
| **로컬 LLM 엔진** | [xullm](https://xullm.xulang.org) — 순수 Xu 로컬 LLM 추론·서빙·양자화·멀티모달 VLM·GBNF/Schema·LoRA 학습 엔진(`mmap` 멀티코어 CPU + 순수 Xu Metal `--gpu`, GGUF/SafeTensors, OpenAI/Anthropic/Ollama API). |
| **미디어 & AI 엔진** | [xum](https://xum.xulang.org) — 제로 GC, GPU 우선 AOT 멀티미디어·라이브 게이트웨이(RTMP/SRT/LL-HLS)·AI 엔진(제로카피 컨테이너, Metal HDR10/VFX, 방송 오디오 DSP, MCP 2.0 173개 도구). |
| **2D/3D 게임 엔진** | [Nexus Engine](https://nexus.xulang.org) — 순수 Xu 2D/3D 게임 엔진(`#gpu` + `#window`, Meshlet VisBuffer, Clustered Forward 1024 조명, XPBD 물리, 병렬 ECS, XuScript VM/AOT, 네이티브 에디터). |
| **브라우저 & WebView** | [Horizon](https://horizon.xulang.org) — 무의존 순수 Xu 웹 브라우저 및 임베디드 WebView 엔진(13개 비순환 패키지, HTML5/CSS4, ES2026 바이트코드 VM, Wasm 2.0 + SIMD128, WebGL, 데스크톱/XUOS/헤드리스). |
| **코드 & 텍스트 편집기** | [Forge](https://forge.xulang.org) — 순수 Xu 크로스플랫폼 편집기(MIT). Piece Table, 30개 언어 구문 강조, UTF-8/GBK, Skin Studio(`.skin.xun`), Metal GPU/헤드리스, XUOS Ring-3 지원. |
| **터미널 & Shell** | [Prompt](https://prompt.xulang.org) — 순수 Xu 크로스플랫폼 GPU/프레임버퍼 터미널 에뮬레이터(MIT). DEC VT500 + SIMD, POSIX/ConPTY/XUOS PTY, `#ui/widgets` 설정, POSIX 호환 `xush` 셸 포함. |
| **파일 탐색기** | [Folio](https://folio.xulang.org) — 태그, 드래그 앤 드롭, Quick Look 미리보기, Trigram `FolioIdx` 검색 캐시를 갖춘 순수 Xu 파일 탐색기(MIT). |
| **앱 스토어 & 공용 리소스** | [Xu App Store & Assets](https://assets.xulang.org) — 간결한 Xu 앱 스토어 및 공용 글꼴, 스킨, 통합 기본 설정, 브랜드 자산 패키지(`xu-assets`). |
| **설정 표기법** | [XUN](https://xun.xulang.org) — 따옴표 없는 현대적 설정 표기법(`.xun`, `application/xun`). 명시적 `!tag` 타입, 엄격한 2칸 들여쓰기, 암묵적 변환 제로, 20개 내장 태그, 7개 공식 SDK. |
| **디자인 시스템** | [XUUI](https://ui.xulang.org) — 시맨틱 라이트/다크 토큰, 60개 SVG 아이콘, 18개 WCAG AA 컴포넌트 계약, `#ui/widgets` 바인딩을 제공하는 공식 UI 표준. |
| **양자내성 연합 프로토콜** | [Fatext](https://fatext.com) — 사람과 AI 에이전트를 위한 연합 E2EE 소셜 프로토콜 및 P2P 메시(`ristretto255` 링 서명, 혼합 `X25519 + ML-KEM-768` `PQ-TreeKEM`, 제로 JS 정적 신뢰 앵커, 단일 바이너리 `fatext-cli` 홈서버). |
| **플랫폼 & GPU 계층** | [xudl](https://github.com/ripetap/xudl) — 순수 Xu, libSDL3 없는 플랫폼 확장 및 크로스플랫폼 인큐베이션 계층(macOS/Linux/Windows/XUOS용 윈도우, 프레임버퍼 서피스, 오디오, GPU/Vulkan/D3D12, 게임패드 입력, 시스템 대화상자). |
| **에디터 지원 & Homebrew** | [vscode-xu](https://github.com/ripetap/vscode-xu) · [homebrew-tap](https://github.com/ripetap/homebrew-tap) — VS Code / Cursor용 구문 강조 및 `xu-lsp` 언어 서버, 공식 Homebrew 포뮬러. |
| **성능 및 벤치마크** | [bench](https://github.com/ripetap/bench) — 6개 OS × 아키텍처 기반 언어 간 비교 워크로드 및 재현 가능한 벤치마크 소스. |
| **웹사이트 및 문서** | [website](https://github.com/ripetap/website) — [xulang.org](https://xulang.org/ko), [생태계 디렉터리](https://xulang.org/ecosystem/), 문서 센터, WebAssembly 플레이그라운드. |

## 참고문헌 및 감사의 말

전체 생태계의 학술 논문, 기술 명세 및 개방형 표준 총색인은 [REFERENCES.md](REFERENCES.md)에서 확인할 수 있습니다(매 정식 릴리스 전 감사 및 업데이트).

## 함께 XU 만들기

예제를 실행해 보거나, 컴파일러 버그를 제보하거나, 문서를 개선하거나, 라이브러리를 기여해 주세요. [컴파일러 Issues](https://github.com/ripetap/xu/issues) 또는 [공식 웹사이트 Issues](https://github.com/ripetap/website/issues)에서 시작할 수 있습니다.

기여하기 전에 [기여 가이드](CONTRIBUTING.md)와 [공통 저장소 규칙](.github/REPOSITORY_RULES.md)을 확인해 주세요. 관리자는 [GitHub 설정 체크리스트](.github/GITHUB_SETTINGS.md)를 참고하시기 바랍니다.

[공식 웹사이트](https://xulang.org/ko) · [GitHub](https://github.com/ripetap) · [X / @xulang_org](https://x.com/xulang_org) · [References](REFERENCES.md) · [Xu Commercial License 1.0](LICENSE)

---

<details>
<summary><strong>xulang.org 개발 참여하기</strong> — 웹사이트 빌드, 플레이그라운드 및 배포</summary>

이 홈 저장소에는 공식 웹사이트의 소스 코드가 포함되어 있습니다. 사이트는 `VERSION`에 지정된 공식 출시 **XU SDK**를 사용하며, 개발 빌드는 별도로 관리됩니다.

### 로컬 빌드

**Python 3.10+** (표준 라이브러리만 사용)가 필요합니다. 정적 사이트 빌드 및 검사에는 XU, Node.js 또는 인접 저장소가 필요하지 않습니다.

```sh
make build                       # dist/ 빌드 및 내부 링크/애셋 검증
make run                         # 미리보기: http://127.0.0.1:8080
make run PORT=18080               # 특정 포트로 미리보기
make check                       # 정적 사이트 회귀 테스트 실행
make build BASE_PATH=/website  # 하위 경로용 빌드
make clean                       # dist/ 및 build/playground/ 정리
```

| 경로 | 용도 |
| :--- | :--- |
| `content/{en,zh,ko,...}/` | 문서, 튜토리얼, 블로그, API 본문. |
| `templates/` | 페이지 템플릿, API 가이드, 예제 선택 설정. |
| `www/` | 스타일시트, 스크립트, 폰트, 아이콘, 정적 애셋. |
| `playground/typed/` | XU로 작성된 브라우저 WebAssembly 런타임. |
| `scripts/` | 정적 빌더, API 생성 및 릴리스 검증 스크립트. |
| `tests/` | 정적 사이트, 플레이그라운드, 채널 회귀 테스트. |
| `brand/` | 브랜드 애셋 및 비주얼 아이덴티티 가이드라인. |

생성된 출력물은 gitignore 처리된 `dist/` 및 `build/` 디렉터리에 저장됩니다. 콘텐츠 조각은 `<!--title: ...-->`로 제목을 선언하고 `docs/start/index.html`과 같은 디렉터리 라우트로 렌더링됩니다.

### 공유 사이트 메타데이터

상태 페이지의 패키지 수는 생성된 `content/{en,zh}/api/index.html` 인벤토리에서 가져옵니다. 빌더는 두 언어 인벤토리의 일치 여부와 각 패키지 페이지 존재 여부를 검증합니다.

`templates/releases.json`은 릴리스 노트, 블로그의 최근 릴리스 목록, 사이드바 릴리스 링크를 제공합니다. `templates/ecosystem.json`은 생태계 사이트와 검색 인덱스를 관리하며, `VERSION`은 다운로드·API 레퍼런스·플레이그라운드에서 사용하는 공식 SDK를 지정합니다.

수동으로 선택한 언어 설정은 `localStorage`와 1년 만료 `SameSite=Lax` 쿠키에 저장되며 `?lang=...` 쿼리 매개변수로도 지정할 수 있습니다. 사이트맵은 변경 없는 재빌드가 새 콘텐츠로 오해되지 않도록 의도적으로 `lastmod`를 생략합니다.

### API 문서 생성

정적 사이트는 `VERSION`에 명시된 공식 SDK의 스냅샷을 사용합니다. 선언과 예제를 갱신하려면 선택한 SDK와 `examples` 체크아웃 및 전체 커밋 SHA를 지정하세요:

```sh
make api XU_ROOT=/path/to/selected-sdk XU_PACKAGES_ROOT=/path/to/selected-sdk/packages \
  XU_EXAMPLES_ROOT=../examples XU_EXAMPLES_REF=FULL_EXAMPLES_COMMIT_SHA
```

### WebAssembly 플레이그라운드

호환되는 SDK와 Node.js 22+를 사용하여 XU 러너를 WebAssembly로 컴파일하고 최적화합니다.
락 파일은 빌드에 사용되는 Binaryen 최적화 도구 버전을 고정합니다. 정적 사이트 빌드 자체에는 Python만 필요합니다.

```sh
npm ci --ignore-scripts # 고정 버전 WASM 최적화 도구 설치
make wasm XU_ROOT=/path/to/released-sdk
make check-playground  # Node.js에서 실제 WASM 및 예제 실행 검증
make check-chan        # XU로 네이티브 채널 예제 검증
make build             # 러너를 dist/에 번들링
```

플레이그라운드는 브라우저 클라이언트에서 동작합니다. 일반 문서 열람 시 WASM을 미리 로드하지 않습니다.

### 벤치마크 및 배포

벤치마크를 갱신할 때 동일한 6개 플랫폼 Actions 아티팩트를 다운로드한 후 다음을 실행합니다:

```sh
python3 scripts/import-benchmarks.py --artifacts DIR --bench-root PINNED_BENCH_CHECKOUT --commit FULL_SHA --run-id ID --date YYYY-MM-DD
python3 scripts/sync_all_benches.py --bench-root PINNED_BENCH_CHECKOUT
python3 scripts/gen-benchmarks.py
python3 scripts/gen_llms.py
```

`VERSION`은 다운로드 페이지, API 문서, 브라우저 런타임에서 사용하는 공식 SDK를 지정합니다. Cloudflare Pages 워크플로는 SDK의 SHA-256을 검증하고 빌드 결과물을 테스트한 후 `main` 푸시 시 프로덕션 배포, `dev` 푸시 시 프리뷰 배포를 수행합니다.

</details>

### UI API 및 예제

[한국어 UI 가이드](content/ko/docs/ui.html)와 [영어 가이드](content/en/docs/ui.html)는 `VERSION`에 선정된 공식 Xu SDK에 대응합니다. `ui`, `ui/draw`, `ui/layout`, `ui/chart`, `ui/phone`, `ui/widgets`, `ui/webview`, `ui/font` 8개 패키지 모두 공식 API 네비게이션에 포함되어 있습니다.

브라우저 플레이그라운드에서는 [3페이지 컨트롤 갤러리](https://xulang.org/ko/playground?example=ui-gallery)를 제공합니다.

Widgets 문서는 **API → UI → Widgets → 컴포넌트** 구조로 구성되어 있습니다. `templates/widgets.json`에서 분류, 사용법, 경험 설명을 관리하며 `scripts/gen-widgets.py`가 공식 선언과 결합하여 페이지를 생성합니다.
