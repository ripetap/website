#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.4 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-21-3'
BLOG = '/blog/xu-0-21-4'

LEAD = {
    'en': ('ships <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> with the universal <code>XUPACK02</code> installer packager and <code>xu setup</code> completions, shared <code>#app/updater</code> aligned to <code>xu-update</code> Contract v1, split <code>opt_sret_const_prop.xu</code> with <code>.sret</code> VRP/translation-validator fixes, simplified opt pipelines with ARM64 NEON and RSS trimming, hardened window/Vulkan/D3D12 teardown, and the <code>ripetap/*</code> / <code>nouoxu/*</code> repository split'),
    'zh': ('在 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> 中新增通用 <code>XUPACK02</code> 安装打包器与 <code>xu setup</code> 补全、对齐 <code>xu-update</code> Contract v1 的共享 <code>#app/updater</code>、拆分 <code>opt_sret_const_prop.xu</code> 并修复 <code>.sret</code> VRP/翻译验证器、精简优化管线并改进 ARM64 NEON 与 RSS、加固窗口与 Vulkan/D3D12 销毁流程，并完成 <code>ripetap/*</code> / <code>nouoxu/*</code> 仓库命名空间拆分'),
    'zh-tw': ('於 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> 新增通用 <code>XUPACK02</code> 安裝打包器與 <code>xu setup</code> 補全、對齊 <code>xu-update</code> Contract v1 的共用 <code>#app/updater</code>、拆分 <code>opt_sret_const_prop.xu</code> 與翻譯驗證修復、ARM64 NEON/RSS 改進、視窗與 Vulkan/D3D12 銷毀加固，並完成 <code>ripetap/*</code> / <code>nouoxu/*</code> 倉庫命名空間拆分'),
    'ja': ('は <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> で汎用 <code>XUPACK02</code> パッケージャと <code>xu setup</code> 補完、共有 <code>#app/updater</code>、<code>opt_sret_const_prop.xu</code> 分割・検証修正、ARM64 NEON/RSS 改善、ウィンドウ・Vulkan/D3D12 終了処理強化、<code>ripetap/*</code> / <code>nouoxu/*</code> リポジトリ分割を提供します'),
    'ko': ('은 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a>에서 범용 <code>XUPACK02</code> 패키저와 <code>xu setup</code> 자동 완성, 공유 <code>#app/updater</code>, <code>opt_sret_const_prop.xu</code> 분리 및 검증 수정, ARM64 NEON/RSS 개선, 창·Vulkan/D3D12 종료 안정화 및 <code>ripetap/*</code> / <code>nouoxu/*</code> 저장소 분리를 제공합니다'),
    'es': ('incorpora en <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> el empaquetador universal <code>XUPACK02</code> con completados para <code>xu setup</code>, <code>#app/updater</code> compartido, división de <code>opt_sret_const_prop.xu</code>, mejoras ARM64 NEON/RSS, cierre endurecido de ventanas/Vulkan/D3D12 y la separación <code>ripetap/*</code> / <code>nouoxu/*</code>'),
    'fr': ('apporte dans <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> l’empaqueteur universel <code>XUPACK02</code> avec complétions <code>xu setup</code>, <code>#app/updater</code> partagé, le découpage <code>opt_sret_const_prop.xu</code>, des gains ARM64 NEON/RSS, une fermeture durcie des fenêtres/Vulkan/D3D12 et la séparation <code>ripetap/*</code> / <code>nouoxu/*</code>'),
    'de': ('bringt in <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> den universellen <code>XUPACK02</code>-Packager mit <code>xu setup</code>-Vervollständigungen, geteiltes <code>#app/updater</code>, ausgelagertes <code>opt_sret_const_prop.xu</code>, ARM64-NEON-/RSS-Verbesserungen, gehärtetes Fenster-/Vulkan-/D3D12-Teardown und die Aufteilung <code>ripetap/*</code> / <code>nouoxu/*</code>'),
    'ru': ('внедряет в <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> универсальный упаковщик <code>XUPACK02</code> с автодополнением <code>xu setup</code>, общий <code>#app/updater</code>, вынесенный <code>opt_sret_const_prop.xu</code>, улучшения ARM64 NEON/RSS, безопасное завершение окон/Vulkan/D3D12 и разделение <code>ripetap/*</code> / <code>nouoxu/*</code>'),
    'pt-br': ('traz no <a href="https://github.com/ripetap/xu/releases/tag/v0.21.4">0.21.4</a> o empacotador universal <code>XUPACK02</code> com completamentos <code>xu setup</code>, <code>#app/updater</code> compartilhado, divisão de <code>opt_sret_const_prop.xu</code>, melhorias ARM64 NEON/RSS, encerramento robusto de janelas/Vulkan/D3D12 e a separação <code>ripetap/*</code> / <code>nouoxu/*</code>'),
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
        marker = '<a href="' + PREV + '">Xu 0.21.3</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.4</a> {lead}{tail}</p>\n'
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
