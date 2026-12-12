"""Illustrative, non-interactive work samples for the White Office pages."""

# SVGs have no IDs so a preview can appear more than once on the same page.
_DOCUMENT = '''
<div class="document-preview">
  <div class="journal-page">
    <div class="journal-kicker"><span>Oman travel journal</span><span>01</span></div>
    <strong>A morning in Muscat</strong>
    <p>At sunrise, the boats return to Muttrah harbour.</p>
    <div class="harbour">
      <svg viewBox="0 0 500 140" preserveAspectRatio="none" aria-hidden="true">
        <path fill="#aecacb" d="M0 42L29 27 44 35 56 31 94 58 110 51 136 71 156 66 192 87 213 81 231 90 258 85 290 93 347 65 361 68 413 33 429 39 457 19 472 30 500 12V100H0Z"/>
        <path fill="#618698" d="M0 19L22 33 41 47 53 45 67 56 85 59 100 69 115 68 140 82 179 87 201 95H0ZM272 95L322 83 340 75 349 76 388 56 401 59 441 35 449 42 464 36 500 10V95Z"/>
        <path fill="#254f68" d="M0 41L33 52 44 60 53 60 87 79 116 82 145 95H0ZM351 94L380 82 399 80 421 64 442 62 464 44 500 42V95Z"/>
        <path fill="#fff4d9" d="M0 72H20V78H31V68H42V73H52V82H62V78H80V83H99V90H104V86H127V82H137V89H146V84H155V89H167V95H0ZM320 92H332V86H344V90H360V79H368V85H387V72H406V80H417V70H426V78H438V62H457V72H470V65H487V76H500V96H320Z"/>
        <path fill="#dfb887" d="M20 78H26V92H20ZM42 73H47V92H42ZM80 83H85V95H80ZM406 80H411V94H406ZM457 72H462V94H457ZM487 76H493V94H487Z"/>
        <path fill="#1a4b68" d="M34 78H36V82H34ZM38 78H40V82H38ZM65 83H68V87H65ZM73 83H76V87H73ZM392 78H395V82H392ZM399 78H402V82H399ZM442 68H445V72H442ZM450 68H453V72H450Z"/>
        <path fill="#307f91" d="M0 94H500V140H0Z"/>
        <path fill="#76c6c8" d="M0 95H500L421 99H331L379 102 219 105 310 108 130 114 174 118 0 125Z"/>
        <path fill="#bde1d9" d="M0 103L121 104 88 106H0ZM305 124L500 117V120ZM163 134L345 126 200 135ZM267 112H340L275 114Z"/>
        <path stroke="#ffedc6" stroke-width="2" d="M269 97H323M257 102H302M283 107H335M249 115H308M275 121H316M261 126H296"/>
        <path fill="#183c54" d="M103 109Q138 114 184 106L171 117H116ZM142 107V59L144 61V107ZM338 104Q363 106 382 102L376 109H348Z"/>
        <path fill="#fff6d9" d="M145 60L168 104 146 108ZM139 70L114 105 139 107ZM357 75L356 102 342 101Z"/>
        <path d="M202 43q6-3 11 3 1-6 8-7m8-10q4-2 7 2 1-4 6-5m-84 3q6-1 9 4 2-5 8-5" stroke="#405871" stroke-width="1.6" fill="none"/>
      </svg>
    </div>
    <div class="sample-lines" aria-hidden="true"></div>
  </div>
</div>'''

_SHEET = '''
<div class="sheet-preview">
  <div class="formula" dir="ltr"><code>B6</code><i>ƒx</i><span>=SUM(B2:B5)</span></div>
  <table>
    <caption>Project budget · example data</caption>
    <thead><tr><th scope="col">Project</th><th scope="col">Budget</th><th scope="col">Share of budget</th></tr></thead>
    <tbody>
      <tr><th scope="row">Research</th><td>1,200</td><td style="--share:12%"><code>12%</code></td></tr>
      <tr><th scope="row">Design</th><td>2,800</td><td style="--share:28%"><code>28%</code></td></tr>
      <tr><th scope="row">Development</th><td>4,000</td><td style="--share:40%"><code>40%</code></td></tr>
      <tr><th scope="row">Launch</th><td>2,000</td><td style="--share:20%"><code>20%</code></td></tr>
    </tbody>
    <tfoot><tr><th scope="row">Total</th><td>10,000</td><td><code>100%</code></td></tr></tfoot>
  </table>
</div>'''

_SLIDE = '''
<div class="slide-preview">
  <div class="slide-sun" aria-hidden="true"></div>
  <svg viewBox="0 0 600 300" preserveAspectRatio="none" aria-hidden="true">
    <path fill="none" stroke="#9e533c" stroke-width="1.8" d="M395 58q7-1 11 4 2-6 9-6m24-14q5-1 8 2 2-4 7-4m-75 36q5-2 10 3 2-5 7-5"/>
    <path fill="#f8b261" d="M0 133C92 114 168 190 286 170S465 97 600 100V300H0Z"/>
    <path fill="#e88146" d="M0 155C184 103 335 234 600 112V300H0Z"/>
    <path fill="#ffc772" d="M0 119Q80 115 168 170T368 194Q111 220 0 154Z"/>
    <path fill="#bf4d2f" d="M0 162C130 130 298 240 600 125V300H0Z"/>
    <path fill="#fa993f" d="M600 124Q498 127 423 166T270 196Q458 202 600 124"/>
    <path fill="#dc602a" d="M0 179Q91 147 200 189T447 217L0 263Z"/>
    <path fill="#7a2732" d="M0 181C147 129 325 313 600 145V300H0Z"/>
    <path fill="#f47b34" d="M600 145Q546 154 452 195T287 221Q442 248 600 145Z"/>
    <path fill="#b13e27" d="M0 192Q98 166 224 223T459 244L0 273Z"/>
    <path fill="#391c33" d="M0 195C173 160 212 345 600 188V300H0Z"/>
    <path fill="#7e2427" d="M600 184Q548 194 431 231T191 244Q389 309 600 184Z"/>
  </svg>
  <span>Day three</span>
  <strong>Across the<br>dunes</strong>
  <div class="slide-footer"><span>A journey through Oman</span><span dir="ltr">03 / 12</span></div>
</div>'''

_PDF = '''
<div class="pdf-preview">
  <div class="pdf-thumbs" aria-hidden="true"><span>01</span><span>02</span><span>03</span></div>
  <div class="pdf-page">
    <span>PROJECT BRIEF</span>
    <strong>Exhibition plan</strong>
    <div class="pdf-print" aria-hidden="true">
      <i></i><i></i><i></i><i></i>
    </div>
    <mark>Confirm the layout by Thursday.</mark>
    <div class="sample-lines" aria-hidden="true"></div>
    <small>REVIEW COPY · 01</small>
  </div>
</div>'''

_MAIL = '''
<div class="mail-preview">
  <div class="mail-heading"><strong>Inbox</strong><span>1 unread</span></div>
  <div class="mail-row mail-new">
    <span aria-hidden="true">M</span><div><strong>Maha</strong><p>New cover design</p></div>
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
      <path d="M20 12l-7 7a6 6 0 0 1-8.5-8.5L12 3a4 4 0 0 1 5.7 5.7L10 16.4a2 2 0 0 1-2.8-2.8l7.1-7.1"/>
    </svg>
    <small>Today</small>
  </div>
  <div class="mail-row">
    <span aria-hidden="true">S</span><div><strong>Salim</strong><p>Notes from our meeting</p></div>
    <small>Today</small>
  </div>
  <div class="mail-row">
    <span aria-hidden="true">N</span><div><strong>Noor</strong><p>Next week's workshop</p></div>
    <small>Yesterday</small>
  </div>
</div>'''


def preview(slug: str) -> str:
    return {"nib": _DOCUMENT, "tally": _SHEET, "podium": _SLIDE, "sheaf": _PDF, "courier": _MAIL}[slug]
