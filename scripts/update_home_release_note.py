#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.2 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-21-2'
BLOG = '/blog/xu-0-21-3'

LEAD = {
    'en': ('ships <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> eliminating all <code>&gt;2,000</code>-line compiler monoliths in <code>src/xu/</code> (<code>3 → 0</code>), adding <code>@noalloc</code>, universal <code>str(x)</code>/<code>"${x}"</code> interpolation, drop-safe <code>[]T.clear()</code>/<code>pop()</code>, <code>testing.SimClock</code>/<code>Tape</code>, incremental <code>xu test --cached</code>, zero-Clang <code>xu cbind --from-c</code>, Levenshtein CLI hints, and new loop/SLP/ARM64 optimizations alongside XuBox v0.3.2, xullm v0.2.0, Nexus v0.2.6, and vscode-xu v0.6.3'),
    'zh': ('在 <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> 中清零 <code>src/xu/</code> 全部超 2,000 行单文件（<code>3 → 0</code>），新增 <code>@noalloc</code>、统一 <code>str(x)</code>/<code>"${x}"</code> 插值、析构安全 <code>[]T.clear()</code>/<code>pop()</code>、<code>testing.SimClock</code>/<code>Tape</code>、增量 <code>xu test --cached</code>、零 Clang <code>xu cbind --from-c</code>、Levenshtein CLI 纠错提示及多项循环/SLP/ARM64 优化，并同步对齐 XuBox v0.3.2、xullm v0.2.0、Nexus v0.2.6 与 vscode-xu v0.6.3'),
    'zh-tw': ('於 <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> 清零 <code>src/xu/</code> 全部超 2,000 行單檔（<code>3 → 0</code>），新增 <code>@noalloc</code>、統一 <code>str(x)</code>/<code>"${x}"</code> 插值、<code>[]T.clear()</code>/<code>pop()</code>、<code>testing.SimClock</code>/<code>Tape</code>、零 Clang <code>xu cbind --from-c</code> 與多項最佳化，並對齊 XuBox v0.3.2、xullm v0.2.0 與 Nexus v0.2.6'),
    'ja': ('は <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> で <code>src/xu/</code> の 2,000 行超ファイルを全廃（<code>3 → 0</code>）し、<code>@noalloc</code>、<code>str(x)</code>/<code>"${x}"</code> 補間、<code>[]T.clear()</code>/<code>pop()</code>、<code>testing.SimClock</code>/<code>Tape</code>、Clang 不要の <code>xu cbind --from-c</code> と最適化を追加しました'),
    'ko': ('은 <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a>에서 <code>src/xu/</code>의 2,000줄 초과 파일을 제거(<code>3 → 0</code>)하고 <code>@noalloc</code>, <code>str(x)</code>/<code>"${x}"</code> 보간, <code>[]T.clear()</code>/<code>pop()</code>, <code>testing.SimClock</code>/<code>Tape</code>, Clang 없는 <code>xu cbind --from-c</code> 및 최적화를 추가했습니다'),
    'es': ('incorpora en <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> arquitectura modular sin monolitos en <code>src/xu/</code> (<code>3 → 0</code>), <code>@noalloc</code>, <code>str(x)</code>/<code>"${x}"</code>, <code>[]T.clear()</code>/<code>pop()</code>, <code>testing.SimClock</code>/<code>Tape</code>, <code>xu cbind --from-c</code> sin Clang y optimizaciones de bucles/SLP/ARM64'),
    'fr': ('apporte dans <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> une architecture sans monolithe dans <code>src/xu/</code> (<code>3 → 0</code>), <code>@noalloc</code>, <code>str(x)</code>/<code>"${x}"</code>, <code>[]T.clear()</code>/<code>pop()</code>, <code>testing.SimClock</code>/<code>Tape</code>, <code>xu cbind --from-c</code> sans Clang et des optimisations boucles/SLP/ARM64'),
    'de': ('bringt in <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> eine monolith-freie Architektur in <code>src/xu/</code> (<code>3 → 0</code>), <code>@noalloc</code>, <code>str(x)</code>/<code>"${x}"</code>, <code>[]T.clear()</code>/<code>pop()</code>, <code>testing.SimClock</code>/<code>Tape</code>, Clang-freies <code>xu cbind --from-c</code> sowie Loop-/SLP-/ARM64-Optimierungen'),
    'ru': ('внедряет в <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> модульную архитектуру без монолитов в <code>src/xu/</code> (<code>3 → 0</code>), <code>@noalloc</code>, <code>str(x)</code>/<code>"${x}"</code>, <code>[]T.clear()</code>/<code>pop()</code>, <code>testing.SimClock</code>/<code>Tape</code>, <code>xu cbind --from-c</code> без Clang и оптимизации циклов/SLP/ARM64'),
    'pt-br': ('traz no <a href="https://github.com/xu-language/xu/releases/tag/v0.21.3">0.21.3</a> arquitetura sem monólitos em <code>src/xu/</code> (<code>3 → 0</code>), <code>@noalloc</code>, <code>str(x)</code>/<code>"${x}"</code>, <code>[]T.clear()</code>/<code>pop()</code>, <code>testing.SimClock</code>/<code>Tape</code>, <code>xu cbind --from-c</code> sem Clang e otimizações de loops/SLP/ARM64'),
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
        marker = '<a href="' + PREV + '">Xu 0.21.2</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.3</a> {lead}{tail}</p>\n'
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
