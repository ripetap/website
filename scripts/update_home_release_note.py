#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.13 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-21-12'
BLOG = '/blog/xu-0-21-13'

LEAD = {
    'en': ('ships <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a> with a leaner Windows startup (<code>-41.3%</code> x64 / <code>-36.8%</code> ARM64), x86_64 stack-base SIB rematerialization and folding, general MIR bit-mask folding, correlated-branch bounds coalescing, VRP widening and slice-descriptor fixes, plus SemVer 2.0.0 shared-assets deduplication and Windows admin-prefix detection in <code>xu setup</code>'),
    'zh': ('发布 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a>，实现 Windows 启动体积大幅瘦身（x64 <code>-41.3%</code> / ARM64 <code>-36.8%</code>）、x86_64 栈基址 SIB 重物化与折叠、通用 MIR 位掩码折叠、相关分支边界合并、VRP 拓宽与切片描述符修复，并在 <code>xu setup</code> 引入 SemVer 2.0.0 共享资源去重与 Windows 管理员目录检测'),
    'zh-tw': ('發布 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a>，實現 Windows 啟動體積大幅瘦身（x64 <code>-41.3%</code> / ARM64 <code>-36.8%</code>）、x86_64 堆疊基址 SIB 重物化與摺疊、通用 MIR 位元遮罩摺疊、相關分支邊界合併、VRP 拓寬與切片描述符修復，並在 <code>xu setup</code> 引入 SemVer 2.0.0 共享資源去重與 Windows 管理員目錄偵測'),
    'ja': ('<a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a> では Windows <code>startup</code> バイナリサイズ削減（x64 <code>-41.3%</code> / ARM64 <code>-36.8%</code>）、x86_64 スタックベース SIB 再実体化と畳み込み、汎用 MIR ビットマスク畳み込み、相関分岐境界統合、VRP 拡張・スライス記述子修正、および <code>xu setup</code> の SemVer 2.0.0 共有アセット重複排除と Windows 管理者ディレクトリ検出を追加し'),
    'ko': ('<a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a>에서 Windows <code>startup</code> 크기 축소(x64 <code>-41.3%</code> / ARM64 <code>-36.8%</code>), x86_64 스택 기반 SIB 재구체화·폴딩, 일반 MIR 비트마스크 폴딩, 상관 분기 경계 병합, VRP 확장·슬라이스 디스크립터 수정, <code>xu setup</code> SemVer 2.0.0 공유 에셋 중복 제거 및 Windows 관리자 경로 감지를 제공하며'),
    'es': ('lanza <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a> con arranque de Windows más ligero (<code>-41.3%</code> x64 / <code>-36.8%</code> ARM64), rematerialización y plegado SIB x86_64, plegado general de máscaras de bits MIR, fusión de límites correlacionados, ampliación VRP, correcciones slice-VRP y deduplicación SemVer 2.0.0 de recursos compartidos con detección de administrador en <code>xu setup</code>'),
    'fr': ('publie <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a> avec un démarrage Windows allégé (<code>-41.3%</code> x64 / <code>-36.8%</code> ARM64), rematérialisation et pliage SIB x86_64, pliage binaire MIR général, fusion de bornes corrélées, élargissement VRP, correctifs slice-VRP et déduplication SemVer 2.0.0 des ressources partagées avec détection administrateur Windows dans <code>xu setup</code>'),
    'de': ('bringt in <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a> einen schlankeren Windows-Start (<code>-41.3%</code> x64 / <code>-36.8%</code> ARM64), x86_64-Stack-Base-SIB-Rematerialisierung/-Folding, allgemeines MIR-Bitmasken-Folding, korreliertes Bounds-Coalescing, VRP-Widening, Slice-VRP-Fixes sowie SemVer-2.0.0-Shared-Assets-Deduplizierung und Windows-Admin-Pfaderkennung in <code>xu setup</code>'),
    'ru': ('выпускает <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a> с компактным запуском Windows (<code>-41.3%</code> x64 / <code>-36.8%</code> ARM64), рематериализацией и свёрткой SIB от базы стека x86_64, общей свёрткой битовых масок MIR, объединением коррелированных границ, расширением VRP, исправлениями slice-VRP и дедупликацией общих ресурсов SemVer 2.0.0 с определением каталогов администратора Windows в <code>xu setup</code>'),
    'pt-br': ('lança <a href="https://github.com/ripetap/xu/releases/tag/v0.21.13">0.21.13</a> com inicialização Windows mais leve (<code>-41.3%</code> x64 / <code>-36.8%</code> ARM64), rematerialização e dobramento SIB x86_64, dobramento geral de máscaras de bits MIR, fusão de limites correlacionados, ampliação VRP, correções slice-VRP e deduplicação SemVer 2.0.0 de ativos compartilhados com detecção de administrador Windows em <code>xu setup</code>'),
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
        marker = '<a href="' + PREV + '">Xu 0.21.12</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.13</a> {lead}{tail}</p>\n'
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
