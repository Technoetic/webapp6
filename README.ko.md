<h1 align="center">⚡ webapp7</h1>

<p align="center">
  <b>웹앱 7원칙(기본 6원칙 + 선택형 iOS·안드로이드 설치형 PWA)을 Antigravity CLI(<code>agy</code>), Claude Code, Codex에 한 번에 설치하는 스킬 플러그인입니다.</b><br>
  AI 코딩 에이전트가 웹앱을 만들거나 고치거나 검토할 때 사용합니다. 선택 항목으로 카운트업 숫자와 스크롤 애니메이션 규칙도 함께 담겨 있습니다.
</p>

<div align="center">

<a href="https://github.com/Technoetic/webapp7/releases/tag/v0.4.0"><img src="docs/art/badges/release.svg" alt="Release v0.4.0"></a>
<a href="LICENSE"><img src="docs/art/badges/license.svg" alt="License MIT"></a>
<a href="https://github.com/Technoetic/webapp7/actions/workflows/ci.yml"><img src="https://github.com/Technoetic/webapp7/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
<a href="#-설치"><img src="docs/art/badges/hosts.svg" alt="Hosts: agy, Claude, Codex"></a>
<br>
<a href="#-웹앱-7원칙"><img src="docs/art/badges/principles.svg" alt="Principles: 7 (6 + PWA)"></a>
<a href="#-제7원칙-설치형-웹앱-ios안드로이드-pwa"><img src="docs/art/mdviz/badge-pwa.svg" alt="Rule 7: iOS & Android PWA"></a>
<a href="#-실제-앱-합격-기준"><img src="docs/art/badges/checks.svg" alt="Real-app checks: 20"></a>
<a href="tests/test_plugin.py"><img src="docs/art/badges/tests.svg" alt="Tests: 16"></a>
<a href="#-하는-일과-하지-않는-일"><img src="docs/art/badges/payload.svg" alt="Plugin payload: 10 files · 43 KiB"></a>

</div>

<p align="center">
  <img src="docs/art/mdviz/hero.svg" width="880" alt="webapp7 v0.4.0 히어로 배너: 웹앱 7원칙(기본 6원칙 + iOS·안드로이드 PWA), 실제 앱 검증 20건, 3호스트, 16시험, MIT.">
</p>

<div align="center">

[English README](README.md) · [변경 이력](CHANGELOG.md) · [보안](SECURITY.md) · [기여 안내](CONTRIBUTING.md) · [MIT 라이선스](LICENSE) · **v0.4.0**

</div>

<p align="center">
  <kbd>agy</kbd> <kbd>/webapp7</kbd> &nbsp;·&nbsp; <kbd>Claude Code</kbd> <kbd>/webapp7:webapp7</kbd> &nbsp;·&nbsp; <kbd>Codex</kbd> <kbd>&#36;webapp7:webapp7</kbd> &nbsp;·&nbsp; <kbd>외부 의존성 0개</kbd>
</p>

<p align="center">
  <img src="docs/art/mdviz/kpi.svg" width="880" alt="webapp7 v0.4.0 핵심 지표: 7원칙(+1 PWA), 실제 앱 검증 20건(+5), 3호스트(단일 폴더), 플러그인 10개 파일(~43 KiB, 텍스트 + 아이콘 전용).">
</p>

## 🧭 한눈에 보기

경량 플러그인 폴더 하나(`plugins/webapp7/`)에 세 호스트의 매니페스트와 단일 스킬을 담았습니다.
세 호스트 모두 동일한 영문 정본 `SKILL.md`와 두 참고 문서(`references/motion.md`는 모션이 해당할 때만 읽기)를
공유합니다.

```mermaid
%%{init: {'layout': 'dagre', 'theme': 'base', 'themeVariables': {'lineColor': '#8B93A7', 'edgeLabelBackground': '#131621', 'fontSize': '14px'}}}%%
flowchart LR
    accTitle: 하나의 플러그인 폴더, 세 호스트
    accDescr: plugins/webapp7 폴더가 Antigravity CLI, Claude Code, Codex 매니페스트를 모두 담고 하나의 SKILL.md와 두 참고 문서로 연결됩니다.
    SRC["📁 plugins/webapp7<br/>10개 파일 · ~43 KiB"]:::src
    SRC --> AGM["plugin.json"]:::cyan --> AG["🪐 Antigravity CLI<br/>/webapp7"]:::cyan
    SRC --> CCM[".claude-plugin/plugin.json"]:::amber --> CC["🤖 Claude Code<br/>/webapp7:webapp7"]:::amber
    SRC --> CXM[".codex-plugin/plugin.json"]:::violet --> CX["🧠 Codex<br/>$webapp7:webapp7"]:::violet
    AG & CC & CX --> SK["📘 SKILL.md"]:::lime
    SK --> GUIDE["references/webapp-principles.md<br/>7원칙 + 20개 합격 기준"]:::lime
    SK -. "모션 적용 시" .-> MOTION["references/motion.md<br/>카운트업 + 스크롤 규칙"]:::magenta

    classDef src fill:#131621,stroke:#94A3B8,color:#F8FAFC,stroke-width:2px
    classDef cyan fill:#062F33,stroke:#00F5D4,color:#CCFBF1,stroke-width:2px
    classDef amber fill:#3A2306,stroke:#FF9E00,color:#FEF3C7,stroke-width:2px
    classDef violet fill:#1E1650,stroke:#7B61FF,color:#EDE9FE,stroke-width:2px
    classDef lime fill:#1A2E05,stroke:#C8FF00,color:#ECFCCB,stroke-width:2px
    classDef magenta fill:#4A0D2C,stroke:#FF2E93,color:#FCE7F3,stroke-width:2px
```

> [!NOTE]
> `docs/art/`의 모든 배지·SVG 차트·시퀀스 도식·GIF/PNG는 외부 패키지 없이 Python 3 표준 라이브러리만으로
> 동작하는 `tools/generate_art.py`(CI `--check`로 드리프트 차단)와 [md-viz](https://github.com/Technoetic/md-viz)
> 표준 라이브러리 생성기(`docs/art/mdviz/`)로 만듭니다.

## 🧱 웹앱 7원칙

| # | 원칙 | 범위 | 지켜야 할 결과 |
|:---:|---|---|---|
| **1** | **책임별 JavaScript 모듈** | 기본 | 진입점·화면·서비스·공통 기능을 소스에서 분리. 단일 HTML 번들 배포도 허용. |
| **2** | **CSS 계층 분리** | 기본 | 디자인 토큰·기본 스타일·컴포넌트 스타일을 소스에서 분리. 기존 스타일 체계가 충족하면 유지. |
| **3** | **화면·서비스 경계** | 기본 | 별도 관례가 없는 새 코드는 책임별 클래스 사용; hooks·composables 등 프레임워크 관례 유지. |
| **4** | **비동기 로딩과 렌더링** | 기본 | `async`/`await`로 I/O 처리; 로딩·빈 값·성공·오류 구분 및 취소/요청 ID로 경합 차단. |
| **5** | **단일 진입점과 화면 URL** | 기본 | 화면마다 공유 URL 부여; 딥링크·새로고침·뒤로/앞으로 동작, 없는 자산·API는 진짜 `404` 반환. |
| **6** | **안전한 배포 갱신** | 기본 | 열린 탭도 바뀐 배포(롤백 포함)를 감지해 다음 안전한 이동에서 대상 URL을 문서 전체로 자동 로드. |
| **7** | **설치형 웹앱 (iOS·안드로이드 PWA)** | 선택 | 고정 `id` 매니페스트 + 192/512 아이콘, 진짜 `404`를 지키고 배포를 숨기지 않는 버전별 서비스 워커, iOS·안드로이드 실기 검증. |

영문 정본 가이드: [`references/webapp-principles.md`](plugins/webapp7/skills/webapp7/references/webapp-principles.md).

> [!IMPORTANT]
> 제7원칙은 **설치형 웹앱**으로 배포할 때만 적용합니다. 일반 웹사이트는 기본 6원칙(1–6)만 충족하면 되며
> 제7원칙을 강제하지 않습니다.

## 🚀 제6원칙: 안전한 배포 갱신

실제 앱 합격 기준 **20건 중 10건**이 제6원칙(안전한 배포 갱신)을 다룹니다.
이미 열려 있던 탭은 백그라운드 강제 새로고침 없이 새 배포를 감지하고, 다음 안전한 이동에서 대상 URL을
전체 문서로 자동 전환합니다.

```mermaid
%%{init: {'layout': 'dagre', 'theme': 'base', 'themeVariables': {'lineColor': '#8B93A7', 'edgeLabelBackground': '#131621', 'fontSize': '13px'}}}%%
flowchart LR
    accTitle: 제6원칙 판정 흐름
    accDescr: 이동, 탭 복귀, BFCache 복원 시 동일 출처 버전 응답을 확인합니다. 실패 시 유지, 같으면 일반 이동, 다르면 직전 dirty/저장 상태를 재확인해 보호하거나 대상 URL을 전체 문서로 로드합니다.
    EV["🧭 이동 / 탭 복귀 /<br/>BFCache 복원"]:::cyan --> VER{"신선한 버전<br/>응답 수신?"}:::amber
    VER -- "실패 / 타임아웃" --> KEEP["현재 앱·초안 유지;<br/>다음에 재확인"]:::lime
    VER -- "수신" --> CMP{"serverBuild !=<br/>loadedBuild?"}:::amber
    CMP -- "같음" --> SAME["일반 이동"]:::lime
    CMP -- "다름 / 롤백" --> DIRTY{"직전 재확인:<br/>초안·저장 중?"}:::magenta
    DIRTY -- "예" --> PROTECT["알림·작업 보호;<br/>백그라운드 강제 리로드 금지"]:::magenta
    DIRTY -- "아니오" --> FULL["🚀 대상 URL<br/>전체 문서 로드"]:::violet

    classDef cyan fill:#062F33,stroke:#00F5D4,color:#CCFBF1,stroke-width:2px
    classDef amber fill:#3A2306,stroke:#FF9E00,color:#FEF3C7,stroke-width:2px
    classDef violet fill:#1E1650,stroke:#7B61FF,color:#EDE9FE,stroke-width:2px
    classDef lime fill:#1A2E05,stroke:#C8FF00,color:#ECFCCB,stroke-width:2px
    classDef magenta fill:#4A0D2C,stroke:#FF2E93,color:#FCE7F3,stroke-width:2px
```

다음 이동 대상 URL `u`의 전체 문서 전환 조건:

```math
\mathrm{fullLoad}(u) \Leftarrow \mathrm{id}_{\mathrm{loaded}} \neq \mathrm{id}_{\mathrm{fresh}} \;\land\; \lnot\,\mathrm{dirty} \;\land\; \lnot\,\mathrm{saving}
```

> [!WARNING]
> 수동 새로고침 안내 배너, "업데이트 수락" 버튼, F5 안내만으로는 제6원칙을 충족하지 못합니다.
> 다음 안전한 이동에서 대상 URL을 자동으로 전체 문서 로드해야 합니다.

> [!CAUTION]
> 백그라운드에서 페이지를 강제로 새로고침하지 마세요. 전환 직전에 미저장 입력과 진행 중인 저장을
> 반드시 재확인해 저장·취소·명시적 폐기 전까지 보호해야 합니다.

<p align="center">
  <img src="docs/art/rule6-sequence.svg" width="840" alt="열려 있던 빌드 A 탭이 빌드 B 배포 후 버전 확인을 거쳐 안전한 전체 문서 전환, 초안·저장 보호, 네트워크 실패 유지의 세 분기로 동작하는 시퀀스 다이어그램.">
</p>

## 📲 제7원칙: 설치형 웹앱 (iOS·안드로이드 PWA)

| 영역 | 요구 사항 |
|---|---|
| **매니페스트** | `name`·`short_name`·`start_url`·`scope`·`display`·`theme_color`·`background_color`, 192·512 PNG 아이콘, **고정 `id`**(`id`가 바뀌면 설치본이 중복됨). |
| **서비스 워커** | HTTPS 필수. 오프라인 앱 셸을 캐시하되 **배포를 숨기지 않음** — 화면 경로에만 HTML을 돌려주고 없는 자산·API는 네트워크로 보내 진짜 `404` 유지. |
| **배포 갱신** | 서비스 워커가 먼저 갱신되고 페이지가 따라감. 제6원칙 빌드 ID 비교를 설치본에도 적용하며, 초안·저장 중일 때 `skipWaiting`+`clients.claim` 강제 전환 금지. |
| **iOS** | *홈 화면에 추가*만 지원(`beforeinstallprompt` 없음). 설치본은 사파리 탭과 **별도 저장소**를 쓰므로 콜드 스타트·탭 복귀·안전 영역(`viewport-fit=cover`·`env(safe-area-inset-*)`)·`100vh` 점검. |
| **안드로이드** | `beforeinstallprompt`를 보관해 사용자 요청 시 표시; 뒤로 가기 제스처와 제5원칙 history 정합 및 재개 시 낡은 데이터 없음 확인. |
| **저장 고지** | 기기 로컬에만 저장되는 데이터는 명확히 고지; 재연결 시 안전한 멱등 저장과 서버/저장소 확인 후 완료 표시. |

<p align="center">
  <img src="docs/art/mdviz/pwa-timeline.svg" width="840" alt="제7원칙 설치형 웹앱 5트랙 수명주기 타임라인: 매니페스트, 서비스 워커 셸, 진짜 404, 제6원칙 배포 갱신, iOS·안드로이드 실기 검증.">
</p>

## 🧪 실제 앱 합격 기준

변경한 범위에 맞는 항목을 실제 앱 환경에서 실행하고, 미실행 항목은 `untested`, 미지원 항목은 `unsupported`로
구분해 보고합니다.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'xyChart': {'backgroundColor': '#131621', 'titleColor': '#E8ECF5', 'xAxisLabelColor': '#E8ECF5', 'yAxisLabelColor': '#E8ECF5', 'xAxisTitleColor': '#A7B0C4', 'yAxisTitleColor': '#A7B0C4', 'xAxisLineColor': '#8B93A7', 'yAxisLineColor': '#8B93A7', 'xAxisTickColor': '#8B93A7', 'yAxisTickColor': '#8B93A7', 'plotColorPalette': '#00F5D4'}}}}%%
xychart-beta
    title "원칙 구간별 실제 앱 합격 기준 20건"
    x-axis ["1-3원칙 구조", "4원칙 비동기", "5원칙 라우팅", "6원칙 배포갱신", "7원칙 설치형"]
    y-axis "항목 수" 0 --> 10
    bar [2, 1, 2, 10, 5]
```

<details open>
<summary><strong>📊 검증 시각화 (무설치 Python 표준 라이브러리 생성)</strong></summary>

| 🍩 합격 기준 비중 (`20건`) | 🎬 에이전트 검증 루프 (`읽기 → 적용 → 확인`) |
|:---:|:---:|
| ![실제 앱 합격 기준 20건 비중 도넛](docs/art/mdviz/checks-donut.svg) | <picture><source media="(prefers-reduced-motion: reduce)" srcset="docs/art/mdviz/loop.png"><img src="docs/art/mdviz/loop.gif" width="420" alt="시안(규칙 읽기), 라임(7원칙 적용), 마젠타(20건 검증) 3트랙 16스텝 루프 애니메이션."></picture><br><sub>시안: 규칙 읽기 · 라임: 7원칙 적용 · 마젠타: 20건 검증</sub> |

</details>

<details>
<summary><b>합격 기준 20건 전체 보기</b> (1–3원칙: 2 · 4원칙: 1 · 5원칙: 2 · 6원칙: 10 · 7원칙: 5)</summary>

| 구분 | 검증 항목 |
|---|---|
| **1–3원칙 구조** | JS·CSS 소스 · 프로젝트 관례 |
| **4원칙 비동기** | 비동기 오류·경합 |
| **5원칙 라우팅** | 직접 링크·새로고침 · Back/Forward·`404` |
| **6원칙 배포 갱신** | 새 진입 A → B · 이미 열린 A 탭 · 시작 시점 경합 · 탭 복귀·history 복원 · dirty 입력 · 저장 중·확인 중 편집 · 롤백 B → A · 버전 조회 실패 · 데이터만 갱신 · 자산·인증 캐시 |
| **7원칙 설치형 PWA** | 양 플랫폼 설치 · 오프라인 셸 · 서비스 워커 배포 갱신 · iOS 설치본 맥락 · 안드로이드 통합 |

</details>

## ✨ 선택 항목: 카운트업·스크롤 애니메이션

랜딩·포트폴리오·소개 화면, KPI 요약 영역, 또는 사용자가 명시적으로 요청할 때만 적용합니다.
세부 영문 정본: [`references/motion.md`](plugins/webapp7/skills/webapp7/references/motion.md).

> [!IMPORTANT]
> 업무 입력 화면, 데이터 표, 실시간 운영 값에는 모션을 넣지 마세요. 모션 규칙과 웹앱 7원칙이
> 부딪히면 7원칙이 우선합니다.

- **내용 우선:** 최종 숫자와 본문을 HTML에 직접 두고, 시작 상태는 스크립트가 붙이는 클래스로만 적용합니다.
- **접근성·인쇄:** `prefers-reduced-motion: reduce`에서는 즉시 최종 상태를 표시하고, 움직이는 숫자는 `aria-hidden="true"` + `.sr-only` 최종값(`aria-live` 금지), `@media print`/`beforeprint`로 인쇄 누락을 막습니다.
- **합성 속성·수명주기:** `transform`·`opacity`만 움직이며, 화면 해제 시 `cancelAnimationFrame`/`disconnect()`와 BFCache(`pagehide`/`pageshow`) 복원을 처리합니다.
- **형식·API 지표:** `Intl.NumberFormat` 사용(`건·명·개` 등 한국어 단위는 `style: 'unit'` 밖으로 분리) 및 API 로딩 자리표시로 `0` 사용 금지.
- **스크롤:** 등장 효과와 `@supports (animation-timeline: scroll())` 진행 표시로 제한하며 스크롤 하이재킹을 금지합니다.

규칙에 부합하는 예시 ease-out 곡선(`1 s <= T <= 2 s`, 목표값 `V` 정확 일치):

$$
v(t) = V\left(1-\left(1-\frac{t}{T}\right)^{3}\right), \qquad 1\text{ s} \le T \le 2\text{ s}, \qquad v(T) = V
$$

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/art/hero.png">
    <img src="docs/art/hero.gif" width="840" alt="webapp7 v0.4.0 지표(7원칙, 3호스트, PWA 2플랫폼, 20개 실제 앱 검증, 16개 패키징 시험, 2개 CI OS)를 1.2초 동안 한 번만 카운트업하는 모션 시연.">
  </picture>
</p>

<p align="center">
  <img src="docs/art/motion-curve.svg" width="840" alt="왼쪽에 1.2초 3차 ease-out 곡선과 선형 기준선을, 오른쪽에 100ms 간격으로 1회 재생되는 6개 KPI 타일 타임라인을 나타낸 벡터 도식.">
</p>

## 🔌 설치

### 🪐 Antigravity CLI (`agy`)

```sh
agy plugin install https://github.com/Technoetic/webapp7/tree/main/plugins/webapp7
```

> [!TIP]
> 이 불변 릴리스에 고정하려면 `https://github.com/Technoetic/webapp7/tree/v0.4.0/plugins/webapp7`을 사용하세요.
> [릴리스 v0.4.0](https://github.com/Technoetic/webapp7/releases/tag/v0.4.0)에 결정적 슬림 플러그인 ZIP과 `SHA256SUMS.txt`도 첨부되어 있습니다.

### 🤖 Claude Code

```sh
claude plugin marketplace add Technoetic/webapp7
claude plugin install webapp7@technoetic-webapp7
```

Claude Code 2.1.275 이상에서는 세션 안에서 한 번에 설치할 수도 있습니다:
`/plugin install webapp7 --marketplace Technoetic/webapp7`

### 🧠 Codex

```sh
codex plugin marketplace add Technoetic/webapp7
codex plugin add webapp7@technoetic-webapp7
```

## 🎯 사용

| 호스트 | 부르는 법 |
|---|---|
| **Claude Code** | `/webapp7:webapp7 결제 화면 검토해 줘` (웹앱 작업이면 자동 선택 가능) |
| **Codex** | `$webapp7:webapp7 결제 화면 검토해 줘` |
| **Antigravity CLI** | `/webapp7 결제 화면 검토해 줘` (웹앱 작업이면 자동 선택 가능) |

대상을 적지 않으면 현재 대화의 웹앱 작업에 적용하고, 진행 중인 웹앱 작업이 없으면 앱을 새로 만들지 않고
규칙과 호출법만 안내합니다.

## 🔒 하는 일과 하지 않는 일

- **텍스트 + 아이콘 전용:** `assets/icon.png`(`1024×1024`) 외에 `plugins/webapp7/`은 순수 텍스트 파일만
  포함합니다(`SKILL.md`, 영문 정본 참고 문서 2종, `agents/openai.yaml`, 3호스트 매니페스트, `README.md`,
  `LICENSE`). 스크립트·훅·MCP 서버·네트워크 호출이 전혀 없습니다.
- **호스트 권한 존중:** 에이전트가 임의로 설치·배포·호스트 설정을 바꾸지 않도록 지시하며, 실제 권한과
  승인은 사용하는 호스트 정책을 따릅니다.
- **정직한 검증 경계:** 실제로 검증한 항목과 미검증 항목을 구분해 보고하도록 지시합니다. 스킬 발견은
  지침 전달을 뜻할 뿐 준수 자체를 보장하지 않습니다.

> [!CAUTION]
> 설치 시 호스트에 전달되는 범위는 `plugins/webapp7/` 폴더 전체입니다. 스크립트·훅·두 번째 스킬 폴더를
> 추가하면 10개 텍스트 플러그인의 동작이 세 호스트에서 달라질 수 있으므로 변경 후 반드시 `tests/test_plugin.py`를 통과시키세요.

## 📁 저장소 구조

<!-- md-viz:start:repo-tree -->
```text
webapp7/                          ← 저장소 루트
├── .agents/                      ← Codex 마켓플레이스 메타데이터
│   └── plugins/                  ← Codex 마켓플레이스 카탈로그 폴더
│       └── marketplace.json      ← Codex 플러그인 마켓플레이스 매니페스트
├── .claude-plugin/               ← Claude Code 마켓플레이스 메타데이터
│   └── marketplace.json          ← Claude Code 플러그인 마켓플레이스 매니페스트
├── .github/                      ← GitHub 이슈·PR 템플릿 및 CI 자동화
│   ├── ISSUE_TEMPLATE/           ← 버그 제보 및 원칙 제안 양식
│   │   ├── bug_report.md         ← 버그 제보 템플릿
│   │   └── rule_proposal.md      ← 원칙 제안 템플릿
│   ├── workflows/                ← 지속적 통합(CI) 워크플로
│   │   └── ci.yml                ← Ubuntu·Windows 시험, 아트 드리프트, 결정적 ZIP CI
│   └── pull_request_template.md  ← PR 체크리스트 템플릿
├── docs/                         ← README 시각화 자산 (Python 표준 라이브러리만)
│   └── art/                      ← 재현 가능한 배지, 1회 재생 히어로 및 벡터 SVG
│       ├── badges/               ← WCAG 대비 2톤 SVG 배지 7종
│       ├── mdviz/                ← md-viz 순수 SVG 배너·KPI·도넛·타임라인 및 루프 GIF·PNG
│       ├── hero.gif              ← 1.2초 3차 ease-out 1회 재생 카운트업 애니메이션
│       ├── hero.png              ← prefers-reduced-motion용 최종 프레임 정지 PNG
│       ├── motion-curve.svg      ← ease-out 곡선 및 6타일 시차 타임라인 도식
│       └── rule6-sequence.svg    ← 제6원칙 열린 탭 무중단 배포 전환 시퀀스 도식
├── plugins/                      ← 설치형 플러그인 패키지
│   └── webapp7/                  ← 3호스트 공용 단일 플러그인 (10개 파일: 텍스트 + 아이콘)
│       ├── .claude-plugin/       ← Claude Code 매니페스트 폴더
│       ├── .codex-plugin/        ← Codex 매니페스트 폴더
│       ├── assets/               ← 플러그인 아이콘 (1024x1024 PNG)
│       ├── skills/               ← 단일 정본 webapp7 스킬 및 영문 참고 문서 2종
│       ├── LICENSE               ← 플러그인 동봉 MIT 라이선스 사본
│       ├── plugin.json           ← Antigravity CLI 플러그인 매니페스트
│       └── README.md             ← 플러그인 폴더 단독 안내
├── tests/                        ← 자동 검증 테스트 스위트
│   └── test_plugin.py            ← 16개 패키징·링크·앵커·위생·아트·ZIP 시험
├── tools/                        ← 무의존성 Python stdlib 빌드·아트 생성기
│   ├── build_release_zip.py      ← 결정적 UTC 슬림 플러그인 ZIP + SHA256SUMS 생성기
│   └── generate_art.py           ← docs/art/ 생성기 및 CI --check 드리프트 가드
├── .gitattributes                ← LF 줄바꿈 강제 설정
├── .gitignore                    ← 로컬 캐시·임시 산출물 제외 설정
├── CHANGELOG.md                  ← 버전별 변경 이력 (v0.1.0–v0.4.0)
├── CODE_OF_CONDUCT.md            ← 커뮤니티 행동 강령
├── CONTRIBUTING.md               ← 기여 절차 및 로컬 검증 명령
├── LICENSE                       ← MIT 라이선스
├── README.ko.md                  ← 한국어 README (영문과 구조 동등)
├── README.md                     ← 영문 정본 README (md-viz 시각화 적용)
└── SECURITY.md                   ← 보안 범위 및 검증 경계
```
<!-- md-viz:end:repo-tree -->

## 🧬 출처 및 라이선스

기본 6원칙(1–6)은 [Technoetic/agentic-vault](https://github.com/Technoetic/agentic-vault) (`v0.56.0`, MIT)의
`docs/webapp-principles.md`를 독립 설치용으로 옮긴 것이며, v0.4.0에서 제7원칙(iOS·안드로이드 설치형 PWA)을
더했습니다. 시각 자산은 [md-viz](https://github.com/Technoetic/md-viz) (MIT)와 저장소 자체 Python 표준 라이브러리
스크립트로 생성했습니다. [MIT 라이선스](LICENSE)로 배포됩니다.
