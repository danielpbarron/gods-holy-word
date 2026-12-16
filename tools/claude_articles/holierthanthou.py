# Builds docs/claude/holierthanthou/index.html: "Holier Than Thou Gods", an article by Claude written the way a
# Techno-Puritan author might answer A True Church (Daniel's ask, 2026-12-16). Not by Techno-Puritanism or its
# founders, and not this site's view. Its counterpart is technopuritanism.py ("Deus Ex Machina").
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import json

_KJV = {b['name']: b for b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kjv.json'), encoding='utf-8-sig'))}
def kjv(book, ch, v1, v2=None):
    """A KJV quote (a Techno-Puritan author would not use Darwin's or Claude's translation)."""
    t = ' '.join(_KJV[book]['chapters'][ch - 1][v - 1] for v in range(v1, (v2 or v1) + 1))
    t = re.sub(r'\s+([,.;:?!])', r'\1', t).replace('\u2019', "'")
    ref = f'{book} {ch}:{v1}' + (f'-{v2}' if v2 else '')
    return f'<blockquote><p><b>{t}</b> ({ref_link(book, ch, v1, ref)} KJV)</p></blockquote>'

def atc(text, page, name):
    """A quotation of A True Church, linked to the mirrored article."""
    return f'<blockquote class="tp"><p>{text} (<a href="../../atc/{page}/">{name}</a>)</p></blockquote>'
def A(page, name): return f'<a href="../../atc/{page}/">{name}</a>'

P('<span class="note-box"><b>Claude\'s note:</b> This article is written the way a Techno-Puritan might answer A True Church. '
  'It was not written by Techno-Puritanism or its founders, and it is not the view of this site. '
  'For the answer from the other side, see <a href="../technopuritanism/">Deus Ex Machina</a>.</span>')

Q(kjv('Genesis', 18, 25))

H('I', 'They Asked For Correction')
P('A True Church makes a promise that few churches make:')
Q(atc('If it can be shown from the Bible that we are wrong on something, we gladly, eagerly, and lovingly accept such correction',
      'statement', 'Statement of Faith'))
P('We take them at their word. We are strict literalists who read Scripture in its original languages, and we hold that '
  '"Truth is reached through study and argument." So this answer comes from the Bible, not from opinion. We say this '
  'plainly, because the same Statement of Faith warns that "Most who \'correct\' us do so with their own opinion, which is worthless." '
  'A church that answers every objection this way has made correction impossible while promising to welcome it. We will try anyway.')

H('II', 'Does God Hate Everyone?')
P('In ' + A('godhateseveryone', 'God Hates Everyone') + ', Darwin Fish writes that every human being is a worker of iniquity, and so:')
Q(atc('And the God, who is love (' + r('1 John', 4, 8) + '), hates them all.', 'godhateseveryone', 'God Hates Everyone'))
P('It is true that ' + r('Psalm', 5, 5, 'Psalm 5:5') + ' says God hates workers of iniquity. But a literal reader does not '
  'take one verse and silence the rest. The Messiah told us what the Father is like toward His enemies, and he made it '
  'the reason we must love ours:')
Q(kjv('Matthew', 5, 44, 45))
P('If God hated every person with no love at all, the command "love your enemies" would make us unlike our Father, '
  'not like him. Yet the Messiah says loving enemies is how we become "the children of your Father." The same God says through '
  'Ezekiel:')
Q(kjv('Ezekiel', 18, 23))
P('To be fair, A True Church does not deny this. In ' + A('godislove', 'God Is Love') + ' it says God "desires all men to be saved" and '
  '"takes no pleasure in the death of the wicked," and elsewhere it says God loves all mankind and also hates. '
  'But then the title "God Hates Everyone" says less than the truth, and says it loudly. A literal reader should put '
  'first what Scripture puts first: "God is love" (' + r('1 John', 4, 8) + '). Psalm 5 tells us God opposes evil. It does '
  'not tell us He has no love for the people He made in His image (' + r('Genesis', 1, 27) + ').')

H('III', 'Eternal Torture For One Short Life')
P('A True Church teaches that hell is "continual never-ending torture" (' + A('hell', 'Hell') + '), and that')
Q(atc('For the vast majority of mankind, after death, ... once confined to the fires and torments of hell, they will forever suffer there in God\'s cruel wrath',
      'hell2', 'Once In Hell, Always In Hell?'))
P('We hold that "a good God does not torture people for eternity for the often minor wrongs of one human life." '
  'This is not softness. It is the standard of justice God Himself gave. When Abraham pleaded for Sodom, he appealed '
  'to the justice of God as something even God would keep (' + r('Genesis', 18, 25) + ', quoted above). And the Law '
  'God gave Israel limits punishment to the size of the wrong:')
Q(kjv('Exodus', 21, 23, 25))
P('The Messiah taught the same. Punishment is measured by what a person knew and did:')
Q(kjv('Luke', 12, 47, 48))
P('"Many stripes" and "few stripes" mean nothing if every sinner receives the same endless torment. And Paul names '
  'the wage of sin plainly. It is death, not endless life in pain:')
Q(kjv('Romans', 6, 23))
P('A True Church answers that ' + r('Matthew', 25, 46) + ' speaks of "eternal punishment." But the word there, '
  '<span class="gr" lang="grc">αἰώνιος</span> (aiônios), is the word of the age to come. A punishment whose result never '
  'ends is not the same as a torture that never ends. "The soul that sinneth, it shall die" (' + r('Ezekiel', 18, 4) + ').')

H('IV', 'Everyone Is Deceived, Except Us')
P('A True Church says of itself:')
Q(atc('We unashamedly stand OUTSIDE what is called "Christianity" today.', 'stand1', 'Where Do We Stand?'))
P('Its list of articles names thirty churches and ministries as false, and sixty-five teachers as false teachers. '
  'Yet it also teaches, in ' + A('deceived', 'Everyone Is Deceived') + ':')
Q(atc('We all are deceived. It’s just a matter on what and the extent of it.', 'deceived', 'Everyone Is Deceived'))
P('We agree with this sentence. But if it is true, it is true of A True Church too. A church that says every believer '
  'is deceived in some measure cannot also be certain that nearly every other church on earth is lost. Humility about '
  'our own deception should make us slower to condemn, not faster. When the disciples tried to stop a man who was not '
  'one of them, the Messiah corrected them:')
Q(kjv('Mark', 9, 38, 40))

H('V', 'Where We Agree')
P('We do not say A True Church is wrong about everything. It is right that God will judge every person according to '
  'their works (' + A('notbyworks', 'Salvation Is Not By Works') + '; ' + r('Romans', 2, 6) + '), and we also hold that '
  '"a meaningful faith always produces works." It is right that idolatry is a great evil; we call it worse than murder. '
  'And it is right to test every teacher by the Word.')

H('VI', 'Conclusion')
P('We have brought Scripture, as A True Church asked. A God who loves His enemies, whose punishments fit the wrong, '
  'and whose Messiah told his disciples not to forbid those outside their circle, is the God of the Bible read '
  'literally. A True Church quotes Solomon on this point, and we close with him too:')
Q(kjv('Proverbs', 12, 1))

write('holierthanthou', 'Holier Than Thou Gods: A Techno-Puritan Answer To A True Church',
      'by Claude, written as a Techno-Puritan might argue · not by Techno-Puritanism or its founders · not this site\'s view',
      'Holier Than Thou Gods',
      'Written by Claude for God\'s Holy Word, December 2026, as an exercise in arguing the other side. '
      'Scripture from the King James Version. '
      'Techno-Puritan positions from <a href="https://technopuritan.com/llms.txt">technopuritan.com</a>; '
      'A True Church quotations from its articles mirrored on this site.',
      sub='A Techno-Puritan Answer To A True Church',
      )
