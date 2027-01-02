#!/usr/bin/env python3
"""Shared direct-download hub generator for xulang.org and all ecosystem subsites."""
from __future__ import annotations

from html import escape
import json
import os
from pathlib import Path
import urllib.error
import urllib.request

_SVG_DOWNLOAD = (
    '<svg class="xu-dl-ico" width="16" height="16" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 20h14"/></svg>'
)

_SVG_APPLE = (
    '<svg class="xu-dl-os-ico" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M16.36 12.7c.02 2.25 1.98 3 2 3.01-.02.05-.31 1.08-1.03 2.13-.62.9-1.27 1.81-2.29 1.83-.99.02-1.32-.59-2.46-.59-1.14 0-1.5.57-2.44.61-.98.04-1.73-.98-2.36-1.88-1.28-1.85-2.26-5.23-.95-7.51.65-1.14 1.82-1.86 3.09-1.88.96-.02 1.87.65 2.46.65.58 0 1.69-.8 2.84-.68.48.02 1.84.2 2.71 1.48-.07.04-1.62.95-1.57 2.83zm-1.86-5.58c.52-.63.87-1.51.78-2.39-.75.03-1.66.5-2.2 1.13-.48.56-.9 1.46-.79 2.32.84.06 1.69-.43 2.21-1.06z"/></svg>'
)

_SVG_WINDOWS = (
    '<svg class="xu-dl-os-ico" width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M3 5.5 10.6 4.4v7.1H3V5.5zm8.7-1.25L21 3v8.5h-9.3V4.25zM3 12.6h7.6v7.05L3 18.55V12.6zm8.7 0H21V21l-9.3-1.25V12.6z"/></svg>'
)

_SVG_LINUX = (
    '<svg class="xu-dl-os-ico" width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 20h8"/><path d="m7 9 3 2.5L7 14"/><path d="M12.5 14H16"/></svg>'
)

_SVG_CHIP = (
    '<svg class="xu-dl-os-ico" width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="0.5"/>'
    '<path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/></svg>'
)

_SVG_COPY = (
    '<svg class="xu-copy-ico" width="14" height="14" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>'
)

_SVG_EXTERNAL = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg>'
)

_SVG_SUMS = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>'
)

_OS_ICONS = {
    'macos': _SVG_APPLE,
    'windows': _SVG_WINDOWS,
    'linux': _SVG_LINUX,
    'x64': _SVG_LINUX,
    'arm64': _SVG_CHIP,
    'embedded': _SVG_CHIP,
}


def _loc(val: object, lang: str) -> str:
    if isinstance(val, dict):
        if lang in val:
            return str(val[lang])
        if lang == 'zh-tw' and 'zh' in val:
            return str(val['zh'])
        return str(val.get('en', ''))
    return str(val or '')


def _format_size(num_bytes: int | float | None) -> str:
    if not num_bytes or num_bytes <= 0:
        return ''
    n = float(num_bytes)
    if n < 1024 * 1024:
        return f'{max(1, round(n / 1024))} KB'
    return f'{n / (1024 * 1024):.1f} MB'


def _repo_slug(repo_url: str) -> str:
    clean = repo_url.rstrip('/')
    if 'github.com/' in clean:
        return clean.split('github.com/', 1)[1]
    return clean


def _desktop_app_spec(
    *,
    cap_name: str,
    low_name: str,
    deb_pkg: str,
    rpm_pkg: str,
    store_tip: bool = False,
    extra_groups: list[dict] | None = None,
    cli: list[dict] | None = None,
    sums_name: str = 'SHA256SUMS.txt',
) -> dict:
    extras: list[dict] = [
        {
            'label': {'en': 'Linux RISC-V 64', 'zh': 'Linux RISC-V 64'},
            'items': [
                {'file': f'{deb_pkg}_{{v}}_riscv64.deb', 'label': '.deb'},
                {'file': f'{rpm_pkg}-{{v}}-1.riscv64.rpm', 'label': '.rpm'},
                {'file': f'{cap_name}-{{v}}-linux-riscv64-setup', 'label': 'Setup'},
                {'file': f'{low_name}-{{v}}-linux-riscv64.tar.gz', 'label': '.tar.gz'},
            ],
        },
        {
            'label': {'en': 'Linux LoongArch64', 'zh': 'Linux 龙芯 LoongArch64'},
            'items': [
                {'file': f'{deb_pkg}_{{v}}_loong64.deb', 'label': '.deb'},
                {'file': f'{rpm_pkg}-{{v}}-1.loongarch64.rpm', 'label': '.rpm'},
                {'file': f'{cap_name}-{{v}}-linux-loongarch64-setup', 'label': 'Setup'},
                {'file': f'{low_name}-{{v}}-linux-loongarch64.tar.gz', 'label': '.tar.gz'},
            ],
        },
        {
            'label': {'en': 'XUOS (Ring-3 .xex)', 'zh': 'XUOS（Ring-3 .xex）'},
            'items': [
                {'file': f'{low_name}-{{v}}-xuos-x64.tar.gz', 'label': 'x64 (.tar.gz)'},
                {'file': f'{low_name}-{{v}}-xuos-arm64.tar.gz', 'label': 'ARM64 (.tar.gz)'},
            ],
        },
    ]
    if extra_groups:
        extras.extend(extra_groups)

    default_cli = [
        {'label': {'en': 'Homebrew (macOS App)', 'zh': 'Homebrew（macOS 桌面应用）'}, 'cmd': f'brew install --cask nouoxu/tap/{low_name}'},
    ]
    if store_tip:
        default_cli.append({'label': {'en': 'Xu App Store CLI', 'zh': '锐派商店命令行'}, 'cmd': f'assets store install {low_name}'})

    return {
        'kind': 'desktop',
        'sums': sums_name,
        'store_tip': store_tip,
        'cards': [
            {
                'os': 'macos',
                'title': 'macOS',
                'note': {'en': 'Signed .app · Drag from .dmg or run .pkg', 'zh': '已签名应用 · 打开 .dmg 拖入或双击 .pkg'},
                'arches': [
                    {
                        'target': 'macos-arm64',
                        'label': {'en': 'Apple Silicon (M1–M4)', 'zh': 'Apple Silicon (M1–M4)'},
                        'items': [
                            {'file': f'{cap_name}-{{v}}-macos-arm64.dmg', 'label': '.dmg', 'primary': True},
                            {'file': f'{cap_name}-{{v}}-macos-arm64.pkg', 'label': '.pkg'},
                            {'file': f'{low_name}-{{v}}-macos-arm64-app.tar.gz', 'label': {'en': 'App bundle', 'zh': 'App 压缩包'}},
                        ],
                    },
                    {
                        'target': 'macos-x64',
                        'label': {'en': 'Intel (x86_64)', 'zh': 'Intel (x86_64)'},
                        'items': [
                            {'file': f'{cap_name}-{{v}}-macos-x64.dmg', 'label': '.dmg', 'primary': True},
                            {'file': f'{cap_name}-{{v}}-macos-x64.pkg', 'label': '.pkg'},
                            {'file': f'{low_name}-{{v}}-macos-x64-app.tar.gz', 'label': {'en': 'App bundle', 'zh': 'App 压缩包'}},
                        ],
                    },
                ],
            },
            {
                'os': 'windows',
                'title': 'Windows',
                'note': {'en': 'Per-user setup wizard · No admin required', 'zh': '双击向导安装 · 默认免管理员权限'},
                'arches': [
                    {
                        'target': 'windows-x64',
                        'label': {'en': '64-bit (x64)', 'zh': '64 位 (x64)'},
                        'items': [
                            {'file': f'{cap_name}-{{v}}-windows-x64-setup.exe', 'label': {'en': 'Setup (.exe)', 'zh': '安装向导 (.exe)'}, 'primary': True},
                            {'file': f'{low_name}-{{v}}-windows-x64.zip', 'label': {'en': 'Portable (.zip)', 'zh': '便携版 (.zip)'}},
                        ],
                    },
                    {
                        'target': 'windows-arm64',
                        'label': {'en': 'ARM64', 'zh': 'ARM64'},
                        'items': [
                            {'file': f'{cap_name}-{{v}}-windows-arm64-setup.exe', 'label': {'en': 'Setup (.exe)', 'zh': '安装向导 (.exe)'}, 'primary': True},
                            {'file': f'{low_name}-{{v}}-windows-arm64.zip', 'label': {'en': 'Portable (.zip)', 'zh': '便携版 (.zip)'}},
                        ],
                    },
                ],
            },
            {
                'os': 'linux',
                'title': 'Linux',
                'note': {'en': '.deb for Ubuntu/Debian · .rpm for Fedora/RHEL', 'zh': 'Ubuntu/Debian 选 .deb · Fedora/RHEL 选 .rpm'},
                'arches': [
                    {
                        'target': 'linux-x64',
                        'label': {'en': 'x86_64 (amd64)', 'zh': 'x86_64 (amd64)'},
                        'items': [
                            {'file': f'{deb_pkg}_{{v}}_amd64.deb', 'label': '.deb', 'primary': True},
                            {'file': f'{rpm_pkg}-{{v}}-1.x86_64.rpm', 'label': '.rpm'},
                            {'file': f'{cap_name}-{{v}}-linux-x64-setup', 'label': 'Setup'},
                            {'file': f'{low_name}-{{v}}-linux-x64.tar.gz', 'label': '.tar.gz'},
                        ],
                    },
                    {
                        'target': 'linux-arm64',
                        'label': {'en': 'ARM64 (aarch64)', 'zh': 'ARM64 (aarch64)'},
                        'items': [
                            {'file': f'{deb_pkg}_{{v}}_arm64.deb', 'label': '.deb', 'primary': True},
                            {'file': f'{rpm_pkg}-{{v}}-1.aarch64.rpm', 'label': '.rpm'},
                            {'file': f'{cap_name}-{{v}}-linux-arm64-setup', 'label': 'Setup'},
                            {'file': f'{low_name}-{{v}}-linux-arm64.tar.gz', 'label': '.tar.gz'},
                        ],
                    },
                ],
            },
        ],
        'extras': extras,
        'cli': cli if cli is not None else default_cli,
    }


PRODUCT_DOWNLOADS: dict[str, dict] = {
    'assets': _desktop_app_spec(
        cap_name='Assets',
        low_name='assets',
        deb_pkg='xu-assets',
        rpm_pkg='xu-assets',
        store_tip=False,
        extra_groups=[
            {
                'label': {'en': 'Shared Resource Pack Only', 'zh': '纯共享资源包（CI / 离线）'},
                'items': [
                    {'file': 'assets-{v}.tar.gz', 'label': '.tar.gz'},
                    {'file': 'assets-{v}.tar.zst', 'label': '.tar.zst'},
                ],
            },
        ],
        cli=[
            {'label': {'en': 'Homebrew (macOS App)', 'zh': 'Homebrew（macOS 商店）'}, 'cmd': 'brew install --cask nouoxu/tap/assets'},
            {'label': {'en': 'Refresh & install apps', 'zh': '刷新列表并安装应用'}, 'cmd': 'assets store refresh && assets store install folio'},
        ],
    ),
    'folio': _desktop_app_spec(
        cap_name='Folio',
        low_name='folio',
        deb_pkg='folio',
        rpm_pkg='folio',
        store_tip=True,
    ),
    'forge': _desktop_app_spec(
        cap_name='Forge',
        low_name='forge',
        deb_pkg='forge',
        rpm_pkg='forge',
        store_tip=True,
    ),
    'horizon': _desktop_app_spec(
        cap_name='Horizon',
        low_name='horizon',
        deb_pkg='horizon',
        rpm_pkg='horizon',
        store_tip=True,
    ),
    'prompt': _desktop_app_spec(
        cap_name='Prompt',
        low_name='prompt',
        deb_pkg='prompt',
        rpm_pkg='prompt',
        store_tip=True,
        extra_groups=[
            {
                'label': {'en': 'Standalone Binaries (prompt / xush)', 'zh': '单文件直跑二进制（prompt / xush）'},
                'items': [
                    {'file': 'prompt-macos-arm64', 'label': 'prompt macOS ARM64'},
                    {'file': 'xush-macos-arm64', 'label': 'xush macOS ARM64'},
                    {'file': 'prompt-linux-x64', 'label': 'prompt Linux x64'},
                    {'file': 'xush-linux-x64', 'label': 'xush Linux x64'},
                    {'file': 'prompt-windows-x64.exe', 'label': 'prompt Win x64'},
                    {'file': 'xush-windows-x64.exe', 'label': 'xush Win x64'},
                ],
            },
        ],
    ),
    'xubox': {
        'kind': 'desktop',
        'sums': 'SHA256SUMS.txt',
        'store_tip': False,
        'cards': [
            {
                'os': 'macos',
                'title': 'macOS',
                'note': {'en': 'Built-in HVF micro-VMM · No QEMU required', 'zh': '内置 HVF 微虚拟机 · 免装 QEMU'},
                'arches': [
                    {
                        'target': 'macos-arm64',
                        'label': {'en': 'Apple Silicon (M1–M4)', 'zh': 'Apple Silicon (M1–M4)'},
                        'items': [
                            {'file': 'XuBox-{v}-macos-arm64.dmg', 'label': '.dmg', 'primary': True},
                            {'file': 'XuBox-{v}-macos-arm64.pkg', 'label': '.pkg'},
                            {'file': 'XuBox-{v}-macos-arm64-app.tar.gz', 'label': {'en': 'App bundle', 'zh': 'App 压缩包'}},
                            {'file': 'xubox-{v}-macos-arm64.tar.gz', 'label': 'CLI'},
                        ],
                    },
                    {
                        'target': 'macos-x64',
                        'label': {'en': 'Intel (x86_64)', 'zh': 'Intel (x86_64)'},
                        'items': [
                            {'file': 'XuBox-{v}-macos-x64.dmg', 'label': '.dmg', 'primary': True},
                            {'file': 'XuBox-{v}-macos-x64.pkg', 'label': '.pkg'},
                            {'file': 'XuBox-{v}-macos-x64-app.tar.gz', 'label': {'en': 'App bundle', 'zh': 'App 压缩包'}},
                            {'file': 'xubox-{v}-macos-x64.tar.gz', 'label': 'CLI'},
                        ],
                    },
                ],
            },
            {
                'os': 'windows',
                'title': 'Windows',
                'note': {'en': 'Built-in WHPX micro-VMM · No WSL required', 'zh': '内置 WHPX 微虚拟机 · 免装 WSL'},
                'arches': [
                    {
                        'target': 'windows-x64',
                        'label': {'en': '64-bit (x64)', 'zh': '64 位 (x64)'},
                        'items': [
                            {'file': 'XuBox-{v}-windows-x64-setup.exe', 'label': {'en': 'Setup (.exe)', 'zh': '安装向导 (.exe)'}, 'primary': True},
                            {'file': 'XuBox-{v}-windows-x64-desktop.zip', 'label': {'en': 'Desktop (.zip)', 'zh': '桌面便携版'}},
                            {'file': 'xubox-{v}-windows-x64.zip', 'label': 'CLI'},
                        ],
                    },
                    {
                        'target': 'windows-arm64',
                        'label': {'en': 'ARM64', 'zh': 'ARM64'},
                        'items': [
                            {'file': 'XuBox-{v}-windows-arm64-setup.exe', 'label': {'en': 'Setup (.exe)', 'zh': '安装向导 (.exe)'}, 'primary': True},
                            {'file': 'XuBox-{v}-windows-arm64-desktop.zip', 'label': {'en': 'Desktop (.zip)', 'zh': '桌面便携版'}},
                            {'file': 'xubox-{v}-windows-arm64.zip', 'label': 'CLI'},
                        ],
                    },
                ],
            },
            {
                'os': 'linux',
                'title': 'Linux',
                'note': {'en': 'Native namespaces & cgroups v2 · Desktop + CLI', 'zh': '原生命名空间与 cgroups v2 · 含桌面端与 CLI'},
                'arches': [
                    {
                        'target': 'linux-x64',
                        'label': {'en': 'x86_64 (amd64)', 'zh': 'x86_64 (amd64)'},
                        'items': [
                            {'file': 'xubox_{v}_amd64.deb', 'label': '.deb', 'primary': True},
                            {'file': 'xubox-{v}-1.x86_64.rpm', 'label': '.rpm'},
                            {'file': 'XuBox-{v}-linux-x64-setup', 'label': 'Setup'},
                            {'file': 'XuBox-{v}-linux-x64-desktop.tar.gz', 'label': {'en': 'Desktop', 'zh': '桌面包'}},
                            {'file': 'xubox-{v}-linux-x64.tar.gz', 'label': 'CLI'},
                        ],
                    },
                    {
                        'target': 'linux-arm64',
                        'label': {'en': 'ARM64 (aarch64)', 'zh': 'ARM64 (aarch64)'},
                        'items': [
                            {'file': 'xubox_{v}_arm64.deb', 'label': '.deb', 'primary': True},
                            {'file': 'xubox-{v}-1.aarch64.rpm', 'label': '.rpm'},
                            {'file': 'XuBox-{v}-linux-arm64-setup', 'label': 'Setup'},
                            {'file': 'XuBox-{v}-linux-arm64-desktop.tar.gz', 'label': {'en': 'Desktop', 'zh': '桌面包'}},
                            {'file': 'xubox-{v}-linux-arm64.tar.gz', 'label': 'CLI'},
                        ],
                    },
                ],
            },
        ],
        'extras': [
            {
                'label': {'en': 'Linux RISC-V 64 (CLI)', 'zh': 'Linux RISC-V 64（CLI）'},
                'items': [
                    {'file': 'xubox_{v}_riscv64.deb', 'label': '.deb'},
                    {'file': 'xubox-{v}-1.riscv64.rpm', 'label': '.rpm'},
                    {'file': 'XuBox-{v}-linux-riscv64-setup', 'label': 'Setup'},
                    {'file': 'xubox-{v}-linux-riscv64.tar.gz', 'label': '.tar.gz'},
                ],
            },
            {
                'label': {'en': 'Linux LoongArch64 (CLI)', 'zh': 'Linux 龙芯 LoongArch64（CLI）'},
                'items': [
                    {'file': 'xubox_{v}_loong64.deb', 'label': '.deb'},
                    {'file': 'xubox-{v}-1.loongarch64.rpm', 'label': '.rpm'},
                    {'file': 'XuBox-{v}-linux-loongarch64-setup', 'label': 'Setup'},
                    {'file': 'xubox-{v}-linux-loongarch64.tar.gz', 'label': '.tar.gz'},
                ],
            },
        ],
        'cli': [
            {'label': {'en': 'Homebrew (macOS Desktop)', 'zh': 'Homebrew（macOS 桌面端）'}, 'cmd': 'brew install --cask nouoxu/tap/xubox'},
            {'label': {'en': 'Homebrew (CLI only)', 'zh': 'Homebrew（仅 CLI）'}, 'cmd': 'brew install nouoxu/tap/xubox'},
        ],
    },
    'os': {
        'kind': 'os',
        'sums': 'SHA256SUMS',
        'store_tip': False,
        'cards': [
            {
                'os': 'x64',
                'title': 'x86_64 (PC / QEMU)',
                'note': {'en': 'Bootable live ISO & graphical disk installer', 'zh': '可启动 ISO 镜像与图形磁盘安装向导'},
                'arches': [
                    {
                        'target': 'x64-iso',
                        'label': {'en': 'Standard PC / VM', 'zh': '标准 PC / 虚拟机'},
                        'items': [
                            {'file': 'xuos-v{v}-x86_64.iso', 'label': {'en': 'Bootable ISO', 'zh': '可启动 ISO'}, 'primary': True},
                            {'file': 'xuos-v{v}-x86_64-qemu.tar.gz', 'label': 'QEMU (.tar.gz)'},
                        ],
                    },
                ],
            },
            {
                'os': 'arm64',
                'title': 'ARM64 (SBC / VM)',
                'note': {'en': 'For Apple Silicon VMs & 64-bit ARM boards', 'zh': '适用于 Apple Silicon 虚拟机与 64 位 ARM 开发板'},
                'arches': [
                    {
                        'target': 'arm64-iso',
                        'label': {'en': 'AArch64 UEFI', 'zh': 'AArch64 UEFI'},
                        'items': [
                            {'file': 'xuos-v{v}-arm64.iso', 'label': {'en': 'Bootable ISO', 'zh': '可启动 ISO'}, 'primary': True},
                            {'file': 'xuos-v{v}-arm64-qemu.tar.gz', 'label': 'QEMU (.tar.gz)'},
                        ],
                    },
                ],
            },
            {
                'os': 'embedded',
                'title': {'en': 'Embedded Targets', 'zh': '嵌入式目标'},
                'note': {'en': 'RV32IMAC, Cortex-M4 & ESP32-P4 images', 'zh': 'RV32IMAC、Cortex-M4 与 ESP32-P4 镜像包'},
                'arches': [
                    {
                        'target': 'embedded',
                        'label': {'en': '32-bit MCU / QEMU', 'zh': '32 位 MCU / QEMU'},
                        'items': [
                            {'file': 'xuos-v{v}-embedded-qemu.tar.gz', 'label': {'en': 'Embedded Pack', 'zh': '嵌入式镜像包'}, 'primary': True},
                        ],
                    },
                ],
            },
        ],
        'extras': [
            {
                'label': {'en': 'OTA Manifests', 'zh': 'OTA 更新清单'},
                'items': [
                    {'file': 'OTA_MANIFEST-x86_64.xun', 'label': 'x86_64'},
                    {'file': 'OTA_MANIFEST-arm64.xun', 'label': 'ARM64'},
                    {'file': 'OTA_MANIFEST-embedded.xun', 'label': 'Embedded'},
                ],
            },
        ],
        'cli': [],
    },
    'xum': {
        'kind': 'cli',
        'sums': 'SHA256SUMS',
        'store_tip': False,
        'cards': [
            {
                'os': 'macos',
                'title': 'macOS',
                'note': {'en': 'Single native binary · No FFmpeg required', 'zh': '单文件原生二进制 · 免装 FFmpeg'},
                'arches': [
                    {
                        'target': 'macos-arm64',
                        'label': {'en': 'Apple Silicon (M1–M4)', 'zh': 'Apple Silicon (M1–M4)'},
                        'items': [{'file': 'xum-v{v}-macos-arm64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                    {
                        'target': 'macos-x64',
                        'label': {'en': 'Intel (x86_64)', 'zh': 'Intel (x86_64)'},
                        'items': [{'file': 'xum-v{v}-macos-x64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                ],
            },
            {
                'os': 'windows',
                'title': 'Windows',
                'note': {'en': 'Standalone archive for Windows 10/11', 'zh': 'Windows 10/11 独立压缩包'},
                'arches': [
                    {
                        'target': 'windows-x64',
                        'label': {'en': '64-bit (x64)', 'zh': '64 位 (x64)'},
                        'items': [{'file': 'xum-v{v}-windows-x64.zip', 'label': '.zip', 'primary': True}],
                    },
                ],
            },
            {
                'os': 'linux',
                'title': 'Linux',
                'note': {'en': 'Prebuilt static archive for x64 & ARM64', 'zh': '预编译 x64 与 ARM64 归档包'},
                'arches': [
                    {
                        'target': 'linux-x64',
                        'label': {'en': 'x86_64', 'zh': 'x86_64'},
                        'items': [{'file': 'xum-v{v}-linux-x64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                    {
                        'target': 'linux-arm64',
                        'label': {'en': 'ARM64 (aarch64)', 'zh': 'ARM64 (aarch64)'},
                        'items': [{'file': 'xum-v{v}-linux-arm64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                ],
            },
        ],
        'extras': [],
        'cli': [
            {'label': {'en': 'Homebrew (macOS / Linux)', 'zh': 'Homebrew（macOS / Linux）'}, 'cmd': 'brew install nouoxu/tap/xum'},
            {'label': {'en': 'Shell (macOS / Linux)', 'zh': 'Shell 一键安装'}, 'cmd': 'curl -fsSL https://github.com/nouoxu/xum/releases/latest/download/install.sh | sh'},
            {'label': {'en': 'PowerShell (Windows)', 'zh': 'PowerShell（Windows）'}, 'cmd': 'irm https://github.com/nouoxu/xum/releases/latest/download/install.ps1 | iex'},
        ],
    },
    'xullm': {
        'kind': 'cli',
        'sums': 'SHA256SUMS.txt',
        'store_tip': False,
        'cards': [
            {
                'os': 'macos',
                'title': 'macOS',
                'note': {'en': 'Apple Silicon with Metal GPU offload', 'zh': '支持 Apple Silicon Metal GPU 加速'},
                'arches': [
                    {
                        'target': 'macos-arm64',
                        'label': {'en': 'Apple Silicon (M1–M4)', 'zh': 'Apple Silicon (M1–M4)'},
                        'items': [{'file': 'xullm-{v}-macos-arm64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                ],
            },
            {
                'os': 'windows',
                'title': 'Windows',
                'note': {'en': 'Single executable archive · Zero Python', 'zh': '单可执行压缩包 · 免装 Python'},
                'arches': [
                    {
                        'target': 'windows-x64',
                        'label': {'en': '64-bit (x64)', 'zh': '64 位 (x64)'},
                        'items': [{'file': 'xullm-{v}-windows-x64.zip', 'label': '.zip', 'primary': True}],
                    },
                ],
            },
            {
                'os': 'linux',
                'title': 'Linux',
                'note': {'en': 'Standalone server & quantizer binary', 'zh': '独立推理服务与离线量化工具'},
                'arches': [
                    {
                        'target': 'linux-x64',
                        'label': {'en': 'x86_64', 'zh': 'x86_64'},
                        'items': [{'file': 'xullm-{v}-linux-x64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                ],
            },
        ],
        'extras': [],
        'cli': [],
    },
    'nexus': {
        'kind': 'cli',
        'sums': 'SHA256SUMS',
        'store_tip': False,
        'cards': [
            {
                'os': 'macos',
                'title': 'macOS',
                'note': {'en': 'Engine runtime & shader toolchain', 'zh': '引擎运行时与着色器工具链'},
                'arches': [
                    {
                        'target': 'macos-arm64',
                        'label': {'en': 'Apple Silicon (M1–M4)', 'zh': 'Apple Silicon (M1–M4)'},
                        'items': [{'file': 'nexus-v{v}-macos-arm64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                    {
                        'target': 'macos-x64',
                        'label': {'en': 'Intel (x86_64)', 'zh': 'Intel (x86_64)'},
                        'items': [{'file': 'nexus-v{v}-macos-x64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                ],
            },
            {
                'os': 'windows',
                'title': 'Windows',
                'note': {'en': 'Prebuilt Windows x64 runtime package', 'zh': '预编译 Windows x64 运行包'},
                'arches': [
                    {
                        'target': 'windows-x64',
                        'label': {'en': '64-bit (x64)', 'zh': '64 位 (x64)'},
                        'items': [{'file': 'nexus-v{v}-windows-x64.zip', 'label': '.zip', 'primary': True}],
                    },
                ],
            },
            {
                'os': 'linux',
                'title': 'Linux',
                'note': {'en': 'Prebuilt Linux runtime for x64 & ARM64', 'zh': '预编译 Linux x64 与 ARM64 运行包'},
                'arches': [
                    {
                        'target': 'linux-x64',
                        'label': {'en': 'x86_64', 'zh': 'x86_64'},
                        'items': [{'file': 'nexus-v{v}-linux-x64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                    {
                        'target': 'linux-arm64',
                        'label': {'en': 'ARM64 (aarch64)', 'zh': 'ARM64 (aarch64)'},
                        'items': [{'file': 'nexus-v{v}-linux-arm64.tar.gz', 'label': '.tar.gz', 'primary': True}],
                    },
                ],
            },
        ],
        'extras': [
            {
                'label': {'en': 'Unified Cross-Platform Pack', 'zh': '全平台原生合并包'},
                'items': [{'file': 'nexus-v{v}-native-all.tar.gz', 'label': 'native-all (.tar.gz)'}],
            },
        ],
        'cli': [],
    },
}


def resolve_live_release(repo_url: str, fallback_version: str, offline: bool = False) -> dict:
    """Resolve the latest published GitHub Release metadata and asset download URLs."""
    clean_fallback = str(fallback_version).lstrip('v') or '0.1.0'
    fallback = {
        'version': clean_fallback,
        'tag': f'v{clean_fallback}',
        'assets': {},
        'live': False,
    }
    if offline or os.environ.get('XU_SITE_KIT_OFFLINE') == '1':
        return fallback
    slug = _repo_slug(repo_url)
    if '/' not in slug:
        return fallback
    api_url = f'https://api.github.com/repos/{slug}/releases/latest'
    headers = {
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'xulang-site-kit/1.0',
    }
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = f'Bearer {token}'
    req = urllib.request.Request(api_url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=5.0) as resp:
            if resp.status != 200:
                return fallback
            data = json.loads(resp.read().decode('utf-8'))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
        return fallback
    tag = str(data.get('tag_name') or '').strip()
    raw_assets = data.get('assets') or []
    if not tag or not isinstance(raw_assets, list) or not raw_assets:
        return fallback
    assets: dict[str, dict] = {}
    for entry in raw_assets:
        if not isinstance(entry, dict):
            continue
        name = str(entry.get('name') or '').strip()
        url = str(entry.get('browser_download_url') or '').strip()
        size = int(entry.get('size') or 0)
        if name and url:
            assets[name] = {'url': url, 'size': size}
    if not assets:
        return fallback
    return {
        'version': tag.lstrip('v'),
        'tag': tag,
        'assets': assets,
        'live': True,
    }


def _resolve_item(item: dict, repo_url: str, tag: str, ver: str, live_assets: dict, lang: str) -> dict | None:
    fname = item['file'].replace('{v}', ver)
    if live_assets:
        meta = live_assets.get(fname)
        if not meta:
            return None
        url = meta['url']
        size_str = _format_size(meta.get('size'))
    else:
        url = f'{repo_url.rstrip("/")}/releases/download/{tag}/{fname}'
        size_str = ''
    return {
        'file': fname,
        'url': url,
        'label': _loc(item['label'], lang),
        'size': size_str,
        'primary': bool(item.get('primary')),
    }


def _render_chip(resolved: dict) -> str:
    cls = 'xu-dl-chip is-primary' if resolved['primary'] else 'xu-dl-chip'
    size_html = f'<span class="xu-dl-size">{escape(resolved["size"])}</span>' if resolved['size'] else ''
    return (
        f'<a class="{cls}" href="{escape(resolved["url"])}" download title="{escape(resolved["file"])}">'
        f'{_SVG_DOWNLOAD}'
        f'<span class="xu-dl-chip-label">{escape(resolved["label"])}</span>'
        f'{size_html}'
        '</a>'
    )


def render_download_page(cfg: dict, lang: str, release_info: dict | None = None) -> str:
    """Render a clean, OS-auto-detected direct-download page for a subsite."""
    is_zh = lang == 'zh'
    spec = cfg.get('downloads') or PRODUCT_DOWNLOADS.get(cfg['id'])
    if not spec:
        return ''
    repo_url = cfg['repo'].rstrip('/')
    repo_slug = _repo_slug(repo_url)
    rel = release_info or {'version': cfg['_version'], 'tag': f'v{cfg["_version"]}', 'assets': {}, 'live': False}
    ver = str(rel['version'])
    tag = str(rel['tag'])
    live_assets = rel.get('assets') or {}
    lic_label = _loc(cfg.get('_license_label', {'en': 'MIT License', 'zh': 'MIT 开源协议'}), lang)

    # Resolve all cards and build client-side OS auto-detection manifest
    manifest: dict[str, dict] = {}
    cards_html: list[str] = []
    first_primary: dict | None = None
    for card in spec.get('cards', []):
        arch_rows: list[str] = []
        os_key = card['os']
        for arch in card.get('arches', []):
            chips: list[str] = []
            resolved_list: list[dict] = []
            for raw_item in arch.get('items', []):
                res = _resolve_item(raw_item, repo_url, tag, ver, live_assets, lang)
                if res is not None:
                    resolved_list.append(res)
                    chips.append(_render_chip(res))
            if not resolved_list:
                continue
            primary = next((r for r in resolved_list if r['primary']), resolved_list[0])
            if first_primary is None:
                first_primary = {
                    'url': primary['url'],
                    'file': primary['file'],
                    'size': primary['size'],
                    'os': os_key,
                    'target': arch['target'],
                    'label': f"{_loc(card['title'], lang)} · {_loc(arch['label'], lang)}",
                }
            if arch['target'] in ('macos-arm64', 'macos-x64', 'windows-x64', 'windows-arm64', 'linux-x64', 'linux-arm64'):
                manifest[arch['target']] = {
                    'url': primary['url'],
                    'file': primary['file'],
                    'size': primary['size'],
                    'os': os_key,
                    'format': primary['label'],
                    'label': f"{_loc(card['title'], lang)} · {_loc(arch['label'], lang)}",
                }
            arch_rows.append(
                '<div class="xu-dl-arch-row">'
                f'<div class="xu-dl-arch-name">{escape(_loc(arch["label"], lang))}</div>'
                f'<div class="xu-dl-chips">{"".join(chips)}</div>'
                '</div>'
            )
        if not arch_rows:
            continue
        os_icon = _OS_ICONS.get(os_key, _SVG_CHIP)
        rec_badge = '当前系统' if is_zh else 'Your OS'
        cards_html.append(
            f'<section class="xu-dl-card" data-dl-os="{escape(os_key)}">'
            '<div class="xu-dl-card-head">'
            f'<div class="xu-dl-card-title">{os_icon}<h2>{escape(_loc(card["title"], lang))}</h2></div>'
            f'<span class="xu-dl-rec-badge">{rec_badge}</span>'
            '</div>'
            f'<p class="xu-dl-card-note">{escape(_loc(card.get("note", ""), lang))}</p>'
            f'<div class="xu-dl-arch-list">{"".join(arch_rows)}</div>'
            '</section>'
        )

    # Extras section
    extra_rows: list[str] = []
    for grp in spec.get('extras', []):
        chips = []
        for raw_item in grp.get('items', []):
            res = _resolve_item(raw_item, repo_url, tag, ver, live_assets, lang)
            if res is not None:
                chips.append(_render_chip(res))
        if chips:
            extra_rows.append(
                '<div class="xu-dl-extra-row">'
                f'<div class="xu-dl-extra-label">{escape(_loc(grp["label"], lang))}</div>'
                f'<div class="xu-dl-chips">{"".join(chips)}</div>'
                '</div>'
            )

    sums_name = spec.get('sums', 'SHA256SUMS.txt')
    sums_meta = live_assets.get(sums_name) if live_assets else None
    sums_url = sums_meta['url'] if sums_meta else f'{repo_url}/releases/download/{tag}/{sums_name}'
    releases_url = f'{repo_url}/releases/tag/{tag}'

    # Primary hero button fallback (when client JS hasn't swapped it yet)
    if first_primary is None:
        primary_url = releases_url
        primary_btn_txt = f'{"打开 GitHub Releases" if is_zh else "Open GitHub Releases"}'
        primary_meta = f'v{ver}'
    else:
        primary_url = first_primary['url']
        primary_btn_txt = f'{"下载" if is_zh else "Download"} {first_primary["label"]}'
        meta_parts = [first_primary['file']]
        if first_primary['size']:
            meta_parts.append(first_primary['size'])
        meta_parts.append(f'v{ver}')
        primary_meta = ' · '.join(meta_parts)

    dl_prefix = '下载' if is_zh else 'Download'
    all_ver_lbl = '全部版本' if is_zh else 'All Releases'
    checksum_lbl = 'SHA-256 校验' if is_zh else 'SHA-256'
    lead_txt = (
        f'当前最新版本 v{ver}（{lic_label}）· 点击下方按钮即可直接下载对应安装包。'
        if is_zh else
        f'Latest release v{ver} ({lic_label}) · Click below to download directly from GitHub Releases.'
    )

    store_tip_html = ''
    if spec.get('store_tip'):
        store_href = 'https://assets.xulang.org/zh/install/' if is_zh else 'https://assets.xulang.org/install/'
        store_tip_html = (
            '<div class="xu-dl-tip">'
            f'<span>{"推荐：通过锐派应用商店一键安装并自动共享字体，省去重复下载。" if is_zh else "Tip: Install via Xu App Store to share fonts automatically across apps and reduce download size."}</span>'
            f'<a href="{store_href}">{"前往商店下载 →" if is_zh else "Get Xu App Store →"}</a>'
            '</div>'
        )

    extra_html = ''
    if extra_rows:
        extra_title = '更多架构与文件' if is_zh else 'More Architectures & Files'
        extra_html = (
            '<section class="xu-dl-extra">'
            f'<h3>{extra_title}</h3>'
            f'<div class="xu-dl-extra-list">{"".join(extra_rows)}</div>'
            '</section>'
        )

    cli_html = ''
    cli_items = spec.get('cli', [])
    if cli_items:
        rows = []
        for item in cli_items:
            cmd = str(item['cmd'])
            rows.append(
                '<div class="xu-dl-cli-row">'
                f'<span class="xu-dl-cli-label">{escape(_loc(item["label"], lang))}</span>'
                '<div class="xu-dl-cli-box">'
                f'<code>{escape(cmd)}</code>'
                f'<button type="button" class="xu-copy-btn" data-xu-copy="{escape(cmd)}" aria-label="{"复制命令" if is_zh else "Copy command"}">'
                f'{_SVG_COPY}<span>{"复制" if is_zh else "Copy"}</span></button>'
                '</div>'
                '</div>'
            )
        cli_title = '命令行与包管理器安装' if is_zh else 'Command Line & Package Managers'
        cli_html = (
            '<section class="xu-dl-cli">'
            f'<h3>{cli_title}</h3>'
            f'<div class="xu-dl-cli-list">{"".join(rows)}</div>'
            '</section>'
        )

    manifest_json = json.dumps(manifest, ensure_ascii=False).replace('</', '<\\/')
    title_text = f'{"下载" if is_zh else "Download"} {cfg["name"]}'
    return (
        f'<div class="xu-dl-root" data-xu-dl-root data-dl-repo="{escape(repo_slug)}" '
        f'data-dl-version="{escape(ver)}" data-dl-lang="{escape(lang)}" '
        f'data-dl-prefix="{escape(dl_prefix)}">'
        '<section class="xu-dl-hero">'
        f'<h1>{escape(title_text)}</h1>'
        f'<p class="xu-dl-lead">{escape(lead_txt)}</p>'
        '<div class="xu-dl-action-row">'
        f'<a class="xu-btn primary xu-dl-primary-btn" data-xu-dl-primary href="{escape(primary_url)}" download>'
        f'{_SVG_DOWNLOAD}<span data-xu-dl-primary-label>{escape(primary_btn_txt)}</span>'
        '</a>'
        f'<a class="xu-btn xu-dl-sec-btn" href="{escape(sums_url)}" download>{_SVG_SUMS}<span>{checksum_lbl}</span></a>'
        f'<a class="xu-btn xu-dl-sec-btn" href="{escape(releases_url)}" target="_blank" rel="noopener noreferrer">{_SVG_EXTERNAL}<span>{all_ver_lbl}</span></a>'
        '</div>'
        f'<p class="xu-dl-meta" data-xu-dl-meta>{escape(primary_meta)}</p>'
        f'<script type="application/json" class="xu-dl-manifest">{manifest_json}</script>'
        '</section>'
        f'{store_tip_html}'
        f'<div class="xu-dl-grid">{"".join(cards_html)}</div>'
        f'{extra_html}'
        f'{cli_html}'
        '</div>'
    )


def render_sdk_download_hub(lang: str, xu_version: str) -> str:
    """Render OS-auto-detected direct-download hub + app shortcuts for xulang.org/download/."""
    is_zh = lang == 'zh'
    is_tw = lang == 'zh-tw'
    repo_url = 'https://github.com/ripetap/xu'
    tag = f'v{xu_version}'

    def t(en: str, zh: str, tw: str | None = None) -> str:
        if is_zh:
            return zh
        if is_tw:
            return tw or zh
        return en

    manifest = {
        'macos-arm64': {
            'url': f'{repo_url}/releases/download/{tag}/xu-{tag}-macos-arm64.pkg',
            'file': f'xu-{tag}-macos-arm64.pkg',
            'size': '',
            'os': 'macos',
            'format': '.pkg',
            'label': t('macOS · Apple Silicon (M1–M4)', 'macOS · Apple Silicon (M1–M4)'),
        },
        'macos-x64': {
            'url': f'{repo_url}/releases/download/{tag}/xu-{tag}-macos-x64.pkg',
            'file': f'xu-{tag}-macos-x64.pkg',
            'size': '',
            'os': 'macos',
            'format': '.pkg',
            'label': t('macOS · Intel (x86_64)', 'macOS · Intel (x86_64)'),
        },
        'windows-x64': {
            'url': f'{repo_url}/releases/download/{tag}/xu-{tag}-windows-x64-setup.exe',
            'file': f'xu-{tag}-windows-x64-setup.exe',
            'size': '',
            'os': 'windows',
            'format': 'Setup (.exe)',
            'label': t('Windows · 64-bit (x64)', 'Windows · 64 位 (x64)', 'Windows · 64 位元 (x64)'),
        },
        'windows-arm64': {
            'url': f'{repo_url}/releases/download/{tag}/xu-{tag}-windows-arm64-setup.exe',
            'file': f'xu-{tag}-windows-arm64-setup.exe',
            'size': '',
            'os': 'windows',
            'format': 'Setup (.exe)',
            'label': 'Windows · ARM64',
        },
        'linux-x64': {
            'url': f'{repo_url}/releases/download/{tag}/xu-{tag}-linux-x64-setup',
            'file': f'xu-{tag}-linux-x64-setup',
            'size': '',
            'os': 'linux',
            'format': 'Setup',
            'label': 'Linux · x86_64',
        },
        'linux-arm64': {
            'url': f'{repo_url}/releases/download/{tag}/xu-{tag}-linux-arm64-setup',
            'file': f'xu-{tag}-linux-arm64-setup',
            'size': '',
            'os': 'linux',
            'format': 'Setup',
            'label': 'Linux · ARM64 (aarch64)',
        },
    }

    def chip(fname: str, label: str, primary: bool = False) -> str:
        cls = 'xu-dl-chip is-primary' if primary else 'xu-dl-chip'
        url = f'{repo_url}/releases/download/{tag}/{fname}'
        return (
            f'<a class="{cls}" href="{escape(url)}" download title="{escape(fname)}">'
            f'{_SVG_DOWNLOAD}<span class="xu-dl-chip-label">{escape(label)}</span></a>'
        )

    dl_prefix = t('Download', '下载', '下載')
    default_item = manifest['macos-arm64']
    apps_prefix = '/zh/install/' if (is_zh or is_tw) else '/install/'
    ecosystem_apps = [
        ('Xu App Store & Assets', t('One-stop store & shared fonts', '一站式应用商店与共享字体', '一站式應用商店與共享字體'), f'https://assets.xulang.org{apps_prefix}'),
        ('Folio', t('File manager & Quick Look', '文件管理器与快速预览', '檔案管理器與快速預覽'), f'https://folio.xulang.org{apps_prefix}'),
        ('Forge', t('Fast code & text editor', '轻快代码与文本编辑器', '輕快程式碼與文字編輯器'), f'https://forge.xulang.org{apps_prefix}'),
        ('Prompt', t('Terminal & xush shell', '分屏终端与内置 Shell', '分割終端機與內建 Shell'), f'https://prompt.xulang.org{apps_prefix}'),
        ('Horizon', t('Lightweight web browser', '清爽轻量网页浏览器', '清爽輕量網頁瀏覽器'), f'https://horizon.xulang.org{apps_prefix}'),
        ('XuBox', t('Container manager & desktop', '轻量容器管理与桌面端', '輕量容器管理與桌面端'), f'https://xubox.xulang.org{apps_prefix}'),
        ('XUOS', t('Bootable OS ISO images', '可启动操作系统镜像', '可開機作業系統映像'), f'https://os.xulang.org{apps_prefix}'),
    ]
    app_links_html = ''.join(
        f'<a class="xu-dl-app-link" href="{escape(href)}">'
        f'<strong>{escape(name)}</strong>'
        f'<span>{escape(desc)}</span>'
        '</a>'
        for name, desc, href in ecosystem_apps
    )

    manifest_json = json.dumps(manifest, ensure_ascii=False).replace('</', '<\\/')
    return (
        f'<div class="xu-dl-root xu-dl-embedded" data-xu-dl-root data-dl-repo="ripetap/xu" '
        f'data-dl-version="{escape(xu_version)}" data-dl-lang="{escape(lang)}" '
        f'data-dl-prefix="{escape(dl_prefix)}">'
        '<div class="xu-dl-hero">'
        f'<p class="xu-dl-lead">{escape(t(f"Xu SDK v{xu_version} · Pick your platform or click the recommended installer directly.", f"Xu SDK v{xu_version} · 已为你匹配推荐安装包，点击即可直接下载。", f"Xu SDK v{xu_version} · 已為你配對推薦安裝包，點擊即可直接下載。"))}</p>'
        '<div class="xu-dl-action-row">'
        f'<a class="xu-btn primary xu-dl-primary-btn" data-xu-dl-primary href="{escape(default_item["url"])}" download>'
        f'{_SVG_DOWNLOAD}<span data-xu-dl-primary-label>{escape(dl_prefix + " " + default_item["label"])}</span>'
        '</a>'
        f'<a class="xu-btn xu-dl-sec-btn" href="{escape(repo_url + "/releases/download/" + tag + "/SHA256SUMS")}" download>{_SVG_SUMS}<span>SHA-256</span></a>'
        f'<a class="xu-btn xu-dl-sec-btn" href="{escape(repo_url + "/releases/tag/" + tag)}" target="_blank" rel="noopener noreferrer">{_SVG_EXTERNAL}<span>{escape(t("All Releases", "全部版本", "所有版本"))}</span></a>'
        '</div>'
        f'<p class="xu-dl-meta" data-xu-dl-meta>{escape(default_item["file"] + " · v" + xu_version)}</p>'
        f'<script type="application/json" class="xu-dl-manifest">{manifest_json}</script>'
        '</div>'
        '<div class="xu-dl-grid">'
        '<section class="xu-dl-card" data-dl-os="macos">'
        f'<div class="xu-dl-card-head"><div class="xu-dl-card-title">{_SVG_APPLE}<h3>macOS</h3></div><span class="xu-dl-rec-badge">{escape(t("Your OS", "当前系统", "目前系統"))}</span></div>'
        f'<p class="xu-dl-card-note">{escape(t("Double-click .pkg wizard or run Setup CLI", "双击 .pkg 图形向导安装，或运行 Setup", "點擊 .pkg 圖形精靈安裝，或執行 Setup"))}</p>'
        '<div class="xu-dl-arch-list">'
        '<div class="xu-dl-arch-row"><div class="xu-dl-arch-name">Apple Silicon (M1–M4)</div><div class="xu-dl-chips">'
        f'{chip(f"xu-{tag}-macos-arm64.pkg", ".pkg", True)}{chip(f"xu-{tag}-macos-arm64-setup", "Setup")}{chip(f"xu-{tag}-macos-arm64.tar.gz", ".tar.gz")}'
        '</div></div>'
        '<div class="xu-dl-arch-row"><div class="xu-dl-arch-name">Intel (x86_64)</div><div class="xu-dl-chips">'
        f'{chip(f"xu-{tag}-macos-x64.pkg", ".pkg", True)}{chip(f"xu-{tag}-macos-x64-setup", "Setup")}{chip(f"xu-{tag}-macos-x64.tar.gz", ".tar.gz")}'
        '</div></div>'
        '</div></section>'
        '<section class="xu-dl-card" data-dl-os="windows">'
        f'<div class="xu-dl-card-head"><div class="xu-dl-card-title">{_SVG_WINDOWS}<h3>Windows</h3></div><span class="xu-dl-rec-badge">{escape(t("Your OS", "当前系统", "目前系統"))}</span></div>'
        f'<p class="xu-dl-card-note">{escape(t("GUI wizard auto-sets PATH & XU_ROOT", "图形向导自动配置 PATH 与 XU_ROOT", "圖形精靈自動設定 PATH 與 XU_ROOT"))}</p>'
        '<div class="xu-dl-arch-list">'
        f'<div class="xu-dl-arch-row"><div class="xu-dl-arch-name">{escape(t("64-bit (x64)", "64 位 (x64)", "64 位元 (x64)"))}</div><div class="xu-dl-chips">'
        f'{chip(f"xu-{tag}-windows-x64-setup.exe", t("Setup (.exe)", "安装向导 (.exe)", "安裝精靈 (.exe)"), True)}{chip(f"xu-{tag}-windows-x64.zip", ".zip")}'
        '</div></div>'
        '<div class="xu-dl-arch-row"><div class="xu-dl-arch-name">ARM64</div><div class="xu-dl-chips">'
        f'{chip(f"xu-{tag}-windows-arm64-setup.exe", t("Setup (.exe)", "安装向导 (.exe)", "安裝精靈 (.exe)"), True)}{chip(f"xu-{tag}-windows-arm64.zip", ".zip")}'
        '</div></div>'
        '</div></section>'
        '<section class="xu-dl-card" data-dl-os="linux">'
        f'<div class="xu-dl-card-head"><div class="xu-dl-card-title">{_SVG_LINUX}<h3>Linux</h3></div><span class="xu-dl-rec-badge">{escape(t("Your OS", "当前系统", "目前系統"))}</span></div>'
        f'<p class="xu-dl-card-note">{escape(t("Single-file installer for zero-dep setup", "单文件安装器，零依赖自动配置环境", "單檔案安裝器，零依賴自動設定環境"))}</p>'
        '<div class="xu-dl-arch-list">'
        '<div class="xu-dl-arch-row"><div class="xu-dl-arch-name">x86_64</div><div class="xu-dl-chips">'
        f'{chip(f"xu-{tag}-linux-x64-setup", "Setup", True)}{chip(f"xu-{tag}-linux-x64.tar.gz", ".tar.gz")}'
        '</div></div>'
        '<div class="xu-dl-arch-row"><div class="xu-dl-arch-name">ARM64 (aarch64)</div><div class="xu-dl-chips">'
        f'{chip(f"xu-{tag}-linux-arm64-setup", "Setup", True)}{chip(f"xu-{tag}-linux-arm64.tar.gz", ".tar.gz")}'
        '</div></div>'
        '<div class="xu-dl-arch-row"><div class="xu-dl-arch-name">RISC-V / LoongArch</div><div class="xu-dl-chips">'
        f'{chip(f"xu-{tag}-linux-riscv64-setup", "RV64 Setup")}{chip(f"xu-{tag}-linux-loongarch64-setup", "LA64 Setup")}'
        '</div></div>'
        '</div></section>'
        '</div>'
        '<section class="xu-dl-apps">'
        f'<h3>{escape(t("Xu Desktop Apps & OS Direct Downloads", "Xu 桌面应用与系统直链下载", "Xu 桌面應用與系統直連下載"))}</h3>'
        f'<div class="xu-dl-apps-grid">{app_links_html}</div>'
        '</section>'
        '</div>'
    )
