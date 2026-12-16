# Legacy font -> Unicode converters
import re, unicodedata
HEB_CONS = {
 'a':'א','b':'ב','B':'בּ','g':'ג','G':'גּ','d':'ד','D':'דּ','h':'ה','H':'הּ','w':'ו','W':'וּ','z':'ז','Z':'זּ',
 'j':'ח','f':'ט','F':'טּ','y':'י','Y':'יּ','k':'כ','K':'כּ','J':'ךְ','ò':'ךָ','l':'ל','L':'לּ','m':'מ','M':'מּ',
 'µ':'ם','n':'נ','N':'נּ','÷':'ן','s':'ס','S':'סּ','[':'ע','p':'פ','P':'פּ','¹':'ף','x':'צ','X':'צּ','Å':'ץ',
 'q':'ק','Q':'קּ','r':'ר','v':'שׁ','V':'שּׁ','c':'שׂ','C':'שּׂ','t':'ת','T':'תּ','/':'וֹ','\x8d':'ש',
}
HEB_MARK = {
 ']':'ְ','Ò':'ְ', 'i':'ִ','I':'ִ', 'e':'ֵ','E':'ֵ','«':'ֵ',
 ',':'ֶ','<':'ֶ','²':'ֶ', "'":'ַ','"':'ַ','¾':'ַ',
 ';':'ָ',':':'ָ','É':'ָ', 'o':'ֹ','œ':'ֹ','¿':'ֹ','O':'ֹ',
 'u':'ֻ','U':'ֻ','¬':'ֻ', '}':'ֲ','Ô':'ֱ','Õ':'ֳ',
}
HEB_OTHER = {'A':'־'}
def heb_tokens(s):
    """split visual string into clusters (consonant + following marks)"""
    cl = []
    for ch in s:
        if ch in HEB_MARK:
            if cl and cl[-1][0] not in (' ',):
                cl[-1][1].append(HEB_MARK[ch])
            else:
                cl.append(['', [HEB_MARK[ch]]])
        elif ch in HEB_CONS:
            cl.append([HEB_CONS[ch], []])
        elif ch in HEB_OTHER:
            cl.append([HEB_OTHER[ch], []])
        else:
            cl.append([ch, []])
    return cl
def order_marks(base, marks):
    # put dagesh/shin dots (already in base) then vowels; NFC-ish canonical order handled by unicodedata
    return unicodedata.normalize('NFC', base + ''.join(marks)) if base else ''.join(marks)
def heb(s):
    """convert a visual-order HebraicaII string to logical Unicode"""
    cl = heb_tokens(s)
    out = []
    for base, marks in reversed(cl):
        if base in ('(', ')'):
            base = {'(':')', ')':'('}[base]
        out.append(base + ''.join(marks))
    t = ''.join(out)
    # holem before vav with no vowel -> holem-vav
    return unicodedata.normalize('NFC', t)

# OLBGRK (Online Bible Greek): y = θ, q = ψ (Darwin's notes write θεός as "yeov", παρθένος as "paryenov")
GRK = {'a':'α','b':'β','g':'γ','d':'δ','e':'ε','z':'ζ','h':'η','y':'θ','i':'ι','k':'κ','l':'λ','m':'μ','n':'ν',
 'x':'ξ','o':'ο','p':'π','r':'ρ','s':'σ','v':'ς','j':'ς','t':'τ','u':'υ','f':'φ','c':'χ','q':'ψ','w':'ω'}
def grk(s, table=None):
    table = table or GRK
    out = []
    for i, ch in enumerate(s):
        lo = ch.lower()
        if lo in table:
            g = table[lo]
            if ch.isupper(): g = g.upper() if g != 'ς' else 'Σ'
            out.append(g)
        else:
            out.append(ch)
    t = ''.join(out)
    # final sigma fix: σ at word end -> ς
    t = re.sub(r'σ(?![α-ωά-ώἀ-ῼ])', 'ς', t)
    return t
GRAECA = dict(GRK); GRAECA.update({'q':'θ','c':'χ','x':'ξ','y':'ψ','w':'ω','h':'η','u':'υ'})
def graeca(s):
    # GraecaII really does use q = θ and y = ψ
    return grk(s, GRAECA)

HEB_RE = re.compile(r'[֐-׿יִ-ﭏ]')
def visual_heb_unicode(s):
    """Unicode Hebrew extracted in visual (LTR) order from a font whose marks are unrecoverable: drop dup zero-width marks handled upstream; reverse"""
    return s[::-1]
