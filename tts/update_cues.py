"""Thay khối phụ đề <script id="cues"> trong index.html bằng audio/cues.json mới."""
import json, re, sys
page, cues = sys.argv[1], sys.argv[2]
s = open(page, encoding='utf-8').read()
cj = json.dumps(json.load(open(cues, encoding='utf-8')), ensure_ascii=False).replace('</', '<\\/')
s2, n = re.subn(r'(<script type="application/json" id="cues">).*?(</script>)', lambda m: m.group(1) + cj + m.group(2), s, flags=re.S)
assert n == 1, n
open(page, 'w', encoding='utf-8').write(s2)
print('cues updated')
