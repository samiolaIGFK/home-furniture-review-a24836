from pathlib import Path
import json

root = Path(__file__).resolve().parent
data = json.loads((root / 'project-data.json').read_text())
template = (root / 'source' / 'template.html').read_text()
(root / 'index.html').write_text(template.replace('__PROJECT_DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/')).replace('__APP_SCRIPT__', (root / 'source' / 'app.js').read_text()))
