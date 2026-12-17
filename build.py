# scenes フォルダの HTML と card-layer.html を index.html の中に書き込む
# アニメーションを追加・修正したら、このファイルを実行する：python3 build.py
import json
from pathlib import Path

root = Path(__file__).parent
files = {'card-layer.html': root / 'card-layer.html'}
for path in sorted((root / 'scenes').glob('*.html')):
    files['scenes/' + path.name] = path

sources = {name: path.read_text(encoding='utf-8') for name, path in files.items()}
code = 'const SOURCES = ' + json.dumps(sources, ensure_ascii=False).replace('<', '\\u003c') + ';'

index = (root / 'index.html').read_text(encoding='utf-8')
start = index.index('// <sources>') + len('// <sources>')
end = index.index('// </sources>')
index = index[:start] + '\n' + code + '\n' + index[end:]
(root / 'index.html').write_text(index, encoding='utf-8')
print('OK:', ', '.join(files))
