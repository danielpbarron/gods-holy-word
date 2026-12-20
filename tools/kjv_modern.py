# A rough "KJV in modern English" word list for the search's "Did you mean this verse?" matching
# (Daniel 2026-12-20: he often remembers verses in modern wording close to the KJV's). It takes the
# words of a KJV verse and adds the everyday modern words a reader would likely type instead:
# thee/thou -> you, hath -> has, saith -> says, -eth -> -s, -est -> plain verb, and a list of old words
# with their common modern ones. Built from general English usage, not from any modern translation.
# Only adds words (the KJV word stays), so it can make extra matches but never lose one.

# whole-word replacements: old word -> modern words
WORDS = {
    'thee': 'you', 'thou': 'you', 'ye': 'you', 'thy': 'your', 'thine': 'your yours', 'thyself': 'yourself',
    'yourselves': 'yourselves', 'mine': 'my', 'art': 'are', 'wilt': 'will', 'shalt': 'shall', 'hast': 'have',
    'hath': 'has', 'dost': 'do', 'doth': 'does', 'doeth': 'does', 'didst': 'did', 'wast': 'were', 'wert': 'were',
    'canst': 'can', 'couldest': 'could', 'wouldest': 'would', 'shouldest': 'should', 'mayest': 'may',
    'mightest': 'might', 'saith': 'says said', 'sayest': 'say', 'spake': 'spoke', 'sware': 'swore', 'brake': 'broke',
    'bare': 'bore', 'gat': 'got', 'clave': 'clung', 'begat': 'begot fathered', 'drave': 'drove', 'slew': 'killed',
    'slay': 'kill', 'slain': 'killed', 'unto': 'to', 'whither': 'where', 'whence': 'where from', 'thence': 'there from',
    'hither': 'here', 'thither': 'there', 'wherefore': 'why therefore', 'yea': 'yes indeed', 'nay': 'no',
    'behold': 'look see', 'lo': 'look see', 'ass': 'donkey', 'asses': 'donkeys', 'charity': 'love', 'ghost': 'spirit',
    'meat': 'food', 'quick': 'living alive', 'quicken': 'revive', 'quickened': 'made alive', 'corn': 'grain',
    'raiment': 'clothing clothes garments', 'apparel': 'clothing clothes', 'wot': 'know', 'wist': 'knew',
    'trow': 'think', 'sore': 'greatly severely', 'verily': 'truly assuredly', 'peradventure': 'perhaps',
    'howbeit': 'however', 'albeit': 'although', 'ere': 'before', 'afore': 'before', 'aforetime': 'before',
    'anon': 'immediately', 'straightway': 'immediately', 'forthwith': 'immediately', 'nigh': 'near', 'kine': 'cows',
    'twain': 'two', 'asunder': 'apart', 'aught': 'anything', 'ought': 'anything', 'naught': 'nothing',
    'nought': 'nothing', 'shew': 'show', 'shewed': 'showed', 'shewn': 'shown', 'sheweth': 'shows', 'holpen': 'helped',
    'durst': 'dared', 'bewray': 'betray', 'leasing': 'lying lies', 'conversation': 'conduct',
    'prevent': 'precede', 'suffer': 'allow permit let', 'suffered': 'allowed permitted let', 'hearken': 'listen heed',
    'hearkened': 'listened heeded', 'hearkeneth': 'listens', 'firmament': 'expanse sky', 'staves': 'staffs poles',
    'tarry': 'stay wait', 'tarried': 'stayed waited', 'wroth': 'angry', 'travail': 'labor pain', 'publican': 'tax collector',
    'publicans': 'tax collectors', 'scrip': 'bag', 'devils': 'demons', 'damnation': 'condemnation',
    'astonied': 'astonished', 'hungred': 'hungry', 'countenance': 'face', 'victuals': 'food provisions',
    'whosoever': 'whoever', 'whatsoever': 'whatever', 'whoso': 'whoever', 'whomsoever': 'whomever',
    'wheresoever': 'wherever', 'thereof': 'of it', 'therein': 'in it', 'thereon': 'on it', 'wherein': 'in which',
    'whereof': 'of which', 'wherewith': 'with which', 'brethren': 'brothers', 'firstborn': 'firstborn',
    'sith': 'since', 'an': 'a', 'mammon': 'money wealth', 'bowels': 'heart compassion', 'reins': 'heart mind',
    'concupiscence': 'desire lust', 'lasciviousness': 'lewdness', 'superfluity': 'abundance', 'chambering': 'lewdness',
    'wantonness': 'lust', 'divers': 'various', 'sundry': 'various', 'vex': 'trouble', 'vexed': 'troubled',
    'let': 'hinder', 'letteth': 'restrains', 'carriage': 'baggage', 'apothecary': 'perfumer', 'shambles': 'market',
    'candlestick': 'lampstand', 'candlesticks': 'lampstands', 'candle': 'lamp', 'strait': 'narrow', 'straitened': 'restricted',
    'wax': 'grow become', 'waxed': 'grew became', 'waxen': 'grown become', 'bruit': 'news report', 'babe': 'baby',
    'babes': 'babies', 'sup': 'eat dine', 'supped': 'ate', 'tidings': 'news', 'cleave': 'cling hold',
    'cleaveth': 'clings', 'abide': 'stay remain', 'abode': 'stayed remained', 'abideth': 'remains stays',
    'graven': 'carved', 'molten': 'cast', 'oft': 'often', 'oftentimes': 'often', 'withal': 'also with',
    'yonder': 'there', 'kinsman': 'relative', 'kinsfolk': 'relatives', 'kindred': 'relatives family', 'harlot': 'prostitute',
    'whoredom': 'prostitution harlotry', 'whoredoms': 'harlotries', 'bondman': 'slave servant', 'bondmen': 'slaves servants',
    'bondmaid': 'female slave', 'handmaid': 'maidservant', 'maidservant': 'maidservant', 'manservant': 'male servant',
    'mete': 'measure', 'meted': 'measured', 'bewail': 'mourn', 'besought': 'begged pleaded', 'beseech': 'beg plead urge',
    'smite': 'strike', 'smote': 'struck', 'smitten': 'struck', 'spoil': 'plunder', 'spoiled': 'plundered',
    'sodomites': 'perverted persons', 'stripling': 'young man', 'swaddling': 'swaddling', 'swine': 'pigs',
    'thrice': 'three times', 'twelvemonth': 'year', 'wise': 'way', 'jot': 'letter',
}


def variants(w):
    out = set(WORDS.get(w, '').split())
    n = len(w)
    if n > 4 and w.endswith('eth'):  # loveth -> loves, walketh -> walks, runneth -> runs, goeth -> goes
        b = w[:-3]
        out |= {b + 's', b + 'es', b + 'e'}
        if len(b) > 2 and b[-1] == b[-2]:
            out.add(b[:-1] + 's')
        if b.endswith('i'):
            out.add(b[:-1] + 'ies')  # crieth -> cries
    if n > 5 and w.endswith('est'):  # knowest -> know, lovest -> love
        b = w[:-3]
        out |= {b, b + 'e'}
        if len(b) > 2 and b[-1] == b[-2]:
            out.add(b[:-1])
    if n > 6 and w.endswith('edst'):  # lovedst -> loved
        out.add(w[:-2])
    return out


def modern(words):
    """the KJV verse's words plus likely modern words for them"""
    out = set(words)
    for w in words:
        out |= variants(w)
    return out
