# Helpers for the rebuilt Based Camp articles (Daniel 2026-12-26: one main article, and one for each big argument).
# An article draws on many episodes, so every quote names its episode by a key of EPS. On top of bclib/common:
#   say(key, words, who)  a block quotation, linked to its place in the episode's transcript
#   inl(key, words)       a quotation inside a sentence
#   web(page, words, who) a block quotation of technopuritan.com (their questions and answers, or an episode that has no free audio)
#   S('Genesis 1:26-27', keep=[...]) a Scripture quote; only the footnotes whose opening words are in `keep` stay
# A section heading has quotation marks only when it is something wrong that they say; a heading that is Scripture has none (Daniel 2026-12-25).
# The words are copied from the transcripts, except where the audio plainly has another word (Daniel 2026-12-26: the quote follows what is
# said, and words= keeps the transcript's words for the link; the pairs are listed in HEARD in check.py). After building: clips.py (project files, basedcamp/articles/redo/) cuts the
# audio and writes bc_times.json and play_clips.json, and check.py there checks every quote, reference and link.
import os, re, sys, html as _h, json, unicodedata, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *
import bclib, common

EPS = {   # key: (transcript address, how the episode is named)
 'T0': ('tract-0-cultural-experimentation', 'Tract 0'),
 'T1': ('tract-1-building-an-abrahamic-faith', 'Tract 1'),
 'T2': ('tract-2-fertility-collapse-is-proof', 'Tract 2'),
 'T3': ('tract-3-the-three-faiths-that-exists', 'Tract 3'),
 'T4': ('tract-4-idolatry-is-worse-than-murder', 'Tract 4'),
 'T5': ('tract-5-mysticism-is-a-bigger-threat', 'Tract 5'),
 'T6': ('tract-6-why-we-believe-in-a-technopuritan', 'Tract 6'),
 'T7': ('tract-7-the-devil-the-heavenly-host', 'Tract 7'),
 'T8': ('tract-8-is-baalite-worship-being', 'Tract 8'),
 'T9': ('tract-9-a-god-of-the-gaps-is-a-god', 'Tract 9'),
 'T10': ('the-question-that-breaks-judaism', 'Tract 10'),
 'T12': ('we-need-more-sins-sins-rules-that', 'Tract 12'),
 'T13': ('sins-arent-equal-ranking-activities', 'Tract 13'),
 'T24': ('did-abraham-f-jews-through-child', 'Tract 24'),
 'cartoon': ('ai-movie-to-brainwash-our-kids-about', 'the cartoon “AI Movie to Brainwash Our Kids About History &amp; Religion”'),   # Daniel 2026-12-27: its YouTube title
 'evolution': ('how-evolution-proves-the-bible', '“How Evolution Proves the Bible”'),
 'atheism': ('a-novel-argument-against-atheism', '“A Novel Argument Against Atheism”'),
 'evola': ('julius-evola-and-super-fascism-the', '“Julius Evola and Super-Fascism”'),
 'haider': ('parenting-faith-and-the-future-with', 'with Sarah Haider'),
 'disgust': ('from-disgust-to-cringe-to-vitalism', '“From Disgust to Cringe to Vitalism”'),
 'elect': ('not-everyones-life-matters-our-religion', '“Not Everyone’s Life Matters”'),
 'align': ('is-religion-the-answer-to-ai-alignment', '“Is Religion the Answer to AI Alignment”'),
 'split': ('og-atheist-youtube-split-why-did', '“OG Atheist YouTube Split”'),
 'infants': ('new-science-men-should-raise-infants', '“New Science: Men Should Raise Infants”'),
 'trolling': ('the-left-discovers-trolling-trolling', '“The Left Discovers Trolling”'),
 'offices': ('roleplay-offices-with-fake-bosses', '“Roleplay Offices With Fake Bosses”'),
 'golden': ('the-islamic-golden-age-was-faked', '“The Islamic Golden Age Was Faked”'),
 'dating': ('bare-minimum-or-prince-treatment', '“New Trend: Boyfriends Acting Prissy”'),
 'conquest': ('the-conquistadors-did-not-go-far', '“The Conquistadors Did Not Go Far Enough”'),
 'numbers': ('genesis-random-numbers-map-directly', '“Genesis’ Random Numbers”'),
 'gay': ('updating-our-view-on-gay-is-it-a', '“Updating Our View On Gay”'),
 'mormons': ('wait-are-we-mormons', '“Wait, Are We Mormons???”'),
 'vetting': ('our-insane-religious-beliefs-vetting', '“Our (Insane) Religious Beliefs”'),
 'hippy': ('avoiding-hippy-nonsense-when-searching', '“Avoiding Hippy Nonsense”'),
 'leave': ('why-people-leave-their-religion-and', '“Why People Leave Their Religion”'),
 'sneako': ('sneako-vs-reality-muslim-convert', '“Sneako vs Reality”'),
 'voters': ('anti-blackjewishgay-voters-turned', '“Anti-Black/Jewish/Gay Voters”'),
 'islamists': ('are-islamists-freaking-out-over-western', '“Are Islamists Freaking Out”'),
 'paradox': ('which-religion-sounds-most-like-ai', '“The Mormon Paradox”'),
 'souls': ('rethinking-the-concept-of-souls', '“Rethinking the Concept of Souls”'),
 'muslim': ('muslim-heaven-is-way-more-psycho', '“Muslim Heaven Is WAY More Psycho Than You Think”'),
 'npc': ('does-genesis-argue-npcs-are-real', '“Does Genesis Argue NPCs Are Real?”'),
 'garden': ('the-adam-and-eve-story-does-not-say', '“The Adam & Eve Story Does Not Say What You Remember”'),
 'watchers': ('angelswatchersnephilim-are-they-an', '“Angels/Watchers/Nephilim”'),
 'backup': ('why-give-our-kids-a-backup-religion', '“Why Give Our Kids a Backup Religion”'),
 'conspiracy': ('one-conspiracy-explains-all-modern', '“One Conspiracy Explains All Modern Culture”'),
 'abortion': ('abortion-as-an-act-of-worship', '“Abortion: An Act of Urban Monoculture Worship”'),
 'bdsm': ('bdsm-catholicism-it-almost-happened', '“BDSM + Catholicism”'),
 'cross': ('how-did-a-torture-device-become-the', '“How Did A Torture Device Become the Dominant Christian Symbol?”'),
 'demons': ('we-created-demons-for-our-children', '“We Created Demons for Our Children”'),
 'sweden': ('swedens-pronatalism-fails-just-like', '“Sweden’s Pronatalism Fails”'),
 'alpine': ('new-trend-alpine-divorce-men-learn', '“New Trend: Alpine Divorce”'),
 'exorcism': ('exorcisms-up-10x-over-decade-were', '“Exorcisms Up 10X Over Decade”'),
 'noticing': ('the-noticing-intensifies-i-wish-i', '“The Noticing Intensifies”'),
 'rational': ('rationalist-civil-war-god-is-real', '“Rationalist Civil War”'),
 'gamers': ('everyone-is-wrong-about-pragmata', '“Everyone Is Wrong About Pragmata”'),
 'babies': ('whos-killing-more-babies-us-or-catholics', '“Who’s Killing More Babies”'),
 'obamacare': ('obamacare-is-subsidizing-orgies-yes', '“Obamacare is Subsidizing Orgies”'),
 'determinists': ('based-camp-19-can-determinists-believe', '“Can Determinists Believe in Free Will?”'),
 'midterms': ('midterms-became-a-referendum-on-the', '“Midterms Became a Referendum”'),
 'h3h3': ('h3h3s-biggest-mystery-who-was-watching', '“H3H3’s Biggest Mystery”'),
 'transhuman': ('the-mormon-transhumanist-movement', '“The Mormon Transhumanist Movement”'),
 'romance': ('romance-novels-wtf', '“Romance Novels WTF”'),
 'echo': ('how-online-echo-chambers-can-turn', '“How Online Echo Chambers Can Turn into Cults”'),
 'canada': ('should-canada-be-allowed-to-kill', '“Should Canada Be Allowed to Kill Homeless People?”'),
 'love': ('based-camp-the-evils-of-truth-and', '“The Evils of Truth and Love”'),
 'outbreed': ('is-the-right-wing-plan-to-outbreed', '“Is the Right Wing Plan to Outbreed the Left Realistic?”'),
 'peace': ('christianity-was-never-a-religion', '“Christianity Was Never a Religion of ‘Peace’”'),
 'lewis': ('cs-lewis-most-embarrassing-verse', '“C.S. Lewis’ ‘Most Embarrassing Verse’”'),
 'slavelaws': ('ancient-vs-biblical-slave-laws-which', '“Ancient vs. Biblical Slave Laws”'),
 'attracted': ('weird-data-same-sex-attracted-men', '“Weird Data: Same Sex Attracted Men Not Gay?”'),
 'reread': ('fapping-good-actually-read-the-bible', '“Read the Bible + Research”'),
 'aifaith': ('an-ai-started-a-religion-and-became', '“An AI Started a Religion”'),
 'godking': ('why-god-king-sam-altman-is-unlikely', '“Why God King Sam Altman is Unlikely”'),
 'tomboywife': ('the-bible-marry-a-tomboy-real-trad', '“The Bible: Marry A Tomboy”'),
 'gta': ('girls-gone-gta-what-women-do-when', '“Girls Gone GTA”'),
 'halloween': ('halloween-and-the-colonization-of', '“Halloween &amp; The Colonization of Christian Holidays”'),
 'fail': ('did-woke-20-already-fail-an-evolutionary', '“Did Woke 2.0 Already Fail?”'),
 'literature': ('the-girl-gooner-apocalypse-is-a-good', '“The Girl Gooner Apocalypse”'),
 'technology': ('the-technology-behind-the-soul-mysticism', '“The Technology Behind the Soul”'),
 'stark': ('early-christian-growth-was-it-actually', '“Early Christian Growth”'),
 'predictive': ('are-we-just-advanced-predictive-models', '“Are We Just Advanced Predictive Models?”'),
 'selfact': ('how-self-actualization-destroyed', '“How Self-Actualization Destroyed Western Civilization”'),
 'xray': ('ai-gives-men-x-ray-glasses-how-will', '“AI Gives Men X-Ray Glasses”'),
}
def _norm(t): return re.sub(r'\s+', ' ', unicodedata.normalize('NFC', t)).strip()
def _frag(words):
    """The end of a link that scrolls to the words: a long quote is found by its first and last words."""
    if isinstance(words, tuple): return words
    w = words.split(' ')
    return words if len(w) <= 12 else (' '.join(w[:6]), ' '.join(w[-6:]))
def say(key, text, who='Malcolm Collins', words=None):
    slug, name = EPS[key]; episode(slug)
    label = ', '.join(x for x in (who, name, 'Based Camp') if x)
    return f'<blockquote class="tp"><p>{text} (<a href="{at(_frag(words or text))}">{label}</a>)</p></blockquote>'
def inl(key, text, words=None):
    episode(EPS[key][0])
    return f'"<a href="{at(_frag(words or text))}">{text}</a>"'
def AS(page, sec, name): return f'<a href="../../atc/{page}/#{sec}">{name}</a>'   # a section of one of Darwin's articles
def ep(key, text): return f'<a href="https://basedcamppodcast.substack.com/p/{EPS[key][0]}">{text}</a>'
TP = 'https://technopuritan.com/'
# Episodes without free audio are quoted from the transcripts on their website.
SUPP = 'technopuritan-supplemental/'
T31 = (SUPP + '146-why-we-dont-believe-in-the-trinity-christ-as-gods-son-or-2/', 'Tract 31, technopuritan.com')
T94 = (SUPP + '149-christianitys-atonement-problem-and-a-better-answer-episode/', '“Christianity’s Atonement Problem,” technopuritan.com')
T26 = (SUPP + '131-which-books-of-the-new-testament-are-the-most-and-least-2/', 'Tract 26, technopuritan.com')
T67 = (SUPP + '87-can-one-intentionally-build-a-religion-episode-transcript/', '“Can One Intentionally Build a Religion?” technopuritan.com')
TELL = ('four-tellings/', '“Four Tellings,” technopuritan.com')   # their page of research behind Tract 26
T27 = (SUPP + '134-miracles-virgin-birth-nah-were-here-for-jesus-teachings-2/', 'Tract 27, technopuritan.com')
def _tp(page, words):
    f = _frag(words); f = f if isinstance(f, tuple) else (f,)
    return TP + page + '#:~:text=' + ','.join(urllib.parse.quote(x, safe='') for x in f)
def web(page, text, label, words=None):
    return f'<blockquote class="tp"><p>{text} (<a href="{_tp(page, words or text)}">{label}</a>)</p></blockquote>'
def webi(page, text, words=None): return f'"<a href="{_tp(page, words or text)}">{text}</a>"'

def S(ref, keep=(), label=None):
    """A Scripture quote from Darwin's translation where he has the book, otherwise Claude's rendering."""
    b, c, a, z = re.match(r'(.*) (\d+):(\d+)(?:-(\d+))?$', ref).groups()
    b2 = 'Psalms' if b == 'Psalm' else b; c, a, z = int(c), int(a), int(z or a)
    n0 = len(common.ALL_NOTES); keep = [_norm(k) for k in keep]
    if b2 in ed.SLUG: q = darwin(b2, c, a, z, ref=label or ref)
    else: q = rendering('', b2, c, a, ref)
    left = []
    for li in common.ALL_NOTES[n0:]:
        n = re.match(r'<li id="n-(\d+)"', li).group(1)
        t = _norm(_h.unescape(re.sub(r'<[^>]+>', '', re.sub(r'^<li[^>]*><a.*?</a>', '', li))))
        if any(t.startswith(k) for k in keep): left.append(li)
        else: q = re.sub(rf'(</b>)?<sup class="fn"><a href="#n-{n}" id="r-{n}">[ivxlcdm]+</a></sup>(<b>)?',
                         lambda m: '' if m.group(1) and m.group(2) else (m.group(1) or m.group(2) or ''), q)
    got = [k for k in keep if any(_norm(_h.unescape(re.sub(r'<[^>]+>', '', re.sub(r'^<li[^>]*><a.*?</a>', '', li)))).startswith(k) for li in left)]
    assert len(got) == len(keep), (ref, 'no such footnote', [k for k in keep if k not in got])
    common.ALL_NOTES[n0:] = left
    q = re.sub(r'<b>\s*</b>', ' ', q)
    assert q.count('<b>') == q.count('</b>'), (ref, q)
    return q

def own(html):
    """A footnote of the article's own, not on a quoted verse. Its marker goes after punctuation."""
    common.NOTE_ID[0] += 1; n = common.NOTE_ID[0]; k = common.roman(n)
    common.ALL_NOTES.append(f'<li id="n-{n}"><a class="n" href="#r-{n}">{k}</a><div><p data-own="1">{linkify(html)}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{n}" id="r-{n}">{k}</a></sup>'
def llm_note():
    """Daniel 2026-12-25: our own words say "LLM", not "AI", with one footnote at the article's first use. Quotations keep "AI"."""
    return own('LLM (pronounced "lem") is short for "large language model," the kind of program Claude is. This article says "LLM" where most would say "AI," '
               'because "AI" covers many other kinds of programs too, and it has negative connotations. The quotations keep the speakers\' own word.')

QUOTES = 'Each quotation links to the place in the transcript where it is found, and the button beside it plays the words as they were spoken.'
HOW = 'The rest of what they teach is answered in <a href="../deus-ex-machina/">Deus Ex Machina</a>. ' + QUOTES
# Articles that quote a verse in another version and say so in a footnote (where one of them reads a verse aloud, it stands
# in his words). Daniel 2026-12-30: "the unless otherwise noted only needs to go on pages that actually have such a note".
OTHER_VERSION = {'resist-the-devil', 'do-not-add', 'by-grace', 'being-tested', 'deus-ex-machina', 'our-sins'}
def done(name, title, short, sub):
    common.write('basedcamp/' + name, title, "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish", short,
                 'Written by Claude for God\'s Holy Word, December 2026. Scripture' + (', unless otherwise noted,' if name in OTHER_VERSION else '') + ' from Darwin Fish\'s translation where it exists, otherwise Claude\'s rendering; '
                 'a footnote is kept only where it bears on the point. Quotations of <i>Based Camp</i> from its own transcripts, and of Techno-Puritanism from '
                 '<a href="https://technopuritan.com/">technopuritan.com</a>.', sub=sub)
    p = f'{common.ROOT}/claude/basedcamp/{name}/index.html'
    s = linkify(open(p, encoding='utf-8').read()).replace('"../../', '"../../../').replace('"@@C/', '"../../').replace('"@@BC/', '"../')
    s = s.replace('"../../../../', '"../../../')   # links that already stood at this depth
    open(p, 'w', encoding='utf-8').write(s)
