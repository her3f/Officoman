"""Small inline pictograms for the White Office website, drawn on a 24 px grid."""

STROKES = {
    "download": "M12 3v12m-5-5 5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4",
    "arrow": "M4 12h16M14 6l6 6-6 6",
    "back": "M20 12H4m6-6-6 6 6 6",
    "down": "M12 4v16m-6-6 6 6 6-6",
    "external": "M6 18 18 6M7 6h11v11",
    "menu": "M3 6h18M3 12h18M3 18h18",
    "close": "M5 5l14 14M5 19 19 5",
    "globe": "M22 12A10 10 0 1 1 2 12a10 10 0 1 1 20 0M2 12h20M12 2c-6 5-6 15 0 20 6-5 6-15 0-20Z",
    "check": "m5 12 4.5 4.5L19 7",
    "shield": "M12 2 4 5v6c0 5 3 9 8 11 5-2 8-6 8-11V5L12 2Zm-3.5 9.5 2.5 2.4 5-5",
    "desktop": "M4 3h16q2 0 2 2v10q0 2-2 2H4q-2 0-2-2V5q0-2 2-2Zm8 14v4m-4 0h8",
    "files": "M9 2h7l5 5v10H9q-2 0-2-2V4q0-2 2-2Zm6 0v6h6M3 7v13q0 2 2 2h11",
    "plus": "M4 12h16M12 4v16",
    "folder": "M2 6q0-2 2-2h5l2 3h9q2 0 2 2v9q0 2-2 2H4q-2 0-2-2V6ZM2 10h20",
    "apps": "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
    "info": "M22 12A10 10 0 1 1 2 12a10 10 0 1 1 20 0M12 11v5m0-9v.3",
    "install": "m3 7 9-5 9 5v10l-9 5-9-5Zm0 0 9 5 9-5m-9 5v10M7.5 4.5l9 5",
    "linux": "M8.2 7.5C8.2.2 15.8.2 15.8 7.5c0 4.4 4.2 5.4 4.2 10M8.2 7.5C8.2 12 4 13 4 17.5M8.5 12c-2 4-2.2 7.5 0 8.5M15.5 12c2 4 2.2 7.5 0 8.5M10 9l2 1 2-1-2-1-2 1ZM6 17.5c-2-1-4 .5-3.5 3.5l5.8.6 2-1.2h3.4l2 1.2 5.8-.6c.5-3-1.5-4.5-3.5-3.5M10.7 5.8V6m2.6-.2V6",
}

FILLS = {
    "windows": "M2 3h9v8H2ZM12.5 3H22v8h-9.5ZM2 12.5h9V21H2Zm10.5 0H22V21h-9.5Z",
    "macos": "M16.9 1c.1 2.5-1.8 5.1-4.5 5C12.3 3.6 14.6 1.2 16.9 1ZM20 7.6a5.4 5.4 0 0 0-5.8-1.1c-1.8.7-2.2.7-4.1 0C5.6 4.8 2.4 9 3.1 14c.5 3.6 3.3 8.7 5.6 8.7 1.2 0 2.1-.9 3.6-.9 1.7 0 2.3.9 3.7.9 2.1 0 4.3-4.1 4.9-6.1-4.4-1.9-4.5-6.6-.9-9Z",
}


def icon(name):
    paint = ('fill="currentColor"' if name in FILLS else
             'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"')
    path = FILLS[name] if name in FILLS else STROKES[name]
    return (f'<svg class="symbol i-{name}" aria-hidden="true" width="20" height="20" '
            f'viewBox="0 0 24 24" {paint}><path d="{path}"></path></svg>')
