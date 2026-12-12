"""Check Arabic coverage, mirrored navigation, downloads and repeatable generation."""
from html.parser import HTMLParser
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

from build_docs import APPS
from site_builder import build, SOURCE
from localize_site import build_locales, render, translate


ENGLISH_ROUTES = (
    'index.html',
    'download.html',
    'apps/index.html',
    'apps/courier.html',
    'apps/nib.html',
    'apps/podium.html',
    'apps/sheaf.html',
    'apps/tally.html',
)


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.elements = []
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def matching(self, tag, **attrs):
        return [a for t, a in self.elements if t == tag and all(a.get(k) == v for k, v in attrs.items())]


class LocalizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory(prefix='whiteoffice-locales-')
        cls.site = Path(cls.directory.name)
        catalog = json.loads((SOURCE / 'releases.json').read_text(encoding='utf-8'))
        build(APPS, cls.site, catalog)

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def test_barid_previews_show_mail_in_both_languages(self):
        for directory, inbox in [(self.site, 'Inbox'), (self.site / 'ar', 'صندوق الوارد')]:
            for route in ['index.html', 'apps/index.html', 'apps/courier.html']:
                markup = (directory / route).read_text(encoding='utf-8')
                self.assertIn('class="mail-preview"', markup, route)
                self.assertIn(inbox, markup, route)
                if route == 'apps/courier.html':
                    self.assertNotIn('class="pdf-preview"', markup)

    def test_homepage_opens_each_product_and_exposes_matching_tabs(self):
        for directory in (self.site, self.site / 'ar'):
            page = Page(directory / 'index.html')
            satellites = [a['href'] for a in page.matching('a') if 'satellite' in a.get('class', '').split()]
            self.assertCountEqual(satellites, [f"apps/{app['slug']}.html" for app in APPS])
            tabs = page.matching('button', role='tab')
            self.assertEqual(len(tabs), len(APPS))
            self.assertEqual(sum(tab['aria-selected'] == 'true' for tab in tabs), 1)
            for tab in tabs:
                panel = page.matching('div', role='tabpanel', id=tab['aria-controls'])
                self.assertEqual(panel[0]['aria-labelledby'], tab['id'])
                self.assertEqual('hidden' in panel[0], tab['aria-selected'] == 'false')
            self.assertEqual(len(page.matching('details')), len(page.matching('summary')))
            self.assertTrue(page.matching('summary'))

    def test_download_availability_follows_included_packages(self):
        catalog = {'tally': {'version': '1.0', 'assets': {
            'linux-x86_64.tar.gz': {'name': 'tally-1.0-linux-x86_64.tar.gz', 'size': 10}
        }}}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            build(APPS, root, catalog)
            for path in (root / 'download.html', root / 'ar/download.html'):
                page = path.read_text(encoding='utf-8')
                notice = page.split('class="availability">', 1)[1].split('</div>', 1)[0]
                self.assertIn('Linux', notice)
                self.assertNotIn('Windows', notice)
                self.assertNotIn('macOS', notice)

    def test_app_names_follow_page_language_and_keep_package_ids(self):
        labels = {
            'nib': ('Tansiq', 'تنسيق'),
            'podium': ('Minbar', 'مِنبر'),
            'tally': ('Khanat', 'خانات'),
            'sheaf': ('Masfufa', 'مصفوفة'),
            'courier': ('Barid', 'بريد'),
        }
        for slug, (english, arabic) in labels.items():
            with self.subTest(app=slug):
                for directory, label in [(self.site, english), (self.site / 'ar', arabic)]:
                    product = Page(directory / 'apps' / f'{slug}.html')
                    icon = product.matching('link', rel='icon', type='image/png')[0]
                    self.assertTrue(icon['href'].endswith(f'assets/icons/{slug}.png'))
                    for route in ['index.html', 'apps/index.html', f'apps/{slug}.html', 'download.html']:
                        page = (directory / route).read_text(encoding='utf-8')
                        self.assertIn(label, page, route)
                        self.assertIn(f'icons/{slug}.png', page, route)
                self.assertIn(arabic, translate(f'Download {english} 1.2.3 windows Installer'))

    def test_all_pages_have_arabic_counterparts_and_reciprocal_switches(self):
        self.assertCountEqual(
            (p.relative_to(self.site).as_posix() for p in self.site.rglob('*.html')),
            (*ENGLISH_ROUTES, *(f'ar/{route}' for route in ENGLISH_ROUTES)),
        )
        for route in ENGLISH_ROUTES:
            en = self.site / route
            ar = self.site / 'ar' / route
            for current, other, lang, direction in ((en, ar, 'en', 'ltr'), (ar, en, 'ar', 'rtl')):
                page = Page(current)
                self.assertEqual(len(page.matching('html', lang=lang, dir=direction)), 1)
                switches = page.matching('a', **{'class': 'language-switch'})
                self.assertEqual(len(switches), 1)
                self.assertEqual((current.parent / switches[0]['href']).resolve(), other.resolve())
                alternatives = page.matching('link', rel='alternate')
                self.assertEqual({a['hreflang'] for a in alternatives}, {'en', 'ar', 'x-default'})
                expected = 'https://whiteoffice.whitebearom.com/' + current.relative_to(self.site).as_posix()
                self.assertEqual(len(page.matching('link', rel='canonical')), 1)
                self.assertEqual(page.matching('link', rel='canonical')[0]['href'], expected)
                self.assertEqual(page.matching('meta', property='og:url')[0]['content'], expected)
                if lang == 'ar':
                    for prop in ('og:title', 'og:description'):
                        self.assertRegex(page.matching('meta', property=prop)[0]['content'], '[\u0600-\u06ff]')

    def test_local_assets_and_navigation_resolve_and_stay_in_selected_language(self):
        for path in self.site.rglob('*.html'):
            arabic = 'ar' in path.relative_to(self.site).parts
            for tag, attrs in Page(path).elements:
                for key in ('src', 'href'):
                    url = attrs.get(key, '')
                    if not url or urlsplit(url).scheme or url.startswith(('/', '#')):
                        continue
                    target = (path.parent / urlsplit(url).path).resolve()
                    self.assertTrue(target.is_file(), f'{path}: {url}')
                    if tag == 'a' and target.suffix == '.html' and attrs.get('class') != 'language-switch':
                        self.assertEqual('ar' in target.relative_to(self.site).parts, arabic)

    def test_download_targets_and_versions_are_preserved(self):
        def downloads(path):
            return [a['href'] for a in Page(path).matching('a') if '/dl/' in a.get('href', '')]
        self.assertGreater(len(downloads(self.site / 'download.html')), 0)
        self.assertEqual(downloads(self.site / 'download.html'), downloads(self.site / 'ar/download.html'))
        self.assertTrue(Page(self.site / 'ar/download.html').matching('code', dir='ltr'))

    def test_generation_is_repeatable_and_sitemap_covers_both_languages(self):
        pages = list(self.site.rglob('*.html'))
        sitemap_path = self.site / 'sitemap.xml'
        paths = [*pages, sitemap_path]
        original = {p: p.read_bytes() for p in paths}
        build_locales(self.site)
        self.assertEqual(original, {p: p.read_bytes() for p in paths})
        sitemap = ET.parse(sitemap_path)
        namespace = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        self.assertCountEqual(
            (url.findtext('s:loc', namespaces=namespace) for url in sitemap.getroot()),
            ('https://whiteoffice.whitebearom.com/' + p.relative_to(self.site).as_posix() for p in pages),
        )

    def test_public_pages_keep_company_brand_without_repository_promotions(self):
        for path in self.site.rglob('*.html'):
            page = Page(path)
            source = path.read_text(encoding='utf-8')
            self.assertNotIn('YOUR WORK. YOUR SPACE.', source)
            self.assertNotIn('عملك. مساحتك.', source)
            self.assertFalse(any('github.com' in a.get('href', '') for a in page.matching('a')))
            self.assertTrue(any(a.get('src', '').endswith('whitebear-logo.png') for a in page.matching('img')))
            self.assertFalse(page.matching('div', **{'class': 'wrap footer-wordmark'}))

    def test_untranslated_new_content_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Missing Arabic translation'):
            translate('A newly added sentence that needs translation.')

    def test_empty_download_state_is_translated(self):
        with tempfile.TemporaryDirectory(prefix='whiteoffice-empty-downloads-') as directory:
            root = Path(directory)
            build(APPS, root, {})
            arabic = (root / 'ar/download.html').read_text(encoding='utf-8')
            self.assertIn('غير متوفر بعد', arabic)
            self.assertIn('قريبًا', arabic)
            self.assertNotIn('Not available yet', arabic)
            self.assertNotIn('Coming soon', arabic)


if __name__ == '__main__':
    unittest.main()
