# Builds docs/claude/piper/index.html: "John Piper, The Pied Piper of Calvinism", an article by Claude in the manner of
# Darwin Fish's articles, written at Darwin's request (relayed by Daniel, 2026-12-16).
# Piper's words are quoted from his own site (desiringgod.org) or a transcript of his sermon, each checked word for word.
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

# footnotes on Greek/Hebrew wording or manuscript readings that do not bear on the article's points
DROP.update({1, 5, 10, 11, 12, 13, 14, 17})

def frag(url, words): return url + '#:~:text=' + urllib.parse.quote(words, safe='')
def piper(text, url, label):
    return f'<blockquote class="tp"><p>{text} (<a href="{url}">{label}</a>)</p></blockquote>'
def own_note(html):
    """A footnote of the article's own (not on a quoted verse); it joins the list at the end and is always kept."""
    NOTE_ID[0] += 1; nid = NOTE_ID[0]
    ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p data-own="1">{html}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup>'
# Byline date = the article's last update (Daniel 2026-12-20). Change it whenever the article's text changes.
UPDATED = 'December 29, 2026'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'

SUICIDE = 'https://en.gospeltranslations.org/wiki/Funeral_Meditation_for_a_Christian_Who_Committed_Suicide_(1981)'
FIVE = 'https://www.desiringgod.org/articles/what-we-believe-about-the-five-points-of-calvinism'
CT = 'https://www.christianitytoday.com/2010/10/qa-john-piper-on-think/'
PROPH = 'https://www.desiringgod.org/messages/the-authority-and-nature-of-the-gift-of-prophecy'

Q(darwin('Matthew', 7, 15))
BBC = 'https://bethlehem.church/'
DG = 'https://www.desiringgod.org/'
P('John Piper, longtime pastor of <a href="' + BBC + '">Bethlehem Baptist Church</a> in Minneapolis, MN,' + own_note('The website is that of Bethlehem Baptist Church, 720 13th Avenue South, Minneapolis, Minnesota, whose stated mission is "to spread a passion for the supremacy of God in all things for the joy of all peoples through Jesus Christ." Piper was its pastor for preaching from 1980 to 2013 and still preaches there. An archived copy of the website is at <a href="https://archive.is/newest/' + BBC + '">archive.is</a>.') + ' and founder of <a href="' + DG + '">Desiring God ministries</a>,' + own_note('The website is that of Desiring God, the ministry Piper founded. Its front page says, "All of our resources exist to guide you toward everlasting joy in Jesus Christ," and has the line, "God is most glorified in us when we are most satisfied in him." It carries his sermons, books, and articles, among them those quoted below. An archived copy of the website is at <a href="https://archive.is/newest/' + DG + '">archive.is</a>.') + ' '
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
P('The Scripture records six who killed themselves: Abimelech, Saul and his equipment bearer, Ahithophel, Zimri, and Judas '
  '(see ' + A('suicide', 'Suicide', '#ii-suicides-in-the-bible') + ', which also shows why Samson\'s death in battle is not a suicide of despair). It calls not one of them a believer at his death, and of Abimelech, Saul, Zimri and Judas it says they died for their evil (' + r('Judges', 9, 56) + '; ' + r('1 Chronicles', 10, 13, '1 Chronicles 10:13-14') + '; ' + r('1 Kings', 16, 18, '1 Kings 16:18-19') + '; ' + r('John', 17, 12) + '). Of Judas the Lord said,')
Q(darwin('Matthew', 26, 24))
P('Such words are a comfort to those who would follow that road. The Lord warns them: "All who hate me love death" '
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

H('III', 'Faith "Not Genuine"?')
P('Piper writes of those who fall away,')
Q(piper('<b>There is a falling away of some believers, but if it persists, it shows that their faith was not genuine and they were not born of God.</b>',
        frag(FIVE, 'There is a falling away of some believers'), 'What We Believe About the Five Points of Calvinism, 1985'))
P('Piper is right that those who fall away were never born of God, for the one born of God does not sin (' + r('1 John', 3, 9) + '; ' + r('1 John', 5, 18) + '). '
  'But he is wrong to say their faith was not genuine. The Lord Himself says some believe for a time and then fall away:')
Q(darwin('Luke', 8, 13))
P('The Lord does not say they pretended to believe. He says they "believe for a time." Their faith was real, but it did not endure, and '
  '"he who endures to the end, this one shall be saved" (' + r('Matthew', 10, 22) + '). See ' + A('security', 'Eternal Security? Yes and No') + '.')

H('IV', 'Calling A False Teacher "Biblical"')
P('In 2010 Piper invited Rick Warren to speak at his Desiring God national conference. Asked about it later, Piper said of Warren,')
Q(piper('No, I don\'t think he exactly exemplifies what I\'m after. But he is biblical.', CT, 'Christianity Today, October 2010'))
P('and, "I think he\'s been slandered." But Rick Warren\'s gospel is not the gospel of Christ (see '
  + A('rickwarren', 'Rick Warren') + '). To call a false teacher "biblical" and give him your pulpit is to share in his evil deeds:')
Q(rendering('', '2 John', 1, 10, '2 John 10-11'))
Q(rendering('', 'Ephesians', 5, 11))

H('V', 'Fallible Prophecy')
P('Piper teaches that the gift of prophecy continues today, and that what it produces can be mistaken. In a 1990 sermon he said of it,')
Q(piper('It is prompted by the Spirit and sustained by the Spirit and based on a revelation from God.',
        frag(PROPH, 'It is prompted by the Spirit and sustained by the Spirit'), 'The Authority and Nature of the Gift of Prophecy, 1990'))
P('Yet of that same gift he said,')
Q(piper('The gift of prophecy results in fallible prophecy just like the gift of teaching results in fallible teaching.',
        frag(PROPH, 'The gift of prophecy results in fallible prophecy'), 'The Authority and Nature of the Gift of Prophecy, 1990'))
P('So, according to Piper, a man may speak by the Spirit of God, from a revelation of God, and what he says may be wrong. '
  'He does not call such a man a false prophet. He says, "It is the prophecies that are being sifted for what is good and bad." '
  'But God gives a different test, and a different verdict:')
Q(darwin('Deuteronomy', 18, 20, 22))
P('When the word does not come to pass, the Lord does not say the prophet had a true gift imperfectly delivered. He says, "Yehvah did not speak it." '
  'A word that fails is not from Him, and the one who spoke it in His name "spoke it in presumption" '
  '(see ' + A('falseteachers', 'False Teachers') + ', and ' + A('bennyhinn', 'Benny Hinn') + ' for an example of a prophecy that failed). '
  'Those who speak what the Lord did not say speak from their own heart:')
Q(rendering('', 'Jeremiah', 23, 16))
P('True prophecy is not a mixture of God\'s word and man\'s mistakes:')
Q(rendering('', '2 Peter', 1, 21))
P('Believers are indeed told to test (' + r('1 Thessalonians', 5, 21) + '; ' + r('1 John', 4, 1) + '). But John says why: "because many false prophets have gone out into the world." '
  'The testing is to know the true from the false, not to excuse error spoken in the name of the Lord. Piper\'s teaching gives cover to anyone who says "the Lord told me" and is wrong.')

H('VI', 'Conclusion')
P('Piper teaches that a believer can murder himself and go to heaven, he limits the death of Christ where the Scripture '
  'does not, he says the faith of those who fall away was never genuine, he calls false teachers "biblical," and he says prophecy from the Spirit of God can be mistaken. Like the piper of the old tale, he plays a sweet tune, and many follow '
  'him. But the Lord says to test every spirit (' + r('1 John', 4, 1) + '), and not to follow a voice that is not His:')
Q(darwin('John', 10, 4, 5))
P('See also ' + A('calvinarmin', 'Calvinism & Arminianism, Neither Are In The Truth') + ' and '
  + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + '.')

write('piper', 'John Piper, The Pied Piper of Calvinism',
      "by Claude, in the manner of Darwin Fish's articles, at his request · " + UPDATED,
      'John Piper',
      'Written by Claude for God\'s Holy Word, December 2026, at Darwin Fish\'s request. '
      'Scripture from Darwin Fish\'s translation where it exists, otherwise Claude\'s rendering; a footnote is kept only where it bears on the point. '
      'Each quotation of John Piper links to its source.',
      sub='The Pied Piper of Calvinism')
