"""Regression tests keeping all localized README*.md files aligned with the ecosystem."""
from __future__ import annotations

import json
from pathlib import Path
import re
import unittest
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_READMES = (
    'README.md',
    'README.zh-CN.md',
    'README.zh-TW.md',
    'README.ja.md',
    'README.ko.md',
    'README.es.md',
    'README.fr.md',
    'README.de.md',
    'README.ru.md',
    'README.pt-BR.md',
)
SUPPORTING_REPOS = (
    'xu',
    'examples',
    'packages',
    'xudl',
    'vscode-xu',
    'homebrew-tap',
    'bench',
    'website',
)
NON_PUBLIC_AUDIT_FILES = EXPECTED_READMES + (
    'REFERENCES.md',
    'templates/ecosystem.json',
    'content/en/ecosystem.html',
    'content/zh/ecosystem.html',
    '.github/RELEASE_PROCESS.md',
)
NON_PUBLIC_PATTERN = re.compile(
    r'xuesp|github\.com/(?:xu-language|ripetap|nouoxu)/xuplay|\bxuplay\b|github\.com/(?:xu-language|ripetap|nouoxu)/lz|LZ Live Recorder|phone-pipeline|github\.com/(?:xu-language|ripetap|nouoxu)/bootstrap',
    re.IGNORECASE,
)
FORBIDDEN_STALE_REFS = (
    'templates/site-metadata.json',
    'templates/api-guides/{en,zh-tw}',
    'templates/api-guides/{en,ja}',
    'XU_SRC=',
    'XU_EXAMPLES=',
)
CONTROL_FLOW_ROW_RE = re.compile(r'^\|.*`<<`.*`>>> \(err\).*\|$', re.MULTILINE)
MD_LINK_RE = re.compile(r'\[[^\]]+\]\(([^)]+)\)')


class ReadmeEcosystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.readmes: dict[str, str] = {}
        for name in EXPECTED_READMES:
            path = ROOT / name
            if not path.is_file():
                raise AssertionError(f'Missing README file: {path}')
            cls.readmes[name] = path.read_text(encoding='utf-8')
        cls.ecosystem = json.loads((ROOT / 'templates/ecosystem.json').read_text(encoding='utf-8'))
        cls.version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()

    def test_all_ecosystem_subdomains_listed(self) -> None:
        hosts = [
            urlparse(site['domain']).netloc
            for site in self.ecosystem.get('sites', [])
            if site.get('id') != 'xu'
        ]
        self.assertGreaterEqual(len(hosts), 10)
        for name, text in self.readmes.items():
            for host in hosts:
                with self.subTest(readme=name, host=host):
                    self.assertIn(host, text)

    def test_external_and_supporting_repos_linked(self) -> None:
        for name, text in self.readmes.items():
            with self.subTest(readme=name):
                self.assertIn('https://fatext.com', text)
                for repo in SUPPORTING_REPOS:
                    self.assertIn(f'https://github.com/ripetap/{repo}', text)

    def test_references_section_and_footer_links(self) -> None:
        for name, text in self.readmes.items():
            with self.subTest(readme=name):
                self.assertGreaterEqual(text.count('](REFERENCES.md)'), 2)

    def test_version_alignment_and_no_stale_0_16_0(self) -> None:
        for name in ('README.md', 'README.zh-CN.md'):
            with self.subTest(readme=name):
                self.assertIn(self.version, self.readmes[name])
        for name, text in self.readmes.items():
            with self.subTest(readme=name):
                self.assertNotIn('0.16.0', text)

    def test_control_flow_raise_operator_is_double_gt(self) -> None:
        for name, text in self.readmes.items():
            with self.subTest(readme=name):
                match = CONTROL_FLOW_ROW_RE.search(text)
                self.assertIsNotNone(match, f'{name}: missing control-flow table row')
                before_handler = match.group(0).split('>>> (err)', 1)[0]
                self.assertIn('`>>`', before_handler)
                self.assertNotIn('`>>>`', before_handler)

    def test_ui_packages_and_cloudflare_pages(self) -> None:
        for name, text in self.readmes.items():
            with self.subTest(readme=name):
                self.assertIn('ui/phone', text)
                self.assertIn('ui/font', text)
                self.assertIn('Cloudflare Pages', text)
                self.assertNotIn('GitHub Pages', text)

    def test_no_removed_paths_or_makefile_vars(self) -> None:
        for name, text in self.readmes.items():
            for forbidden in FORBIDDEN_STALE_REFS:
                with self.subTest(readme=name, forbidden=forbidden):
                    self.assertNotIn(forbidden, text)

    def test_no_non_public_repos_mentioned(self) -> None:
        for rel in NON_PUBLIC_AUDIT_FILES:
            text = (ROOT / rel).read_text(encoding='utf-8')
            match = NON_PUBLIC_PATTERN.search(text)
            with self.subTest(file=rel):
                self.assertIsNone(match, f'{rel}: mentions non-public repo token {match.group(0)!r}' if match else '')

    def test_relative_markdown_links_resolve(self) -> None:
        for name, text in self.readmes.items():
            for match in MD_LINK_RE.finditer(text):
                href = match.group(1).strip()
                if href.startswith(('http://', 'https://', '#', 'mailto:')):
                    continue
                target = ROOT / href.split('#', 1)[0]
                with self.subTest(readme=name, href=href):
                    self.assertTrue(target.exists(), f'{name}: broken link {href}')


if __name__ == '__main__':
    unittest.main()
