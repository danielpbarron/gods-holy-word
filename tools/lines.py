# group chars into lines and runs; small superscripts attach to the main line just below them
import re
HEBL=re.compile(r'[\u05d0-\u05ea]')
HEBU=re.compile(r'[\u0590-\u05FF\uFB1D-\uFB4F]')
def page_lines(pg, small=9.5, frags=None, tag=''):
    cs=[c for c in pg['c'] if not (c[5]-c[3] < 0.3 and HEBL.search(c[0]) and c[1] not in ('HebraicaII',))]
    fchars=[]
    if frags:
        def inside(c):
            cx=(c[3]+c[5])/2; cy=(c[4]+c[6])/2
            return any(f[0]-2<=cx<=f[2]+2 and f[1]-3<=cy<=f[3]+3 for f in frags)
        cs=[c for c in cs if not (c[1]!='HebraicaII' and HEBU.search(c[0]) and inside(c)) and not (c[1]!='HebraicaII' and HEBU.search(c[0]))]
        for i,f in enumerate(frags):
            fchars.append(['\u27e6'+f'{tag}_{i}'+'\u27e7','HEBIMG',10.0,f[0],f[1],f[2],f[3]])
    pg={'c':cs}
    main = [c for c in pg['c'] if c[2] >= small]
    sm = [c for c in pg['c'] if c[2] < small]
    main.sort(key=lambda c: c[6])
    groups = []
    for c in main:
        if groups and abs(groups[-1]['b'] - c[6]) < 3.2:
            groups[-1]['chars'].append(c)
        else:
            groups.append({'b': c[6], 'chars': [c]})
    # small chars: find a main line whose baseline is 0..10 below small char bottom
    for c in fchars:
        best=None
        for g in groups:
            d=abs(g['b']-c[6])
            if d<9 and (best is None or d<best[0]): best=(d,g)
        if best: best[1]['chars'].append(c)
        else: groups.append({'b':c[6],'chars':[c]})
    smallonly = []
    for c in sm:
        best = None
        for g in groups:
            d = g['b'] - c[6]
            if -1.5 <= d <= 10 and (best is None or d < best[0]):
                best = (d, g)
        if best and best[0] > 2:
            c = c + ['sup']
            best[1]['chars'].append(c)
        elif best:
            best[1]['chars'].append(c)
        else:
            smallonly.append(c)
    for c in smallonly:
        groups.append({'b': c[6], 'chars': [c]})
    groups.sort(key=lambda g: g['b'])
    out = []
    for g in groups:
        g['chars'].sort(key=lambda c: c[3])
        runs = []
        for c in g['chars']:
            sup = len(c) > 7
            if runs and runs[-1]['f'] == c[1] and runs[-1]['s'] == c[2] and runs[-1]['sup'] == sup:
                # insert space if gap
                if c[3] - runs[-1]['x1'] > 1.8 and not runs[-1]['t'].endswith(' ') and c[0] != ' ':
                    runs[-1]['t'] += ' '
                runs[-1]['t'] += c[0]; runs[-1]['x1'] = c[5]
            else:
                runs.append({'f': c[1], 's': c[2], 't': c[0], 'x': c[3], 'x1': c[5], 'sup': sup})
        out.append({'b': g['b'], 'x': g['chars'][0][3], 'x1': g['chars'][-1][5], 'runs': runs})
    return out
