"""Shared components for the White Office home, catalog and product pages."""
from html import escape as esc

from localize_site import SITE_URL
from site_icons import icon
from site_previews import preview


def app_icon(app, root="", size=56):
    return (f'<img class="app-icon" src="{root}assets/icons/{app["slug"]}.png" '
            f'width="{size}" height="{size}" alt="">')


def artwork(app, root=""):
    return f'''<figure class="sample">
    <div class="artwork">
      <div class="window-bar">
        <span class="window-dots" aria-hidden="true"><i></i><i></i><i></i></span>
        <span>{app_icon(app, root, 19)} {app['name']}</span>
        <span class="window-layout" aria-hidden="true"></span>
      </div>
      {preview(app['slug']).strip()}
    </div>
    <figcaption>Illustration</figcaption>
    </figure>'''


def platforms():
    return '<ul class="platforms" aria-label="Supported systems">' + ''.join(
        f'<li>{icon(name.lower())} {name}</li>' for name in ('Windows', 'macOS', 'Linux')
    ) + '</ul>'


def home(apps):
    satellites = ''.join(
        f'''<a class="satellite sat-{a['slug']}" href="apps/{a['slug']}.html">
        {app_icon(a, size=94)}<span>{a['name']}</span></a>''' for a in apps
    )
    return f'''<section class="hero">
    <div class="wrap hero-layout">
      <div class="hero-copy">
        <h1>Five apps.<br><em>One workspace.</em></h1>
        <p>Write documents, work with data, present ideas, read PDFs and manage your inbox with White Office.</p>
        <div class="actions">
          <a class="btn" href="download.html">{icon('download')} Get White Office</a>
          <a class="btn outline" href="#apps">Explore the apps {icon('down')}</a>
        </div>
        {platforms()}
      </div>
      <div class="hero-scene">
        <img class="hero-image" src="assets/fold.webp" width="1448" height="1086" fetchpriority="high" alt="">
        <div class="orbit" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
        {satellites}
      </div>
    </div>
    </section>
    {explorer(apps)}
    {advantages()}
    {faq()}
    {closing()}'''


def explorer(apps):
    tabs = []
    panels = []
    for i, a in enumerate(apps):
        slug = a["slug"]
        tabs.append(f'''<button type="button" id="tab-{slug}" role="tab" class="app-{slug}"
            aria-selected="{str(i == 0).lower()}" aria-controls="panel-{slug}" tabindex="{0 if i == 0 else -1}">
            {app_icon(a)}<span>{a['name']}<small>{a['role']}</small></span></button>''')
        panels.append(f'''<div class="explorer-panel app-{slug}" id="panel-{slug}" role="tabpanel"
            aria-labelledby="tab-{slug}" tabindex="0" {'hidden' if i else ''}>
            <div class="panel-copy">
                <h3>{esc(a['tagline'])}</h3>
                <p>{esc(a['lede'])}</p>
                <a class="text-link" href="apps/{slug}.html">Meet {a['name']} {icon("arrow")}</a>
            </div>{artwork(a)}
        </div>''')
    return f'''<section class="wrap explorer section" id="apps">
      <div class="section-head">
        <h2>White Office apps</h2>
        <a class="text-link" href="apps/index.html">View all apps {icon("arrow")}</a>
      </div>
      <div class="app-tabs" role="tablist" aria-label="Explore an illustrative app preview">{''.join(tabs)}</div>
      {''.join(panels)}
    </section>'''


def advantages():
    points = (
        ('folder', 'Work offline', 'Keep writing, calculating and editing presentations even when your connection drops.'),
        ('files', 'Open familiar files', 'Work with DOCX, XLSX, PPTX and PDF files, then share your work in the formats your team uses.'),
        ('install', 'Install what you need', 'Each app runs on its own. Choose a single download or manage your apps with the launcher.'),
    )
    items = ''.join(f'''<article><div class="feature-icon">{icon(symbol)}</div>
        <h3>{title}</h3><p>{detail}</p></article>''' for symbol, title, detail in points)
    return f'''<section class="advantages" id="features"><div class="wrap section">
        <h2>Why White Office?</h2><div class="point-grid">{items}</div>
    </div></section>'''


def faq():
    questions = (
        ('Do I need an account?', 'You can work with local documents without a White Office account. To send and receive messages in Barid, connect your email account.'),
        ('Which operating systems are supported?', 'White Office supports Windows, macOS and Linux. Available downloads vary by release. Check the download page for your system.'),
        ('Can I install just one app?', 'Yes. Select an app on the download page to install it independently. The launcher is optional.'),
        ('Will my files look exactly the same?', 'Fonts, complex layouts and advanced formulas can vary between programs. Keep the original file and review a copy before sharing it.'),
    )
    items = ''.join(f'''<details><summary>{q} {icon("plus")}</summary><p>{a}</p></details>''' for q, a in questions)
    return f'''<section class="wrap section faq" id="faq"><h2>Frequently asked questions</h2><div>{items}</div></section>'''


def closing(root=''):
    return f'''<section class="wrap closing"><div>
        <img src="{root}assets/whiteoffice-mark.svg" width="80" height="80" alt="">
        <h2>Get White Office</h2></div>
        <a class="btn" href="{root}download.html">{icon("download")} Choose a download</a>
    </section>'''


def card(app):
    slug = app['slug']
    return f'''<article class="app-card app-{slug}">
        <div class="card-heading">{app_icon(app, '../', 60)}
          <div><h2><a href="{slug}.html">{app['name']}</a></h2><p>{app['role']}</p></div>
          {icon('arrow')}
        </div>
        <p>{esc(app['tagline'])}</p>
        {artwork(app, '../')}
    </article>'''


def apps_page(apps):
    return f'''<section class="wrap page-heading"><h1>White Office apps</h1>
        <p>Explore the five apps, their features and supported file formats.</p>
        </section>
        <section class="wrap app-grid">{''.join(card(a) for a in apps)}
        <article class="launcher-promo">
          <img src="../assets/whiteoffice-mark.svg" width="120" height="120" alt="">
          <h2>Launcher</h2>
          <p>Install and update White Office apps from one place.</p>
          <a class="btn" href="../download.html#whiteoffice-launcher">{icon("download")} Get the launcher</a>
        </article></section>'''


def app_page(app, apps):
    slug = app["slug"]
    features = ''.join(
        f'<article><h3>{icon("check")} {esc(title)}</h3><p>{esc(detail)}</p></article>'
        for title, detail in app['features']
    )
    others = ''.join(f'''<a class="related-app app-{a['slug']}" href="{a['slug']}.html">
        {app_icon(a, '../', 48)}<span>{a['name']}<small>{a['role']}</small></span>{icon('arrow')}</a>'''
        for a in apps if a != app)
    return f'''<div class="app-{slug}">
      <section class="product-hero">
        <div class="wrap"><a class="back-link" href="index.html">{icon('back')} All apps</a>
          <div class="product-layout">
            <div class="product-copy">
              <div class="product-id">{app_icon(app, '../', 88)}<div><p>{app['role']}</p><h1>{app['name']}</h1></div></div>
              <h2>{esc(app['tagline'])}</h2><p>{esc(app['lede'])}</p>
              <a class="btn" href="../download.html#{slug}">{icon("download")} <span>Download</span> {app['name']}</a>
            </div>
            {artwork(app, '../')}
          </div>
        </div>
      </section>
      <section class="wrap formats"><h2>{icon("files")} Supported formats</h2><p>{esc(app["formats"])}</p></section>
      <section class="wrap section capabilities">
        <h2>What it does</h2><div class="feature-grid">{features}</div>
        <div class="note">{icon("info")}<p>These apps are in development. Keep a backup of important files when trying a new version.</p></div>
      </section>
    </div>
    <section class="related"><div class="wrap section"><h2>The rest of the suite</h2><div class="related-grid">{others}</div></div></section>'''


PLATFORMS = (
    ('windows', 'Windows', 'x64', (('windows-x64.msi', 'Installer'), ('windows-x64-portable.zip', 'Portable ZIP'))),
    ('macos', 'macOS', 'Apple silicon + Intel', (('macos-universal.tar.gz', 'Universal archive'),)),
    ('linux', 'Linux', 'x86_64', (('linux-x86_64.tar.gz', 'Linux archive'),)),
)


def download_card(app, data):
    slug = app['slug']
    launcher = slug == 'whiteoffice-launcher'
    platforms = []
    for system, name, arch, formats in PLATFORMS:
        links = []
        for suffix, label in formats:
            asset = data.get("assets", {}).get(suffix)
            if asset:
                links.append(f'''<a class="download-link" href="{SITE_URL}/dl/{esc(asset['name'])}"
                  aria-label="Download {app['name']} {esc(data['version'])} {system} {label}">
                  <span>{label}<small>{asset['size'] / 1e6:.1f} MB</small></span>{icon("download")}</a>''')
        packages = ''.join(links) or '<p class="unavailable">Not available yet</p>'
        platforms.append(f'''<div class="platform-packages" data-platform="{system}">
            <div class="platform-name">{icon(system)}<h3>{name}</h3><span>{arch}</span></div>
            <div class="package-links">{packages}</div></div>''')
    logo = ('<img src="assets/whiteoffice-mark.svg" width="56" height="56" alt="">' if launcher else app_icon(app))
    return f'''<article class="download-card {'launcher-card' if launcher else f'app-{slug}'}" id="{slug}">
        <div class="download-card-heading">{logo}<div><h2>{app['name']}</h2><p>{esc(app['role'])}</p></div>
        <code>{esc(data.get('version', 'Coming soon'))}</code></div>
        <div class="package-grid">{''.join(platforms)}</div>
    </article>'''


def downloads(apps, catalog):
    launcher = {'slug': 'whiteoffice-launcher', 'name': 'Launcher', 'role': 'Install & update the suite'}
    products = [launcher, *apps]
    cards = ''.join(download_card(a, catalog.get(a['slug'], {})) for a in products)
    available = {key for app in products for key in catalog.get(app['slug'], {}).get('assets', {})}
    systems = ''.join(f'<b>{name}</b>' for _, name, _, packages in PLATFORMS
                      if any(key in available for key, _ in packages))
    availability = (f'<div class="availability">{icon("info")} Available now {systems}</div>'
                    if systems else "")
    filters = ''.join(f'''<button type="button" data-os="{os}" aria-pressed="false">{icon(os)} {name}</button>'''
                      for os, name, _, _ in PLATFORMS)
    return f'''<section class="wrap page-heading download-intro">
      <h1>Download White Office</h1><p>Choose your operating system, then download the launcher or an individual app.</p>{availability}
    </section>
    <section class="wrap download-section">
      <div class="download-controls">
        <div class="platform-filter" role="group" aria-label="Filter downloads by operating system" hidden>
          <button type="button" data-os="all" aria-pressed="true">{icon("apps")} All platforms</button>
          {filters}
        </div>
        <a class="text-link" href="#setup">Installation guide {icon('down')}</a>
        <p class="sr-only" id="download-status" aria-live="polite">All platforms</p>
      </div>
      <div class="downloads">{cards}</div>
      <p class="download-note">Available packages are listed per release. A missing platform means a package for that version is not available yet.</p>
    </section>
    <section class="setup" id="setup"><div class="wrap section"><h2>Installation guide</h2>
      <div class="point-grid">
        <article><div class="feature-icon">{icon('install')}</div><h3>Pick your package</h3><p>On Windows, use the MSI installer for shortcuts and file associations, or extract the portable ZIP. macOS and Linux downloads are archives.</p></article>
        <article><div class="feature-icon">{icon('folder')}</div><h3>Keep your files close</h3><p>Work with local documents. These are early builds, so keep backups of important files while trying them out.</p></article>
        <article><div class="feature-icon">{icon('shield')}</div><h3>Check before opening</h3><p>Packages are unsigned. Your operating system may show a security prompt. Verify the download source and file checksum before running it.</p>
          <a class="text-link" href="{SITE_URL}/dl/SHA256SUMS.txt">View SHA-256 checksums {icon('external')}</a></article>
      </div></div>
    </section>'''
