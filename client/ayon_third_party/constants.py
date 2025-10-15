ADDON_NAME = "ayon_third_party"

NOT_SET = type("NOT_SET", (), {"__bool__": lambda: False})()
TOOL_ARGS = {
    'oiio': {
        'download_needed': None,
        'downloaded_root': NOT_SET,
        'tools': {
            "oiiotool": NOT_SET,
            "maketx": NOT_SET,
            "iv": NOT_SET,
            "iinfo": NOT_SET,
            "igrep": NOT_SET,
            "idiff": NOT_SET,
            "iconvert": NOT_SET,
        },
        'arg': ''
    },
    'ffmpeg': {
        'download_needed': None,
        'downloaded_root': NOT_SET,
        'tools': {
            "ffmpeg": NOT_SET,
            "ffprobe": NOT_SET,
        },
        'arg': ''
    }
}