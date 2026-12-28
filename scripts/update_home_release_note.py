#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.1 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-21-0'
BLOG = '/blog/xu-0-21-1'

LEAD = {
    'en': ('ships <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> with zero-clone <code>MFn</code> handoff, unified <code>post-dfe</code> and parallel ARM64 codegen, <code>g0</code> worker spawn, live-slot coroutine stacks, two-phase ANF lowering, and official ecosystem launches for <a href="https://xullm.xulang.org">xullm</a> and <a href="https://xubox.xulang.org">XuBox</a> (<code>macos-arm64</code> wins vs Clang <code>87 → 96/157</code>, <code>thread_ring -28.1%</code> to <code>-55.7%</code>)'),
    'zh': ('在 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> 中落地零克隆 <code>MFn</code> 移交、统一 <code>post-dfe</code> 与并行 ARM64 代码生成、<code>g0</code> 线程拉起、协程栈按活槽分级与双阶段 ANF 降级，并正式上线 <a href="https://xullm.xulang.org">xullm</a> 与 <a href="https://xubox.xulang.org">XuBox</a> 生态子站（<code>macos-arm64</code> 对 Clang 胜场 <code>87 → 96/157</code>，<code>thread_ring</code> 提速 <code>-28.1% ~ -55.7%</code>）'),
    'zh-tw': ('於 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> 落地零複製 <code>MFn</code> 移交、統一 <code>post-dfe</code> 與並行 ARM64 程式碼產生、<code>g0</code> 執行緒建立、協程堆疊按活槽分級與雙階段 ANF 降級，並正式上線 <a href="https://xullm.xulang.org">xullm</a> 與 <a href="https://xubox.xulang.org">XuBox</a> 生態子站'),
    'ja': ('は <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> でゼロクローン <code>MFn</code>、統合 <code>post-dfe</code> と並列 ARM64 コード生成、<code>g0</code> ワーカー起動、2 段階 ANF 降格を提供し、<a href="https://xullm.xulang.org">xullm</a> と <a href="https://xubox.xulang.org">XuBox</a> を公式エコシステムに公開しました'),
    'ko': ('은 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a>에서 제로 클론 <code>MFn</code>, 통합 <code>post-dfe</code> 및 병렬 ARM64 코드 생성, <code>g0</code> 워커 생성, 2단계 ANF를 제공하며 <a href="https://xullm.xulang.org">xullm</a>과 <a href="https://xubox.xulang.org">XuBox</a>를 공식 생태계에 출시했습니다'),
    'es': ('incorpora en <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> <code>MFn</code> sin clones, <code>post-dfe</code> unificado y codegen ARM64 paralelo, workers en <code>g0</code>, ANF en dos fases, y lanza <a href="https://xullm.xulang.org">xullm</a> y <a href="https://xubox.xulang.org">XuBox</a> en el ecosistema'),
    'fr': ('apporte dans <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> <code>MFn</code> zéro-clone, <code>post-dfe</code> unifié et codegen ARM64 parallèle, spawn worker sur <code>g0</code>, ANF en deux phases, et lance <a href="https://xullm.xulang.org">xullm</a> et <a href="https://xubox.xulang.org">XuBox</a> dans l’écosystème'),
    'de': ('bringt in <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> Zero-Clone-<code>MFn</code>, vereinheitlichtes <code>post-dfe</code> und paralleles ARM64-Codegen, <code>g0</code>-Worker-Spawn, 2-Phasen-ANF sowie <a href="https://xullm.xulang.org">xullm</a> und <a href="https://xubox.xulang.org">XuBox</a> im Ökosystem'),
    'ru': ('внедряет в <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> zero-clone <code>MFn</code>, единый <code>post-dfe</code> и параллельный кодоген ARM64, запуск воркеров через <code>g0</code>, двухфазный ANF, а также запускает <a href="https://xullm.xulang.org">xullm</a> и <a href="https://xubox.xulang.org">XuBox</a> в экосистеме'),
    'pt-br': ('traz no <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.1">0.21.1</a> <code>MFn</code> zero-clone, <code>post-dfe</code> unificado e codegen ARM64 paralelo, spawn de workers em <code>g0</code>, ANF em duas fases, e lança <a href="https://xullm.xulang.org">xullm</a> e <a href="https://xubox.xulang.org">XuBox</a> no ecossistema'),
}

TAIL = {
    'en': ' and passes all {benches} canonical benchmarks across six platforms ({runs}, all passed).',
    'zh': '，并通过六大平台全部 {benches} 项横测（{runs} 全量通过）。',
    'zh-tw': '，並通過六大平台全部 {benches} 項基準橫測（{runs} 全量通過）。',
    'ja': '、全 6 プラットフォーム {benches} ベンチマーク（{runs}・全件合格）を達成しました。',
    'ko': ', 6개 플랫폼 {benches}개 벤치마크({runs}, 전량 통과)를 통과했습니다.',
    'es': ' y supera los {benches} benchmarks en seis plataformas ({runs}, todos aprobados).',
    'fr': ' et réussit les {benches} benchmarks sur six plateformes ({runs}, tous réussis).',
    'de': ' und besteht alle {benches} Benchmarks auf sechs Plattformen ({runs}, alle bestanden).',
    'ru': ' и проходит все {benches} бенчмарк на шести платформах ({runs}, все пройдены).',
    'pt-br': ' e passa em todos os {benches} benchmarks em seis plataformas ({runs}, todos aprovados).',
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--benches', type=int, required=True)
    parser.add_argument('--runs', required=True, help='e.g. 966/966')
    args = parser.parse_args()

    for lang, lead in LEAD.items():
        path = ROOT / f'content/{lang}/home.html'
        text = path.read_text(encoding='utf-8')
        marker = '<a href="' + PREV + '">Xu 0.21.0</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.1</a> {lead}{tail}</p>\n'
        lines = text.splitlines(keepends=True)
        for index, line in enumerate(lines):
            if marker in line:
                lines[index] = paragraph
                break
        path.write_text(''.join(lines), encoding='utf-8')
        print(f'{lang}: updated')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
