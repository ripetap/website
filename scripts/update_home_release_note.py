#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.0 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-20-28'
BLOG = '/blog/xu-0-21-0'

LEAD = {
    'en': ('ships <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> with a per-M lock-free <code>mcache</code> (<code>12.1×</code> 4-worker box scaling), block-slack reuse (<code>-46.1%</code> append RSS), vectorized limited byte replace (<code>7.6×</code>), Map/borrow/unwind/Mach-O/Win64/headless-stdio fixes, GPU depth-stencil passes, and Android/iOS host backends'),
    'zh': ('在 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> 中落地 per-M 无锁 <code>mcache</code>（4 核分配 <code>12.1×</code>）、空闲尾空间复用（append RSS <code>-46.1%</code>）、向量化有限字节替换（<code>7.6×</code>）、Map/借用/展开/Mach-O/Win64/无头标准流修复、GPU 深度模板通道与 Android/iOS 宿主后端'),
    'zh-tw': ('於 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> 落地 per-M 無鎖 <code>mcache</code>（4 核分配 <code>12.1×</code>）、空閒尾空間複用（append RSS <code>-46.1%</code>）、向量化有限位元組替換（<code>7.6×</code>）、Map/借用/展開/Mach-O/Win64/無頭標準串流修復、GPU 深度模板通道與 Android/iOS 宿主後端'),
    'ja': ('は <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> で M ごとのロックフリー <code>mcache</code>（4 コア割り当て <code>12.1×</code>）、ブロック余白再利用（append RSS <code>-46.1%</code>）、ベクトル化制限付きバイト置換（<code>7.6×</code>）、Map/借用/巻き戻し/Mach-O/Win64/ヘッドレス stdio 修正、GPU 深度ステンシル、Android/iOS ホストバックエンドを提供します'),
    'ko': ('은 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a>에서 M별 락프리 <code>mcache</code>(4워커 할당 <code>12.1×</code>), 블록 여유 공간 재사용(append RSS <code>-46.1%</code>), 벡터화 제한 바이트 치환(<code>7.6×</code>), Map/대여/언와인드/Mach-O/Win64/헤드리스 stdio 수정, GPU 뎁스-스텐실 패스 및 Android/iOS 호스트 백엔드를 제공합니다'),
    'es': ('incorpora en <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> <code>mcache</code> sin bloqueos por M (<code>12.1×</code> en 4 hilos), reutilización de holgura de bloques (RSS <code>-46.1%</code>), reemplazo vectorizado de bytes (<code>7.6×</code>), correcciones de Map/préstamos/unwind/Mach-O/Win64/stdio, pases depth-stencil GPU y backends Android/iOS'),
    'fr': ('apporte dans <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> <code>mcache</code> sans verrou par M (<code>12.1×</code> sur 4 workers), réutilisation de la marge des blocs (RSS <code>-46.1%</code>), remplacement vectorisé d’octets (<code>7.6×</code>), correctifs Map/emprunts/unwind/Mach-O/Win64/stdio, passes depth-stencil GPU et backends Android/iOS'),
    'de': ('bringt in <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> sperrfreies per-M <code>mcache</code> (<code>12.1×</code> mit 4 Workern), Block-Slack-Wiederverwendung (RSS <code>-46.1%</code>), vektorisierter Byte-Ersatz (<code>7.6×</code>), Map-/Borrow-/Unwind-/Mach-O-/Win64-/stdio-Fixes, GPU-Depth-Stencil-Pässe und Android/iOS-Backends'),
    'ru': ('внедряет в <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> lock-free per-M <code>mcache</code> (<code>12.1×</code> на 4 потоках), повторное использование остатка блоков (RSS <code>-46.1%</code>), векторизованную замену байтов (<code>7.6×</code>), фиксы Map/заимствований/unwind/Mach-O/Win64/stdio, GPU depth-stencil проходы и бэкенды Android/iOS'),
    'pt-br': ('traz no <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.0">0.21.0</a> <code>mcache</code> sem trava por M (<code>12.1×</code> em 4 workers), reuso de folga de blocos (RSS <code>-46.1%</code>), substituição vetorizada de bytes (<code>7.6×</code>), correções de Map/empréstimos/unwind/Mach-O/Win64/stdio, passes depth-stencil GPU e backends Android/iOS'),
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
        marker = '<a href="' + PREV + '">Xu 0.20.28</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.0</a> {lead}{tail}</p>\n'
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
