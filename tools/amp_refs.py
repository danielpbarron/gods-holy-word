"""Link a reference continued with "&": "<a ...#psalms-24-1>Psalm 24:1</a> &amp; 104:16" -> link 104:16 too."""
import glob, json, re, sys
PAT = re.compile(r'(<a class="ref" href="#(?P<b>[a-z0-9-]+?)-(?P<c>\d+)(?P<hv>-\d+)?">[^<]*</a>(?:</?[a-z]+>)*\s*&amp;\s+)(?P<n>(?P<c2>\d+):(?P<v2>\d+)(?:[-–]\d+(?::\d+)?)?|(?P<v>\d+)(?:[-–]\d+)?)(?![\d:\w])')
def fix(h):
    def rep(m):
        if m.group('c2'): href = f"#{m.group('b')}-{m.group('c2')}-{m.group('v2')}"
        elif not m.group('hv'): href = f"#{m.group('b')}-{m.group('v')}"  # "Acts 10 & 11": chapters
        else: href = f"#{m.group('b')}-{m.group('c')}-{m.group('v')}"
        return f'{m.group(1)}<a class="ref" href="{href}">{m.group("n")}</a>'
    return PAT.sub(rep, h)
n = 0
for f in glob.glob(sys.argv[1] + '/*.json'):
    s = open(f, encoding='utf-8').read()
    d = json.loads(s)
    def walk(x):
        global n
        if isinstance(x, str):
            y = fix(x); n += y != x; return y
        if isinstance(x, list): return [walk(i) for i in x]
        if isinstance(x, dict): return {k: walk(v) for k, v in x.items()}
        return x
    d2 = walk(d)
    if d2 != d: open(f, 'w', encoding='utf-8').write(json.dumps(d2, ensure_ascii=False))
print('strings fixed:', n)
