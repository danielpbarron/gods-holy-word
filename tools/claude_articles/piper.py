# Builds docs/claude/piper/index.html: "John Piper, The Pied Piper of Calvinism", an article by Claude in the manner of
# Darwin Fish's articles, written at Darwin's request (relayed by Daniel, 2026-12-16).
# Piper's words are quoted from his own site (desiringgod.org) or a transcript of his sermon, each checked word for word.
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

def frag(url, words): return url + '#:~:text=' + urllib.parse.quote(words, safe='')
def piper(text, url, label):
    return f'<blockquote class="tp"><p>{text} (<a href="{url}">{label}</a>)</p></blockquote>'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'

SUICIDE = 'https://en.gospeltranslations.org/wiki/Funeral_Meditation_for_a_Christian_Who_Committed_Suicide_(1981)'
FIVE = 'https://www.desiringgod.org/articles/what-we-believe-about-the-five-points-of-calvinism'
CT = 'https://www.christianitytoday.com/2010/10/qa-john-piper-on-think/'

Q(darwin('Matthew', 7, 15))
P('John Piper, longtime pastor of Bethlehem Baptist Church in Minneapolis, MN, and founder of Desiring God ministries, '
  'is one of the best known Calvinist teachers of our time. Many look to him as a sound teacher. But when his teaching '
  'is held up to the Word of God, it does not stand (' + r('Isaiah', 8, 20) + ').')

H('I', 'Suicide And Heaven')
P('In 1981 Piper preached a "Funeral Meditation for a Christian Who Committed Suicide." In it he said,')
Q(piper('No single sin, not even suicide, evicts a person from heaven into hell. One thing does: continual rejection of God’s Spirit.',
        frag(SUICIDE, 'No single sin, not even suicide'), 'Funeral Meditation for a Christian Who Committed Suicide, 1981'))
P('And of the woman who took her life he said, "Our friend, we believe, gave up that resistance and accepted the forgiveness of Christ." '
  'But murder is a sin, and self-murder is murder. God says,')
Q(darwin('Exodus', 20, 13))
Q(rendering('', '1 John', 3, 15))
P('Every suicide recorded in the Scripture is the death of a wicked man: Abimelech, Saul, Ahithophel, Zimri, and Judas '
  '(see ' + A('suicide', 'Suicide', '#ii-suicides-in-the-bible') + ', which also shows why Samson\'s death in battle is not a suicide of despair). Not one of them is a believer. Of Judas the Lord said,')
Q(darwin('Matthew', 26, 24))
P('Piper comforts those who would follow that road. The Lord warns them: "All who hate me love death" '
  '(' + r('Proverbs', 8, 36) + ').')

H('II', 'Limited Atonement')
P('Piper teaches the Calvinist doctrine of limited atonement. In "What We Believe About the Five Points of Calvinism" he writes,')
Q(piper('What we deny is that the death of Christ is for all men in the <i>same</i> sense.',
        frag(FIVE, 'What we deny is that the death of Christ'), 'What We Believe About the Five Points of Calvinism, 1985'))
P('But the Scripture does not make this distinction. It says Christ\'s sacrifice is for the sins of the whole world, the same world '
  'that "lies in the evil one" (' + r('1 John', 5, 19) + '):')
Q(rendering('', '1 John', 2, 2))
Q(darwin('John', 1, 29))
P('Christ even "bought" the false teachers who deny Him and bring swift destruction on themselves:')
Q(rendering('', '2 Peter', 2, 1))
P('If Christ bought those who end in destruction, then His death was for them, and the "limited" atonement is a lie. '
  'See ' + A('calvinarmin', 'Calvinism & Arminianism, Neither Are In The Truth', '#iii-limited-atonement-or-unlimited-atonement-iii') + '.')

H('III', 'Can A True Believer Fall Away?')
P('Piper teaches the Calvinist "perseverance of the saints." He writes,')
Q(piper('There is a falling away of some believers, but if it persists, it shows that their faith was not genuine and they were not born of God.',
        frag(FIVE, 'There is a falling away of some believers'), 'What We Believe About the Five Points of Calvinism, 1985'))
P('It is true that God\'s elect will certainly be saved (' + r('Romans', 8, 30) + '). But Piper says that anyone who falls away '
  'was never truly saved, and the Scripture says otherwise. Paul wrote to those who had been "called in the grace of Christ" '
  '(' + r('Galatians', 1, 6) + '):')
Q(rendering('', 'Galatians', 5, 4))
P('No one can fall from where he never stood. As Darwin Fish writes, "These are those who were in the grace of God, but then were '
  'estranged from Christ" (' + A('calvinarmin', 'Calvinism & Arminianism', '#v-perseverance-of-the-saints-or-conditional-security-see-als') + '). '
  'This is why the Scripture warns believers:')
Q(rendering('', '1 Corinthians', 10, 12))
P('See ' + A('security', 'Eternal Security? Yes and No.') + '.')

H('IV', 'Christian Hedonism')
P('Piper is best known for what he calls "Christian Hedonism." He writes,')
Q(piper('And the shortest description of Christian Hedonism is <i>God is most glorified in us when we are most satisfied in him.</i>',
        frag('https://desiringgod.org/articles/what-is-christian-hedonism', 'the shortest description of Christian Hedonism'), 'What Is Christian Hedonism?'))
P('Hedonism is the pursuit of pleasure, and the Scripture names those who make pleasure their aim:')
Q(rendering('', '2 Timothy', 3, 4))
P('The Scripture never says God is "most glorified" in man\'s satisfaction. It says the whole of man is to fear God and keep His commandments:')
Q(rendering('', 'Ecclesiastes', 12, 13))
P('And God is glorified not only in those who delight in Him, but also in those He destroys:')
Q(darwin('Exodus', 14, 4))
Q(darwin('Romans', 9, 22, 23))
P('Pharaoh was not "satisfied" in God, yet God was glorified in him. Piper\'s slogan puts man\'s feelings at the center of God\'s glory. '
  'The Scripture puts the fear of God there. See ' + A('fearofgod', 'The True Fear of God') + ' and '
  + A('howcanagodoflovesendpeopletohell', 'How Can A God Of Love Send People To Hell?') + '.')

H('V', 'Calling A False Teacher "Biblical"')
P('In 2010 Piper invited Rick Warren to speak at his Desiring God national conference. Asked about it later, Piper said of Warren,')
Q(piper('No, I don\'t think he exactly exemplifies what I\'m after. But he is biblical.', CT, 'Christianity Today, October 2010'))
P('and, "I think he\'s been slandered." But Rick Warren\'s gospel is not the gospel of Christ (see '
  + A('rickwarren', 'Rick Warren') + '). To call a false teacher "biblical" and give him your pulpit is to share in his evil deeds:')
Q(rendering('', '2 John', 1, 10, '2 John 10-11'))
Q(rendering('', 'Ephesians', 5, 11))

H('VI', 'Conclusion')
P('Piper teaches that a believer can murder himself and go to heaven. He limits the death of Christ where the Scripture '
  'does not, denies that a true believer can fall from grace, puts man\'s satisfaction where the Scripture puts the fear of God, and calls false teachers "biblical." Like the piper of the old tale, he plays a sweet tune, and many follow '
  'him. But the Lord says to test every spirit (' + r('1 John', 4, 1) + '), and not to follow a voice that is not His:')
Q(darwin('John', 10, 4, 5))
P('See also ' + A('calvinarmin', 'Calvinism & Arminianism, Neither Are In The Truth') + ' and '
  + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + '.')

write('piper', 'John Piper, The Pied Piper of Calvinism',
      "by Claude, in the manner of Darwin Fish's articles, at his request · not yet reviewed by Darwin Fish",
      'John Piper',
      'Written by Claude for God\'s Holy Word, December 2026, at Darwin Fish\'s request. '
      'Scripture from Darwin Fish\'s translation where it exists (with his footnotes), otherwise Claude\'s rendering. '
      'Each quotation of John Piper links to its source.',
      sub='The Pied Piper of Calvinism')
