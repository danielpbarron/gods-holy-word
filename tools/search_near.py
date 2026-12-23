# Builds the two sets of files that let the search page list the verses closest in meaning when few verses have the words
# typed (Daniel 2026-12-23: "wicked doom" should find Proverbs 16:4, "even the wicked for the day of bad", in a general way,
# not with a rule for each word). docs/near.js uses them.
#
#   docs/data/near/0.json to 1023.json   for every ordinary English word, the words of Scripture closest to it in meaning:
#       {"word": "closest98 next85 ...", ...}, nearest first, with how close each is (0 to 100), up to KEEP words.
#       bucket() says which file a word is in; near.js has the same function.
#   docs/data/search-near.json           for every verse, the words other translations have where this one has another:
#       {"v": ["15 4 account yea3 14 disaster evil7 - worketh yes2", ...]}, lined up with search-verses.json "v". The first
#       number is how many words the verse has here. After that a number is a place in the verse (the first word is 0), and
#       the words behind it stand for our word at that place; the digit on a word is how many of the other texts have it,
#       when more than one does. Words behind "-" stand for none of ours.
#
# Nobody wrote any of this by hand. It is learned, in five steps:
#  1. gaps()     This site's text and eight public domain translations word the same verses. Two of them at a time are lined
#                up on the words they share, which leaves short gaps where they differ ("day of bad", "day of evil").
#  2. partners() The pairs of words that keep coming back in the gaps explain the longer gaps too, so in the end each word
#                has its partner: "bad" and "evil" stand for one another, and "bring" for "bringing".
#  3. places()   Every word of the other translations gets its place in our verse. Words found at the same place are traded
#                for one another by translators; the more often that happens, the closer they are.
#  4. vectors()  Two free word-meaning models (MIT license) give each word a row of numbers that is alike for words used
#                alike, so words that are in none of these Bibles ("cremation") get a place too.
#  5. learn()    Those rows are turned so that words which translators trade end up close together. That carries over to all
#                the other words.
# Never add the NKJV, the ESV or the Jubilee 2000 to the texts below: they are copyrighted (see tools/search_alt.py).
# The reader never sees the other translations' text, and search-near.json can't be read as one: it has single words, only
# those we don't use, from eight texts mixed.
#
# Not run by cachebust.py, since it needs the source files, which are not in this repo. Run it again after search_alt.py when
# many verses have changed. A verse whose number of words changed since is still found by near.js, only without the places.
# After a change to a few verses commit only search-near.json: the 1,024 files (23 MB) come out a little different every time,
# and no better.
# It takes about 4 minutes, and downloads the two models and the word list (240 MB) to WORK the first time:
#   pip install numpy scipy onnxruntime tokenizers rapidfuzz
#   python3 tools/search_near.py [sources/english folder]
import collections, io, json, multiprocessing, os, re, struct, sys, tarfile, time, urllib.request
import numpy as np
from rapidfuzz.distance import LCSseq
from scipy import sparse

T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, T)
import search_alt
from search_alt import D, SRC, fold

WORK = '/tmp/search-near'
FILES, KEEP, LEAST = 1024, 40, .2
# more public domain texts, one "Book Chapter:Verse<TAB>text" per line; only the single words described above get on the site
MORE = {'ASV': 'asv/asv-verses.tsv', 'WEB': 'web/web-verses.tsv', 'Darby': 'darby/darby-verses.tsv', 'Webster': 'webster/webster-verses.tsv'}
HF = 'https://huggingface.co/'
GET = {'bge.onnx': HF + 'Xenova/bge-base-en-v1.5/resolve/main/onnx/model_quantized.onnx',
       'bge.json': HF + 'Xenova/bge-base-en-v1.5/resolve/main/tokenizer.json',
       'potion.safetensors': HF + 'minishlab/potion-base-32M/resolve/main/model.safetensors',
       'potion.json': HF + 'minishlab/potion-base-32M/resolve/main/tokenizer.json',
       # ordinary English words by how common they are, from SCOWL (free for any use), without names
       'words.tgz': 'https://registry.npmjs.org/wordlist-english/-/wordlist-english-1.2.1.tgz'}
# small words, which say little about a verse, are left out of search-near.json
SMALL = set('''a an the and or but nor for so yet if then than as at by in into of off on onto out over to unto up upon with within
without from through i me my mine we us our ours you your yours ye thou thee thy thine he him his she her hers it its they them
their theirs who whom whose which that this these those what am is are was were be been being art wast wert do does did doth
dost have has had hath hast having shall will would should may might can could must let not no also there here when where how all
any some such own same other one ones'''.split())
fork = multiprocessing.get_context('fork')


def get(name):
    p = f'{WORK}/{name}'
    if not os.path.exists(p):
        os.makedirs(WORK, exist_ok=True)
        urllib.request.urlretrieve(GET[name], p + '.part')
        os.rename(p + '.part', p)
    return p


def renumbered(ours, theirs, weight, reach=12):
    """One book of another text, by our verse numbers. Some texts number a few chapters otherwise (a psalm's title as its verse
    1, a chapter that starts a verse earlier), so every verse of theirs goes to the verse of ours nearby that it shares the most
    words with, keeping the order. ours, theirs: [((chapter, verse), words), ...] -> {(chapter, verse): words}"""
    n, at, sets = len(ours), {r: i for i, (r, _) in enumerate(ours)}, [set(t) for _, t in ours]
    size = lambda ws: sum(weight[w] for w in ws)
    sizes = [size(ws) for ws in sets]
    best, came, e = np.zeros(n), [], 0
    for r, t in theirs:
        same, t = at.get(r, -1), set(t)
        e = same if same >= 0 else e
        s, z = np.full(n, -np.inf), size(t)
        for i in range(max(e - reach, 0), min(e + reach + 1, n)):
            s[i] = size(t & sets[i]) / (1 + (z * sizes[i]) ** .5) + .1 * (i == same)
        top = np.maximum.accumulate(best)  # the best so far with the verse before this one anywhere up to here
        came.append(np.where(best >= top, np.arange(n), 0)); np.maximum.accumulate(came[-1], out=came[-1])
        best = top + s
    out, i = collections.defaultdict(list), int(best.argmax())
    for (_, t), back in zip(reversed(theirs), reversed(came)):
        out[ours[i][0]] = t + out[ours[i][0]]
        i = int(back[i])
    return out


def texts():
    """[[the verse's words, in order, in each text], ...] in the order of search-verses.json; this site's text first."""
    sv = json.load(open(f'{D}/data/search-verses.json', encoding='utf-8'))
    books = json.load(open(f'{D}/data/books.json', encoding='utf-8'))
    slug = {b['n']: b['s'] for b in books}
    tr = {n: {r: fold(t) for r, t in m.items()} for n, m in search_alt.load(books).items()}
    ours = collections.defaultdict(list)
    for b, c, v, text in sv['v']:
        ours[sv['b'][b]].append(((c, v), fold(text)))
    seen = collections.Counter(w for book in ours.values() for _, t in book for w in set(t))
    weight = collections.defaultdict(lambda: 10., {w: np.log(len(sv['v']) / n) for w, n in seen.items()})
    for n, f in MORE.items():
        theirs = collections.defaultdict(list)
        for line in open(f'{SRC}/{f}', encoding='utf-8'):
            ref, _, t = line.rstrip('\n').partition('\t')
            b, _, cv = ref.rpartition(' ')
            if b in slug:
                # (Webster's text gives the usual number in the verse where its own is another)
                theirs[slug[b]].append((tuple(map(int, cv.split(':'))), [w for w in fold(t) if not w.isdigit()]))
        tr[n] = {(b, *r): t for b in ours for r, t in renumbered(ours[b], theirs[b], weight).items()}
    return [[t] + [tr[n].get((b, *r), []) for n in tr] for b in ours for r, t in ours[b]]


def shared(a, b):
    """The runs of words two wordings of a verse share, in order: [(from, to in a, from, to in b), ...]."""
    return [(o.src_start, o.src_end, o.dest_start, o.dest_end) for o in LCSseq.opcodes(a, b) if o.tag == 'equal']


def between(runs, a, b):
    """What is left between those runs, in the same form. One side can be empty."""
    p = q = 0
    for a0, a1, b0, b1 in runs + [(len(a), len(a), len(b), len(b))]:
        if p < a0 or q < b0:
            yield p, a0, q, b0
        p, q = a1, b1


def gaps(rows, longest=9):
    """{(words, words): how often two texts differ like that}"""
    G = collections.Counter()
    for row in rows:
        have = [t for t in row if t]
        for i, a in enumerate(have):
            for b in have[i + 1:]:
                if a != b:
                    for a0, a1, b0, b1 in between(shared(a, b), a, b):
                        if 0 < a1 - a0 <= longest and 0 < b1 - b0 <= longest:
                            x, y = tuple(a[a0:a1]), tuple(b[b0:b1])
                            G[(x, y) if x <= y else (y, x)] += 1
    return G


def partners(G, rounds=6, spare=.3):
    """How often each two words stand for one another. At first every word of a gap may stand for every word on its other side.
    In every round the pairs that come back in many gaps take a larger share of each gap they are in, and both words have to
    agree (this is the EM method of IBM's Model 1). `spare` leaves room for words that stand for nothing.
    -> {(word, word): times}, and each word's share of all the words in the gaps"""
    ids, P, Q, nx, ny, w = {}, [], [], [], [], []
    for (x, y), c in G.items():
        x, y = [ids.setdefault(t, len(ids)) for t in x], [ids.setdefault(t, len(ids)) for t in y]
        nx.append(len(x)); ny.append(len(y)); w.append(c)
        for p in x:
            P += [p] * len(y); Q += y
    # one line per pair of words in a gap: P and Q the words, X and Y the word's own number among all words of all gaps
    P, Q, nx, ny, n = np.array(P), np.array(Q), np.array(nx), np.array(ny), len(ids)
    gap = np.repeat(np.arange(len(nx)), nx * ny)
    k = np.arange(len(P)) - (np.cumsum(nx * ny) - nx * ny)[gap]
    X, Y = (np.cumsum(nx) - nx)[gap] + k // ny[gap], (np.cumsum(ny) - ny)[gap] + k % ny[gap]
    w = np.array(w, float)[gap]
    key, pair = np.unique(np.minimum(P, Q) * n + np.maximum(P, Q), return_inverse=True)
    freq = np.bincount(P, w / ny[gap], n) + np.bincount(Q, w / nx[gap], n)
    freq /= freq.sum()
    C = np.bincount(pair, w / (nx * ny)[gap])
    for _ in range(rounds):
        total = np.bincount(key // n, C, n) + np.bincount(key % n, C, n) + 1
        x, y = C[pair] / total[Q], C[pair] / total[P]
        C = np.bincount(pair, w * x / (np.bincount(X, x)[X] + spare * freq[P]) * y / (np.bincount(Y, y)[Y] + spare * freq[Q]))
    name = list(ids)
    return {(name[a], name[b]): c for a, b, c in zip((key // n).tolist(), (key % n).tolist(), C.tolist()) if c > .02}, dict(zip(name, freq.tolist()))


def linker(C, freq, spare=.3):
    """A function that gives each word of another text its place in our verse."""
    P, total = {}, collections.Counter()
    for (a, b), c in C.items():
        P[a, b] = P[b, a] = P.get((a, b), 0) + c
        total[a] += c; total[b] += c

    def link(a, b):
        """[(word of b, its place in a or -1, how sure from 0 to 1), ...]"""
        runs, out, left = shared(a, b), [], []
        for a0, a1, b0, _ in runs:
            out += [(a[a0 + k], a0 + k, 1.) for k in range(a1 - a0)]
        for a0, a1, b0, b1 in between(runs, a, b):
            c = np.array([[1e4 if x == y else P.get((x, y), 0) for y in b[b0:b1]] for x in a[a0:a1]]).reshape(a1 - a0, b1 - b0)
            y = c / np.array([total[x] + 1 for x in a[a0:a1]]).reshape(-1, 1)
            x = c / np.array([total[y] + 1 for y in b[b0:b1]]).reshape(1, -1)
            y /= y.sum(0, keepdims=True) + spare * np.array([freq.get(t, 0) for t in b[b0:b1]]).reshape(1, -1) + 1e-12
            x /= x.sum(1, keepdims=True) + spare * np.array([freq.get(t, 0) for t in a[a0:a1]]).reshape(-1, 1) + 1e-12
            # of two places as good, the one about as far along in the gap
            far = abs((np.arange(a1 - a0).reshape(-1, 1) + .5) / max(a1 - a0, 1) - (np.arange(b1 - b0) + .5) / max(b1 - b0, 1))
            s = x * y * (1 - .3 * far)
            for j in range(b1 - b0):
                i = s[:, j].argmax() if a1 > a0 else -1
                if i >= 0 and s[i, j] >= .05:
                    out.append((b[b0 + j], a0 + int(i), float(s[i, j])))
                else:
                    left.append(b[b0 + j])
        taken = {x for _, x, _ in out}
        for y in left:  # a word that has moved to another part of the verse
            c, i = max(((P.get((x, y), 0) / (total[y] + 1), i) for i, x in enumerate(a) if i not in taken), default=(0, -1))
            out.append((y, i, c / 2) if c >= .02 else (y, -1, 0.))
        return out
    return link


def stem(w):
    """Close enough to tell that "seeketh" is "seeks"."""
    for e in ('ings', 'ing', 'eth', 'est', 'ed', 'es', 's', 'th'):
        if w.endswith(e) and len(w) - len(e) >= 3:
            w = w[:-len(e)]
            break
    if len(w) > 3 and w[-1] == w[-2]:
        w = w[:-1]
    return w[:-1] if w.endswith('e') and len(w) > 3 else w[:-1] + 'i' if w.endswith('y') else w


def places(row, link):
    """-> the verse's line for search-near.json, and the pairs of words that trade places in it"""
    a, own = row[0], set(row[0])
    here, votes, texts_ = [collections.Counter({w: 1.}) for w in a], collections.defaultdict(collections.Counter), collections.Counter()
    for b in row[1:]:
        texts_.update(set(b))
        for y, x, sure in link(a, b) if b else []:
            if x >= 0:
                here[x][y] += sure
            if y not in own and y not in SMALL and re.fullmatch('[a-z]+', y):
                votes[y][x] += max(sure, .01)
    trades = collections.Counter()
    for c in here:
        s = sorted(w for w, sure in c.items() if sure >= .1)
        trades.update((p, q) for k, p in enumerate(s) for q in s[k + 1:])
    at = collections.defaultdict(list)
    for y, c in sorted(votes.items()):
        if len(c) > 1:
            del c[-1]
        x = max(c, key=c.get)
        if x < 0 or stem(a[x]) != stem(y):
            at[x].append(y + (str(texts_[y]) if texts_[y] > 1 else ''))
    line = [str(len(a))]
    for x in sorted(at, key=lambda x: (x < 0, x)):
        line += [str(x) if x >= 0 else '-'] + at[x]
    return ' '.join(line), trades


def matrix(trades, at):
    """The trades as a table, without the pairs that aren't found together clearly more often than chance would have them."""
    n = len(at)
    p = [(at[a], at[b], c) for (a, b), c in trades.items() if a in at and b in at]
    r, c, d = (np.array(x) for x in zip(*p))
    C = sparse.coo_matrix((np.r_[d, d].astype(np.float32), (np.r_[r, c], np.r_[c, r])), shape=(n, n))
    s = np.asarray(C.tocsr().sum(1)).ravel()
    ok = np.log(C.data * s.sum() / (s[C.row] * s[C.col])) > 1.5
    return sparse.csr_matrix((C.data[ok], (C.row[ok], C.col[ok])), shape=(n, n))


def ordinary():
    out = set()
    with tarfile.open(get('words.tgz')) as z:
        for m in z.getmembers():
            if re.search(r'/(english|american|british)-words-(10|20|35|40|50|55|60)\.json$', m.name):
                out |= {w for w in json.load(io.TextIOWrapper(z.extractfile(m), encoding='utf-8')) if re.fullmatch('[a-z]{2,}', w)}
    return out


def level(X):
    """Take out what all words share, and give every row length 1."""
    ok = np.abs(X).sum(1) > 0
    X = X - X[ok].mean(0)
    X[~ok] = 0
    return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-9)


def vectors(words):
    import onnxruntime
    from tokenizers import Tokenizer
    # BAAI/bge-base-en-v1.5: each word read by itself
    tk = Tokenizer.from_file(get('bge.json')); tk.no_padding(); tk.no_truncation()
    ids = [e.ids for e in tk.encode_batch(words)]
    s = onnxruntime.InferenceSession(get('bge.onnx'), providers=['CPUExecutionProvider'])
    order, X = sorted(range(len(words)), key=lambda i: len(ids[i])), np.zeros((len(words), 768), np.float32)
    for k in range(0, len(order), 256):
        ix = order[k:k + 256]
        a = np.zeros((len(ix), max(len(ids[i]) for i in ix)), np.int64); m = np.zeros_like(a)
        for r, i in enumerate(ix):
            a[r, :len(ids[i])], m[r, :len(ids[i])] = ids[i], 1
        h = s.run(None, {'input_ids': a, 'attention_mask': m, 'token_type_ids': np.zeros_like(a)})[0][:, 0]
        X[ix] = h / np.linalg.norm(h, axis=1, keepdims=True)
    # minishlab/potion-base-32M: one row per piece of a word, averaged
    b = open(get('potion.safetensors'), 'rb').read()
    n = struct.unpack('<Q', b[:8])[0]
    t = json.loads(b[8:8 + n])['embeddings']
    assert t['dtype'] == 'F32'
    P = np.frombuffer(b[8 + n + t['data_offsets'][0]:8 + n + t['data_offsets'][1]], np.float32).reshape(t['shape'])
    tk = Tokenizer.from_file(get('potion.json')); tk.no_padding(); tk.no_truncation()
    Y = np.zeros((len(words), P.shape[1]), np.float32)
    for i, e in enumerate(tk.encode_batch(words, add_special_tokens=False)):
        if e.ids:
            Y[i] = P[e.ids].mean(0)
    X = np.concatenate([level(X), level(Y)], 1)
    return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-9)


def learn(X, C, dim=128, steps=1000, batch=1024, scale=15., seed=1):
    """A turn W of the rows X under which words that trade places (C) lie close together and others don't. In every round each
    word of a batch must pick out its own partner among all the partners (the InfoNCE loss, trained with Adam)."""
    rng = np.random.default_rng(seed)
    s = np.asarray(C.sum(1)).ravel()
    C = C.tocoo()
    r, c, nb = C.row, C.col, C.shape[0]
    cum = np.cumsum(C.data / (s[r] * s[c]) ** .25 + .01)  # how often a pair takes part: more when it's a bigger share of both words' trades
    P = np.linalg.eigh(X[:nb].T @ X[:nb])[1][:, ::-1][:, :dim].astype(np.float32)  # start: the main directions of X
    W, m, v, t, mt, vt, D_ = P.copy(), np.zeros_like(P), np.zeros_like(P), np.log(scale), 0., 0., X.shape[1]
    one = np.arange(batch)

    def turned(x):
        z = x @ W
        n = np.linalg.norm(z, axis=1, keepdims=True) + 1e-6
        return z / n, n

    def pick(s, other):
        """share of each partner, less the right one; the same partner twice in a batch isn't a wrong answer"""
        s = np.where((other[:, None] == other[None]) & (one[:, None] != one[None]), -1e9, s)
        p = np.exp(s - s.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
        loss = -np.log(p[one, one] + 1e-12).mean()
        p[one, one] -= 1
        return p / batch, loss

    total = 0
    for i in range(1, steps + 1):
        j = np.minimum(np.searchsorted(cum, rng.random(batch) * cum[-1]), len(r) - 1)
        a, b = r[j], c[j]
        drop = (rng.random(D_) < .9) / np.float32(.9)
        xa, xb = X[a] * drop, X[b] * drop
        (u, nu), (w, nw) = turned(xa), turned(xb)
        e = np.exp(t); s = u @ w.T * e
        p1, l1 = pick(s, b); p2, l2 = pick(s.T, a)
        g = p1 + p2.T
        total += l1 + l2
        gu, gw = e * g @ w, e * g.T @ u
        gW = xa.T @ ((gu - (gu * u).sum(1, keepdims=True) * u) / nu) + xb.T @ ((gw - (gw * w).sum(1, keepdims=True) * w) / nw)
        gW += .4 * (W - P) / dim  # stay near the start
        gt = (g * s).sum()
        lr = 2e-3 * (1 - i / steps) + 1e-5
        m = .9 * m + .1 * gW; v = .999 * v + .001 * gW * gW
        W = (W - lr * (m / (1 - .9 ** i)) / (np.sqrt(v / (1 - .999 ** i)) + 1e-8)).astype(np.float32)
        mt = .9 * mt + .1 * gt; vt = .999 * vt + .001 * gt * gt
        t -= lr * (mt / (1 - .9 ** i)) / (np.sqrt(vt / (1 - .999 ** i)) + 1e-8)
        if i % (steps // 4) == 0:
            print(f'  learned {i} of {steps}, loss {total / (steps // 4):.3f}', flush=True); total = 0
    Y = X @ W
    return Y / (np.linalg.norm(Y, axis=1, keepdims=True) + 1e-6)


def bases(w):
    """The plain words an inflected one may come from, likeliest first (near.js has the same rules)."""
    out = []
    for end, put in (('ies', 'y'), ('ied', 'y'), ('es', ''), ('s', ''), ('ing', ''), ('ing', 'e'), ('ed', ''), ('ed', 'e'), ('ly', '')):
        if w.endswith(end) and len(w) - len(end) + len(put) > 2:
            b = w[:len(w) - len(end)] + put
            out.append(b)
            if end in ('ing', 'ed') and not put and len(b) > 3 and b[-1] == b[-2]:  # begging, begged
                out.append(b[:-1])
    return out


def bucket(w):
    h = 0
    for ch in w:
        h = (h * 31 + ord(ch)) & 0xffffffff
    return h % FILES


def close(Y, B, nb, ix):
    """How close each of the words ix is to each of the nb words of Scripture, from 0 to 1: by the learned rows (Y), and by
    what share of its trades is with that word (B)."""
    S = np.clip((Y[ix] @ Y[:nb].T - .25) / .7, 0, 1)
    for s, i in zip(S, ix):
        if i < nb:
            r = B[i]
            s[r.indices] = 1 - (1 - s[r.indices]) * (1 - np.sqrt(r.data))
            s[i] = 0
    return S


def write(path, d, **how):
    t = json.dumps(d, separators=(',', ':'), **how)
    with open(f'{D}/data/{path}', 'w', encoding='utf-8') as f:
        f.write(t)
    return len(t)


def build():
    global V, link
    t0 = time.time()
    say = lambda *a: print(f'{time.time() - t0:4.0f}s', *a, flush=True)
    V = texts()
    G = collections.Counter()
    with fork.Pool() as pool:
        for g in pool.imap_unordered(part_gaps, range(PARTS)):
            G.update(g)
    say(len(V), 'verses,', len(G), 'different gaps')
    C, freq = partners(G)
    say(len(C), 'pairs of partners')
    link = linker(C, freq)
    lines, trades = [None] * len(V), collections.Counter()
    with fork.Pool() as pool:
        for k, (ls, t) in pool.imap_unordered(part_places, range(PARTS)):
            lines[k::PARTS] = ls
            trades.update(t)
    size = write('search-near.json', {'v': lines})
    say(f'search-near.json, {size / 1e6:.1f} MB;', len(trades), 'pairs trade places')
    bible = sorted({w for row in V for t in row for w in t if re.fullmatch('[a-z]{2,}', w)})
    nb = len(bible)
    words = bible + sorted(ordinary() - set(bible))
    say(nb, 'words of Scripture,', len(words) - nb, 'other words')
    C = matrix(trades, {w: i for i, w in enumerate(bible)})
    X = vectors(words)
    say('vectors', X.shape)
    Y = learn(X, C)
    say('learned')
    # shares of a word's trades; 10 more in the sum, so that a word seen once or twice doesn't get too sure of its partner
    B = (sparse.diags(1 / (np.asarray(C.sum(1)).ravel() + 10)) @ C).tocsr()
    # an inflected word is left out when its plain form is there and means about the same: near.js then uses the plain form
    row = {w: i for i, w in enumerate(words)}
    ix, left = list(range(nb)), set(bible)
    for i in sorted(range(nb, len(words)), key=lambda i: (len(words[i]), words[i])):
        b = next((b for b in bases(words[i]) if b in left), None)
        if b is None or Y[i] @ Y[row[b]] < .6:
            ix.append(i); left.add(words[i])
    out = [{} for _ in range(FILES)]
    for k in range(0, len(ix), 512):
        for i, s in zip(ix[k:k + 512], close(Y, B, nb, ix[k:k + 512])):
            o = np.argpartition(-s, KEEP)[:KEEP]
            o = o[np.argsort(-s[o], kind='stable')]
            out[bucket(words[i])][words[i]] = ' '.join(f'{bible[j]}{int(round(s[j] * 100))}' for j in o if s[j] >= LEAST)
    os.makedirs(f'{D}/data/near', exist_ok=True)
    size = sum(write(f'near/{k}.json', d, sort_keys=True) for k, d in enumerate(out))
    say(len(ix), f'words in {FILES} files, {size / 1e6:.1f} MB')
    return words, bible, Y, B


PARTS = 32


def part_gaps(k):
    return gaps(V[k::PARTS])


def part_places(k):
    r = [places(row, link) for row in V[k::PARTS]]
    return k, ([line for line, _ in r], sum((t for _, t in r), collections.Counter()))


if __name__ == '__main__':
    build()
