"""Tests for shared site-kit Markdown renderer, VI syntax highlighting, and manifest federation."""
from __future__ import annotations

from pathlib import Path
import json
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'site-kit'))
sys.path.insert(0, str(ROOT / 'scripts'))

from md_render import render_markdown
import build as site_kit_build


def _load_sync():
    import importlib.util
    spec = importlib.util.spec_from_file_location('sync_ecosystem', ROOT / 'scripts/sync-ecosystem.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class SiteKitTests(unittest.TestCase):
    def test_xu_import_hash_never_rendered_as_comment(self):
        md = '# Title\n\n## Usage\n\n```xu\n#net/http\n// comment\nfn main() int {\n    << 0\n}\n```\n'
        title, html, toc = render_markdown(md, {'OTHER.md': '/docs/other/'})
        self.assertEqual(title, 'Title')
        self.assertEqual(len(toc), 1)
        self.assertIn('<span class="syn-import"><span class="hash">#</span>net/http</span>', html)
        self.assertIn('<span class="syn-cmt">// comment</span>', html)
        self.assertIn('<span class="syn-flow">&lt;&lt;</span>', html)

    def test_table_and_relative_link_rewrite(self):
        md = 'See [spec](SPEC.md#rules).\n\n| A | B |\n|---|---|\n| 1 | 2 |\n'
        _, html, _ = render_markdown(md, {'SPEC.md': '/docs/spec/'})
        self.assertIn('href="/docs/spec/#rules"', html)
        self.assertIn('<div class="table-scroll"><table>', html)

    def test_validate_manifest(self):
        mod = _load_sync()
        good = {
            'schema': 'xulang.site-manifest/v1',
            'id': 'os',
            'name': 'XUOS',
            'domain': 'https://os.xulang.org',
            'repo': 'https://github.com/nouoxu/xuos',
            'version': '0.64.0',
            'locales': ['en', 'zh'],
            'tagline': {'en': 'OS', 'zh': 'OS'},
        }
        self.assertEqual(mod.validate_manifest(good, 'os')['id'], 'os')
        with self.assertRaises(ValueError):
            mod.validate_manifest({'schema': 'wrong'})

    def test_subsite_lang_toggle_fouc_and_bilingual_link_map(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            repo = tpath / 'repo'
            out = tpath / 'dist'
            (repo / 'site').mkdir(parents=True)
            (repo / 'docs').mkdir(parents=True)
            (repo / 'README.en.md').write_text('# Demo EN\n\nSee [Guide](docs/GUIDE.zh-CN.md).\n', encoding='utf-8')
            (repo / 'README.md').write_text('# Demo ZH\n\n查看 [指南](docs/GUIDE.md)。\n', encoding='utf-8')
            (repo / 'docs/GUIDE.md').write_text('# Guide\n\nEnglish guide.\n', encoding='utf-8')
            (repo / 'docs/GUIDE.zh-CN.md').write_text('# 指南\n\n中文指南。\n', encoding='utf-8')
            (repo / 'site/site.json').write_text(json.dumps({
                'id': 'demo',
                'name': 'Demo',
                'short_title': {'en': 'Demo', 'zh': '演示'},
                'domain': 'https://demo.xulang.org',
                'repo': 'https://github.com/ripetap/demo',
                'tagline': {'en': 'Demo tagline', 'zh': '演示标语'},
                'eyebrow': {'en': 'v{{version}}', 'zh': 'v{{version}}'},
                'headline_html': {'en': 'Demo', 'zh': '演示'},
                'nav': [{'href': '/', 'label': {'en': 'Home', 'zh': '首页'}}],
                'docs': [
                    {'slug': 'overview', 'source': 'README.en.md', 'source_zh': 'README.md',
                     'title': {'en': 'Overview', 'zh': '概览'}},
                    {'slug': 'guide', 'source': 'docs/GUIDE.md', 'source_zh': 'docs/GUIDE.zh-CN.md',
                     'title': {'en': 'Guide', 'zh': '指南'}},
                ],
            }), encoding='utf-8')
            site_kit_build.build_site(repo, out)

            en_doc = (out / 'docs/overview/index.html').read_text(encoding='utf-8')
            zh_doc = (out / 'zh/docs/overview/index.html').read_text(encoding='utf-8')
            en_home = (out / 'index.html').read_text(encoding='utf-8')
            zh_home = (out / 'zh/index.html').read_text(encoding='utf-8')
            page_404 = (out / '404.html').read_text(encoding='utf-8')

            self.assertIn('href="/zh/docs/overview/?lang=zh"', en_doc)
            self.assertIn('href="/docs/overview/?lang=en"', zh_doc)
            self.assertIn('href="/docs/guide/"', en_doc)
            self.assertIn('href="/zh/docs/guide/"', zh_doc)
            self.assertIn('href="/?lang=en">English Home</a>', page_404)
            self.assertIn('href="/zh/?lang=zh">中文首页</a>', page_404)
            self.assertIn('id="xu-sub-404-search"', page_404)
            self.assertIn('<meta name="robots" content="noindex, nofollow">', page_404)
            self.assertIn('<script type="speculationrules">', en_doc)
            self.assertIn('<script type="speculationrules">', zh_doc)
            self.assertIn('(location.pathname==="/"||location.pathname==="/index.html")&&cur==="en"', en_home)
            self.assertNotIn('if(nl&&nl!==cur)', zh_home)
            robots = (out / 'robots.txt').read_text(encoding='utf-8')
            self.assertIn('Xu Commercial License 1.0', robots)
            self.assertIn('User-agent: GPTBot\nDisallow: /', robots)
            self.assertIn('User-agent: ClaudeBot\nDisallow: /', robots)

    def test_download_center_auto_injected_with_direct_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            repo = tpath / 'horizon'
            out = tpath / 'dist'
            (repo / 'site').mkdir(parents=True)
            (repo / 'VERSION').write_text('0.26.2\n', encoding='utf-8')
            (repo / 'README.md').write_text('# Horizon\n', encoding='utf-8')
            (repo / 'site/site.json').write_text(json.dumps({
                'id': 'horizon',
                'name': 'Horizon',
                'short_title': {'en': 'Browser', 'zh': '浏览器'},
                'domain': 'https://horizon.xulang.org',
                'repo': 'https://github.com/nouoxu/horizon',
                'tagline': {'en': 'Fast browser', 'zh': '轻快浏览器'},
                'eyebrow': {'en': 'v{{version}}', 'zh': 'v{{version}}'},
                'headline_html': {'en': 'Horizon', 'zh': 'Horizon'},
                'nav': [{'href': '/', 'label': {'en': 'Overview', 'zh': '概览'}}],
                'ctas': [{'href': '/docs/', 'label': {'en': 'Docs', 'zh': '文档'}}],
                'docs': [{'slug': 'overview', 'source': 'README.md', 'title': {'en': 'Overview', 'zh': '概览'}}],
            }), encoding='utf-8')
            site_kit_build.build_site(repo, out, offline=True)

            en_home = (out / 'index.html').read_text(encoding='utf-8')
            zh_dl = (out / 'zh/install/index.html').read_text(encoding='utf-8')
            self.assertIn('href="/install/"', en_home)
            self.assertIn('https://github.com/nouoxu/horizon/releases/download/v0.26.2/Horizon-0.26.2-macos-arm64.dmg', zh_dl)
            self.assertIn('https://github.com/nouoxu/horizon/releases/download/v0.26.2/Horizon-0.26.2-windows-x64-setup.exe', zh_dl)
            self.assertIn('https://github.com/nouoxu/horizon/releases/download/v0.26.2/horizon_0.26.2_amd64.deb', zh_dl)
            self.assertIn('https://github.com/nouoxu/horizon/releases/download/v0.26.2/horizon-0.26.2-1.x86_64.rpm', zh_dl)
            self.assertIn('https://github.com/nouoxu/horizon/releases/download/v0.26.2/Horizon-0.26.2-linux-x64-setup', zh_dl)
            self.assertIn('data-xu-dl-root', zh_dl)
            self.assertIn('data-xu-copy=', zh_dl)
            self.assertNotIn('0.26.1', zh_dl)


if __name__ == '__main__':
    unittest.main()
