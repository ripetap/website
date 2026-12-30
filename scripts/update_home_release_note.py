#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.7 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-21-4'
BLOG = '/blog/xu-0-21-7'

LEAD = {
    'en': ('ships <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a> (including <code>0.21.5</code>–<code>0.21.7</code>) with 3-phase <code>dss_caller_local_unread</code> DSE soundness fixes, 4×32 constant-pack SLP via <code>MI_VPACK128</code>, faster Linux/cross-platform front-end caching and lazy AST loading, on-demand <code>host_crypto_sw.xu</code> splitting with single-threaded DFE pruning, atomic <code>G_MT_ACTIVE</code> refcount hardening, and macOS <code>MADV_FREE_REUSABLE</code> medium-page release'),
    'zh': ('在 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a>（汇总 <code>0.21.5</code>–<code>0.21.7</code>）中修复三阶段 <code>dss_caller_local_unread</code> DSE 来源追踪、新增 <code>MI_VPACK128</code> 4×32 常量打包 SLP、加速 Linux 与跨平台前端缓存和惰性 AST 加载、拆分按需 <code>host_crypto_sw.xu</code> 并启用单线程 DFE 裁剪、将 <code>G_MT_ACTIVE</code> 升级为原子引用计数，并将 macOS 中等页回收切换至 <code>MADV_FREE_REUSABLE</code>'),
    'zh-tw': ('於 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a>（彙總 <code>0.21.5</code>–<code>0.21.7</code>）修復三階段 <code>dss_caller_local_unread</code> DSE 來源追蹤、新增 <code>MI_VPACK128</code> 4×32 常數打包 SLP、加速 Linux 與跨平台前端快取與惰性 AST 載入、拆分按需 <code>host_crypto_sw.xu</code> 與單執行緒 DFE 裁剪、升級 <code>G_MT_ACTIVE</code> 原子參考計數，並改採 macOS <code>MADV_FREE_REUSABLE</code>'),
    'ja': ('は <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a>（<code>0.21.5</code>–<code>0.21.7</code> を統合）で 3 段階 <code>dss_caller_local_unread</code> DSE 修正、<code>MI_VPACK128</code> 4×32 定数パック SLP、Linux／クロスプラットフォームのフロントエンドキャッシュ高速化、<code>host_crypto_sw.xu</code> 分離と単スレッド DFE 削減、<code>G_MT_ACTIVE</code> アトミック参照カウント化、macOS <code>MADV_FREE_REUSABLE</code> を提供します'),
    'ko': ('은 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a>(<code>0.21.5</code>–<code>0.21.7</code> 포함)에서 3단계 <code>dss_caller_local_unread</code> DSE 수정, <code>MI_VPACK128</code> 4×32 상수 팩 SLP, Linux/크로스 플랫폼 프런트엔드 캐시 가속, <code>host_crypto_sw.xu</code> 분리 및 단일 스레드 DFE 축소, <code>G_MT_ACTIVE</code> 원자적 참조 카운트 강화, macOS <code>MADV_FREE_REUSABLE</code>을 제공합니다'),
    'es': ('incorpora en <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a> (incluye <code>0.21.5</code>–<code>0.21.7</code>) correcciones DSE de 3 fases en <code>dss_caller_local_unread</code>, SLP de empaquetado constante 4×32 con <code>MI_VPACK128</code>, aceleración de caché frontend y AST perezoso en Linux/multiplataforma, división bajo demanda de <code>host_crypto_sw.xu</code> con poda DFE, contador atómico <code>G_MT_ACTIVE</code> y liberación <code>MADV_FREE_REUSABLE</code> en macOS'),
    'fr': ('apporte dans <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a> (incluant <code>0.21.5</code>–<code>0.21.7</code>) les correctifs DSE en 3 phases de <code>dss_caller_local_unread</code>, le SLP constant 4×32 via <code>MI_VPACK128</code>, l’accélération du cache frontend/AST paresseux sur Linux, la scission <code>host_crypto_sw.xu</code> avec élagage DFE, le compteur atomique <code>G_MT_ACTIVE</code> et <code>MADV_FREE_REUSABLE</code> sur macOS'),
    'de': ('bringt in <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a> (inkl. <code>0.21.5</code>–<code>0.21.7</code>) 3-Phasen-<code>dss_caller_local_unread</code>-DSE-Fixes, 4×32-Konstanten-Pack-SLP via <code>MI_VPACK128</code>, schnelleres Linux-/Frontend-Caching und Lazy-AST, die Auslagerung von <code>host_crypto_sw.xu</code> mit Single-Thread-DFE-Pruning, atomares <code>G_MT_ACTIVE</code>-Refcounting und macOS-<code>MADV_FREE_REUSABLE</code>'),
    'ru': ('внедряет в <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a> (включая <code>0.21.5</code>–<code>0.21.7</code>) 3-фазные исправления DSE в <code>dss_caller_local_unread</code>, константный 4×32 SLP через <code>MI_VPACK128</code>, ускорение кеша фронтенда и ленивого AST на Linux, выделение <code>host_crypto_sw.xu</code> с DFE-обрезкой, атомарный счётчик <code>G_MT_ACTIVE</code> и <code>MADV_FREE_REUSABLE</code> в macOS'),
    'pt-br': ('traz no <a href="https://github.com/ripetap/xu/releases/tag/v0.21.7">0.21.7</a> (incluindo <code>0.21.5</code>–<code>0.21.7</code>) correções DSE em 3 fases em <code>dss_caller_local_unread</code>, SLP constante 4×32 via <code>MI_VPACK128</code>, aceleração de cache frontend e AST preguiçoso no Linux, divisão de <code>host_crypto_sw.xu</code> com poda DFE, contagem atômica <code>G_MT_ACTIVE</code> e liberação <code>MADV_FREE_REUSABLE</code> no macOS'),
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
        marker = '<a href="' + PREV + '">Xu 0.21.4</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.7</a> {lead}{tail}</p>\n'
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
