#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.2 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-21-1'
BLOG = '/blog/xu-0-21-2'

LEAD = {
    'en': ('ships <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> with dual-worklist SCCP, M-local coroutine stack reclamation (<code>&gt;83%</code> under <code>XU_PROCS=4</code>), dead MIR local compaction, <code>--size</code> drop coalescing, Wasm disabled-SIMD checks, and ecosystem releases for <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>, Nexus v0.2.4, and XuBox v0.3.0 (Peak RSS down across all six platforms, up to <code>-3.76%</code> on <code>linux-x64</code>)'),
    'zh': ('在 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> 中落地双工作表 SCCP、M 本地空闲协程栈回收（<code>XU_PROCS=4</code> 稳定回收 <code>&gt;83%</code>）、MIR 死局部槽压缩、<code>--size</code> arena 析构合并与 Wasm 禁用 SIMD 编译期校验，并同步发布 <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>、Nexus v0.2.4 与 XuBox v0.3.0（六平台峰值 RSS 全面下降，<code>linux-x64 -3.76%</code>）'),
    'zh-tw': ('於 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> 落地雙工作表 SCCP、M 本地協程堆疊回收、MIR 死區域槽壓縮、<code>--size</code> 解構合併與 Wasm 禁用 SIMD 校驗，並同步發布 <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>、Nexus v0.2.4 與 XuBox v0.3.0'),
    'ja': ('は <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> で二重ワークリスト SCCP、M ローカルコルーチンスタック回収、MIR 死スロット圧縮、Wasm 無効 SIMD 検証を提供し、<a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>・Nexus v0.2.4・XuBox v0.3.0 を同時公開しました'),
    'ko': ('은 <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a>에서 이중 워크리스트 SCCP, M 로컬 코루틴 스택 회수, MIR 죽은 슬롯 압축 및 Wasm 비활성 SIMD 검사를 제공하며 <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>, Nexus v0.2.4, XuBox v0.3.0을 함께 출시했습니다'),
    'es': ('incorpora en <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> SCCP de doble lista, recuperación local de pilas de corrutinas, compactación de locales MIR y validación Wasm SIMD, junto con <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>, Nexus v0.2.4 y XuBox v0.3.0'),
    'fr': ('apporte dans <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> SCCP à double file, libération locale des piles de coroutines, compactage MIR et validation Wasm SIMD, avec <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>, Nexus v0.2.4 et XuBox v0.3.0'),
    'de': ('bringt in <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> Dual-Worklist-SCCP, M-lokale Coroutine-Stack-Freigabe, MIR-Slot-Kompaktierung und Wasm-SIMD-Prüfung samt <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>, Nexus v0.2.4 und XuBox v0.3.0'),
    'ru': ('внедряет в <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> двухсписочный SCCP, локальное освобождение стеков корутин, уплотнение слотов MIR и проверку Wasm SIMD вместе с <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>, Nexus v0.2.4 и XuBox v0.3.0'),
    'pt-br': ('traz no <a href="https://github.com/xulang-org/xu/releases/tag/v0.21.2">0.21.2</a> SCCP de fila dupla, liberação local de pilhas de corrotinas, compactação MIR e validação Wasm SIMD junto com <a href="https://github.com/xulang-org/xuos/releases/tag/v0.81.2">XUOS v0.81.2</a>, Nexus v0.2.4 e XuBox v0.3.0'),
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
        marker = '<a href="' + PREV + '">Xu 0.21.1</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.2</a> {lead}{tail}</p>\n'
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
