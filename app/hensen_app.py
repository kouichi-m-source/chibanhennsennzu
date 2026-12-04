"""地番変遷図アプリ(exe版)。index.html を専用ウィンドウで表示し、.chiban の開く/保存を受け持つ。
HTML 側は window.pywebview.api があるときだけ、ここの関数を使う(ブラウザで開いたときは従来どおり)。"""
import os
import sys
from pathlib import Path

EXTS = ('.chiban', '.json')
MAX_BYTES = 64 * 1024 * 1024
TYPES = ('地番データ (*.chiban;*.json)', 'すべてのファイル (*.*)')


def resource_path(name):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    p = os.path.join(base, name)
    return p if os.path.exists(p) else os.path.join(os.path.dirname(base), name)


def dialog_kind(webview, which):
    """pywebview の版による違いを吸収する(新: FileDialog.OPEN / 旧: OPEN_DIALOG)。"""
    fd = getattr(webview, 'FileDialog', None)
    if fd is not None and hasattr(fd, which):
        return getattr(fd, which)
    return getattr(webview, which + '_DIALOG')


class Api:
    """JS から呼ばれる。読み書きは「ユーザーが選んだ/起動時に渡されたファイル」だけに限る。"""

    def __init__(self, argv=None):
        self._window = None
        self._allowed = None          # 上書き保存してよい場所(最後に開いた/保存した/起動時のファイル)
        self._startup = None
        for a in (argv or []):
            if a.lower().endswith(EXTS) and os.path.isfile(a):
                self._startup = os.path.abspath(a)
                break

    def set_window(self, w):
        self._window = w

    @staticmethod
    def _pick(r):
        if not r:
            return None
        return r[0] if isinstance(r, (list, tuple)) else r

    def _read(self, path):
        p = Path(path)
        if p.suffix.lower() not in EXTS:
            return {'ok': False, 'error': '拡張子が .chiban / .json のファイルだけ開けます'}
        if p.stat().st_size > MAX_BYTES:
            return {'ok': False, 'error': 'ファイルが大きすぎます'}
        text = p.read_text(encoding='utf-8-sig')
        self._allowed = str(p)
        return {'ok': True, 'text': text, 'name': p.name, 'path': str(p)}

    def startup_file(self):
        try:
            if not self._startup:
                return {'ok': False}
            return self._read(self._startup)
        except Exception as e:                       # noqa: BLE001
            return {'ok': False, 'error': str(e)}

    def open_file(self):
        try:
            import webview
            r = self._pick(self._window.create_file_dialog(dialog_kind(webview, 'OPEN'), allow_multiple=False, file_types=TYPES))
            return self._read(r) if r else {'ok': False}
        except Exception as e:                       # noqa: BLE001
            return {'ok': False, 'error': str(e)}

    def save_file(self, name, text, path=''):
        try:
            if len(text.encode('utf-8')) > MAX_BYTES:
                return {'ok': False, 'error': 'データが大きすぎます'}
            target = path if (path and self._allowed and os.path.abspath(path) == os.path.abspath(self._allowed)) else ''
            if not target:
                import webview
                nm = name if name.lower().endswith(EXTS) else name + '.chiban'
                target = self._pick(self._window.create_file_dialog(dialog_kind(webview, 'SAVE'), save_filename=nm, file_types=TYPES))
                if not target:
                    return {'ok': False}
            p = Path(target)
            if p.suffix.lower() not in EXTS:
                p = p.with_suffix('.chiban')
            p.write_text(text, encoding='utf-8')
            self._allowed = str(p)
            return {'ok': True, 'name': p.name, 'path': str(p)}
        except Exception as e:                       # noqa: BLE001
            return {'ok': False, 'error': str(e)}


def main():
    import webview
    api = Api(sys.argv[1:])
    w = webview.create_window('地番変遷図作成', resource_path('index.html'), js_api=api, width=1500, height=950, min_size=(900, 600))
    api.set_window(w)
    webview.start()


if __name__ == '__main__':
    main()
