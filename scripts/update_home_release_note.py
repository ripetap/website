#!/usr/bin/env python3
"""Point the homepage release note at the Xu 0.21.12 release.

Run after importing the Actions benchmark run so the bench count matches
www/benchmarks.json.
"""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREV = '/blog/xu-0-21-7'
BLOG = '/blog/xu-0-21-12'

LEAD = {
    'en': ('ships <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a> (including <code>0.21.8</code>–<code>0.21.12</code>) with interleaved push coalescing, IEEE-754 finite <code>f64</code> folding, dynamic bounds coalescing, narrowed slice range propagation to GVN, nested x86_64 loop unrolling and aligned jump relaxation, ARM64 LSE dispatch, <code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code> hardening, Win32 Unicode FS/IME/DPI support, unified <code>#ui/widgets</code> <code>WindowControls</code>/<code>ModalCloseButton</code>, PE icon embedding with slim <code>xu-setup-stub</code>, and synced ecosystem releases (XUOS v0.83.1, Prompt v0.3.9, Forge v0.3.8, XuBox v0.3.7, Horizon v0.21.4, XUUI v0.2.1)'),
    'zh': ('在 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a>（汇总 <code>0.21.8</code>–<code>0.21.12</code>）中新增交错空初始化 <code>push</code> 合并、IEEE-754 有限 <code>f64</code> 常量折叠、动态边界合并、窄化切片值域传入 GVN、x86_64 嵌套循环展开与跳转松弛对齐保护、ARM64 LSE 分发、<code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code> 加固、Win32 Unicode/IME/DPI 支持、统一 <code>#ui/widgets</code> <code>WindowControls</code>/<code>ModalCloseButton</code>、精简 <code>xu-setup-stub</code> 与 PE 图标嵌入，并同步发布 XUOS v0.83.1、Prompt v0.3.9、Forge v0.3.8、XuBox v0.3.7、Horizon v0.21.4 与 XUUI v0.2.1'),
    'zh-tw': ('於 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a>（彙總 <code>0.21.8</code>–<code>0.21.12</code>）新增交錯空初始化 <code>push</code> 合併、IEEE-754 有限 <code>f64</code> 常數摺疊、動態邊界合併、窄化切片值域傳入 GVN、x86_64 巢狀迴圈展開與跳轉鬆弛對齊保護、ARM64 LSE 分發、<code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code> 加固、Win32 Unicode/IME/DPI 支援、統一 <code>#ui/widgets</code> <code>WindowControls</code>/<code>ModalCloseButton</code>、精簡 <code>xu-setup-stub</code> 與 PE 圖示嵌入，並同步發布 XUOS v0.83.1、Prompt v0.3.9、Forge v0.3.8、XuBox v0.3.7、Horizon v0.21.4 與 XUUI v0.2.1'),
    'ja': ('は <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a>（<code>0.21.8</code>–<code>0.21.12</code> を統合）で交差 <code>push</code> 統合、IEEE-754 有限 <code>f64</code> 畳み込み、動的境界統合、GVN へのスライス値域伝播、x86_64 ネストループ展開とアライメント保持、ARM64 LSE ディスパッチ、<code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code> 強化、Win32 Unicode/IME/DPI 対応、統一 <code>#ui/widgets</code> <code>WindowControls</code>/<code>ModalCloseButton</code>、<code>xu-setup-stub</code> と PE アイコン埋め込み、および XUOS v0.83.1・Prompt v0.3.9・Forge v0.3.8・XuBox v0.3.7・Horizon v0.21.4・XUUI v0.2.1 同期公開を提供します'),
    'ko': ('은 <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a>(<code>0.21.8</code>–<code>0.21.12</code> 포함)에서 교차 <code>push</code> 병합, IEEE-754 유한 <code>f64</code> 폴딩, 동적 경계 병합, GVN 슬라이스 범위 전파, x86_64 중첩 루프 언롤 및 정렬 유지, ARM64 LSE 디스패치, <code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code> 강화, Win32 Unicode/IME/DPI 지원, 통합 <code>#ui/widgets</code> <code>WindowControls</code>/<code>ModalCloseButton</code>, 슬림 <code>xu-setup-stub</code> 및 PE 아이콘 임베딩과 XUOS v0.83.1·Prompt v0.3.9·Forge v0.3.8·XuBox v0.3.7·Horizon v0.21.4·XUUI v0.2.1 동기 출시를 제공합니다'),
    'es': ('incorpora en <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a> (incluye <code>0.21.8</code>–<code>0.21.12</code>) fusión de <code>push</code> intercalados, plegado finito IEEE-754 <code>f64</code>, fusión de límites dinámicos, propagación de rangos de slice a GVN, desenrollado de bucles anidados y alineación x86_64, despacho ARM64 LSE, endurecimiento <code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code>, soporte Win32 Unicode/IME/DPI, <code>WindowControls</code>/<code>ModalCloseButton</code> en <code>#ui/widgets</code>, <code>xu-setup-stub</code> ligero e iconos PE, junto con XUOS v0.83.1, Prompt v0.3.9, Forge v0.3.8, XuBox v0.3.7, Horizon v0.21.4 y XUUI v0.2.1'),
    'fr': ('apporte dans <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a> (incluant <code>0.21.8</code>–<code>0.21.12</code>) la fusion des <code>push</code> entrelacés, le pliage fini IEEE-754 <code>f64</code>, la fusion de bornes dynamiques, la propagation de plages vers GVN, le déroulage de boucles imbriquées et l’alignement x86_64, le dispatch ARM64 LSE, le durcissement <code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code>, le support Win32 Unicode/IME/DPI, les contrôles <code>WindowControls</code>/<code>ModalCloseButton</code> dans <code>#ui/widgets</code>, <code>xu-setup-stub</code> allégé et les icônes PE, avec XUOS v0.83.1, Prompt v0.3.9, Forge v0.3.8, XuBox v0.3.7, Horizon v0.21.4 et XUUI v0.2.1'),
    'de': ('bringt in <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a> (inkl. <code>0.21.8</code>–<code>0.21.12</code>) verschachtelte <code>push</code>-Zusammenführung, endliches IEEE-754-<code>f64</code>-Folding, dynamisches Bounds-Coalescing, Slice-Bereichspropagation nach GVN, verschachteltes x86_64-Loop-Unrolling samt Alignment-Erhalt, ARM64-LSE-Dispatch, <code>kqueue</code>-<code>EV_ONESHOT</code>/<code>EV_CLEAR</code>-Härtung, Win32-Unicode/IME/DPI-Unterstützung, einheitliche <code>#ui/widgets</code>-<code>WindowControls</code>/<code>ModalCloseButton</code>, schlankes <code>xu-setup-stub</code> und PE-Icon-Einbettung sowie XUOS v0.83.1, Prompt v0.3.9, Forge v0.3.8, XuBox v0.3.7, Horizon v0.21.4 und XUUI v0.2.1'),
    'ru': ('внедряет в <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a> (включая <code>0.21.8</code>–<code>0.21.12</code>) слияние чередующихся <code>push</code>, конечную свёртку IEEE-754 <code>f64</code>, объединение динамических границ, передачу диапазонов срезов в GVN, развёртку вложенных циклов и выравнивание в x86_64, диспетчеризацию ARM64 LSE, усиление <code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code>, поддержку Win32 Unicode/IME/DPI, единые <code>WindowControls</code>/<code>ModalCloseButton</code> в <code>#ui/widgets</code>, компактный <code>xu-setup-stub</code> и встраивание PE-иконок, а также релизы XUOS v0.83.1, Prompt v0.3.9, Forge v0.3.8, XuBox v0.3.7, Horizon v0.21.4 и XUUI v0.2.1'),
    'pt-br': ('traz no <a href="https://github.com/ripetap/xu/releases/tag/v0.21.12">0.21.12</a> (incluindo <code>0.21.8</code>–<code>0.21.12</code>) fusão de <code>push</code> intercalados, dobramento finito IEEE-754 <code>f64</code>, fusão de limites dinâmicos, propagação de faixas de slice para GVN, desenrolamento de loops aninhados e alinhamento em x86_64, despacho ARM64 LSE, endurecimento de <code>kqueue</code> <code>EV_ONESHOT</code>/<code>EV_CLEAR</code>, suporte Win32 Unicode/IME/DPI, <code>WindowControls</code>/<code>ModalCloseButton</code> em <code>#ui/widgets</code>, <code>xu-setup-stub</code> enxuto e ícones PE, junto com XUOS v0.83.1, Prompt v0.3.9, Forge v0.3.8, XuBox v0.3.7, Horizon v0.21.4 e XUUI v0.2.1'),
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
        marker = '<a href="' + PREV + '">Xu 0.21.7</a>'
        if marker not in text:
            print(f'{lang}: previous release paragraph not found; skipped')
            continue
        tail = TAIL[lang].format(benches=args.benches, runs=args.runs)
        paragraph = f'      <p><a href="{BLOG}">Xu 0.21.12</a> {lead}{tail}</p>\n'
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
