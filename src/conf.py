from pathlib import Path
import subprocess
import sys

project = 'HAIROWorld Plugin Manual'
language = 'ja'
exclude_patterns = ['ja', 'en', 'extra']
html_extra_path = ['extra']
html_theme = 'nature'
html_use_index = False
html_show_sourcelink = False


def build_translations(app, exception):
    if exception is not None or app.statuscode:
        return
    for lang in ('ja', 'en'):
        command = [
            sys.executable, '-m', 'sphinx', '-b', app.builder.name,
            '-d', str(Path(app.doctreedir) / lang),
        ]
        if app.warningiserror:
            command.append('-W')
        command.extend([str(Path(app.srcdir) / lang), str(Path(app.outdir) / lang)])
        subprocess.run(command, check=True)


def setup(app):
    app.connect('build-finished', build_translations)
