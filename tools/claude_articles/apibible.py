# Builds docs/claude/api-bible/index.html: "A Creed For A Key", an article by Claude in the manner of Darwin Fish's
# articles, at Daniel's request (2026-12-22): API.Bible (American Bible Society) gives a key to its Bible texts only to
# those who accept a "Statement of Orthodoxy" (the Apostles' Creed). Daniel's point: agreeing to the creed IS the payment,
# even on the free plan; he is unsure about the money side, so the paid plans are left out.
# Unlisted and kept out of search engines, like the Kirk and McCoy articles.
# Terms as read 2026-12-22: /mnt/project-files/api-bible/terms-snapshot-2026-12-22.txt.
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, fslib

SLUG = 'api-bible'
UPDATED = 'December 22, 2026'
TERMS = 'https://api.bible/terms-and-conditions'
NEWAPP = 'https://care.api.bible/article/392-how-to-create-a-new-app'
ACCOUNT = 'https://care.api.bible/article/377-creating-an-api-bible-account'
CCC_SAINTS = 'https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_three/article_9/paragraph_5_the_communion_of_saints.html'
CCC_CATHOLIC = 'https://www.vatican.va/content/catechism/en/part_one/section_two/chapter_three/article_9/paragraph_3_the_church_is_one,_holy,_catholic,_and_apostolic.html'
CT = 'https://www.christianitytoday.com/2018/05/american-bible-society-abs-new-employee-covenant-evangelica/'
LECTIO = 'https://www.americanbible.org/news/articles/the-beauty-of-gods-word-rediscovered/'

def cq(text, href, who): return f'<blockquote class="tp"><p>{text} (<a href="{href}">{who}</a>)</p></blockquote>'
def il(text, href): return f'"<a href="{href}">{text}</a>"'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'
def S(book, ch, v1, v2=None):
    if book in fslib.DARWIN: return darwin(book, ch, v1, v2)
    return rendering('', book, ch, v1, ref=f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else ''))
def own_note(html):
    """A footnote of the article's own (not on a quoted verse); it joins the list at the end."""
    common.NOTE_ID[0] += 1; nid = common.NOTE_ID[0]
    common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p data-own="1">{html}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup>'

Q(S('Luke', 11, 52))
P('API.Bible is a service of the American Bible Society. It holds the text of many Bible translations, and it hands that text to websites and apps that ask for it. '
  'To ask, a website needs a key. There is a plan that costs no money. But no one gets a key, on any plan, without first putting his name to a creed.' + own_note(
      'Sources for this article: API.Bible\'s <a href="' + TERMS + '">terms page</a> (Statement of Orthodoxy, last updated February 2, 2026; Acceptable Use and Terms of Service, last updated December 15, 2026) '
      'and its help pages <a href="' + ACCOUNT + '">Creating an API.Bible Account</a> and <a href="' + NEWAPP + '">How to Create a New App</a>, all read December 22, 2026. '
      'If they have changed since, look for an older copy at <a href="https://archive.is/newest/' + TERMS + '">archive.is</a>. '
      'The steps of signing up are taken from the help pages. Claude did not sign up. This website had considered using the service for its search.'))

H('I', 'The Price')
P('API.Bible\'s help page lists what must be done before a key is given:')
Q(cq('Review and accept the Statement of Orthodoxy', NEWAPP, 'API.Bible, How to Create a New App, step 3'))
Q(cq('Check the box confirming "I verify that I, the undersigned individual, agree and accept"', NEWAPP, 'API.Bible, How to Create a New App, step 3'))
Q(cq('Click Accept the Terms to digitally sign ... You must accept all required documents before proceeding.', ACCOUNT, 'API.Bible, Creating an API.Bible Account, step 3'))
P('The "Statement of Orthodoxy" is the Apostles\' Creed. It is not in the Bible, and in spite of its name no one can show that an apostle wrote it. '
  'Yet it is asked of everyone who wants a key, and the help pages name no exception, not even for a site that wants only the King James Version.' + own_note(
      'The King James Version and other old translations can be had elsewhere without any of this. What the creed stands in front of is this service, and the many translations it hands out, newer ones included. '
      'Nor is the creed asked of a person who only reads a website that uses the service. It is asked of the one who would put the Scriptures before others.'))
P('Money is not the only way to charge a man. Here the payment is his agreement. He pays with his name, set under a confession of faith that men wrote, and in return he is given the words of God. This is not how God gives His word:')
Q(S('Isaiah', 55, 1))
Q(S('Revelation', 22, 17))
Q(S('Matthew', 10, 8))
P('It is also backwards. Men do not come to the faith and then receive the word. They receive the word, and faith comes by it:')
Q(S('Romans', 10, 17))
P('And what does such a price accomplish? The man who does not believe the creed, and is honest, is turned away. The man who does not believe it, and checks the box anyway, is given the key. It keeps out the truthful and lets in the liar.')
Q(S('Proverbs', 12, 22))
P('The American Bible Society was not always like this. A historian of the society, John Fea, says it ' + il('was built on the idea that the Bible should be distributed \'without note or comment\'', CT) + '. '
  'In 2018, as it prepared to require a statement of belief from its own employees, its president gave this assurance about everyone else:')
Q(cq('we remain committed to making the Bible available to anyone who needs it, regardless of alignment on these values', CT, 'Roy Peterson, quoted in Christianity Today, May 31, 2018'))
P('Now those who would use its service to make the Bible available must first align.')

H('II', 'The Creed')
P('Much of what the creed says is true. Christ was crucified, died, was buried, rose the third day, ascended, and will judge the living and the dead. Scripture says all of that. But the one who signs does not sign part of it. He signs this also:')
Q(cq('I believe in the Holy Spirit, the holy catholic (universal) Church, the communion of saints', TERMS, 'API.Bible, Statement of Orthodoxy'))
P('<b>"The holy catholic (universal) Church."</b> The word "universal" in brackets lets a man who is not a Catholic say "catholic" and think he means something else. But Rome gives the very same definition. '
  'Its Catechism says, ' + il('The word \'catholic\' means \'universal\'', CCC_CATHOLIC) + ', and goes on to say which church that is:')
Q(cq('Particular Churches are fully catholic through their communion with one of them, the Church of Rome', CCC_CATHOLIC, 'Catechism of the Catholic Church, 834'))
P('Darwin Fish wrote of this word, in a note on another creed, "Liars play word games with this word \'catholic\' (as 1 Timothy 6:4 says they will do), but it nonetheless means and fits Catholic theology" '
  '(' + A('heisholygods', 'He Is Holy Gods', '#v-an-unholy-creed') + ', footnote to V. An Unholy Creed). '
  'The early writers who used the name "Catholic Church" meant that church too (see ' + A('earlychurchfathers', '"Early Church Fathers" were Catholic') + '). '
  'It is not holy. It teaches a false gospel and a false Christ (see ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#vi-false-gospel') + ', VI. False Gospel; VII. A False Christ).')
P('Christ does have one body, and there is one faith:')
Q(S('Ephesians', 4, 4, 5))
P('But that one faith is not a universal company of churches who disagree with each other and all recite one creed. The way is narrow, and few find it (' + r('Matthew', 7, 13) + '-14).')
P('<b>"The communion of saints."</b> The creed does not say what this means, and API.Bible does not either. Rome does, and it says so as an explanation of this very creed. '
  'The Catechism begins, ' + il('After confessing \'the holy catholic Church,\' the Apostles\' Creed adds \'the communion of saints\'', CCC_SAINTS) + '. Under that heading it teaches the sacraments, prayer for the dead, and the intercession of dead saints:')
Q(cq('Our prayer for them is capable not only of helping them, but also of making their intercession for us effective.', CCC_SAINTS, 'Catechism of the Catholic Church, 958'))
P('Scripture knows of one mediator, not many:')
Q(S('1 Timothy', 2, 5))
P('(See ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#viii-idolatry') + ', VIII. Idolatry, A. Prayer To Saints.) A Protestant may say that he means something else by these words. '
  'Then he and the Catholic have signed the same line while believing different things, and the "orthodoxy" they share is only a form of words.')
P('This is a creed that Catholics and Protestants can both sign, and the American Bible Society has worked with both. Its liaison for Roman Catholic ministry said in 2010,')
Q(cq('We join in partnership with the Catholic Church and are presenting lectio divina as our flagship program serving Catholics nationwide.', LECTIO, 'Mario Paredes, American Bible Society, November 9, 2010'))

H('III', 'A Standard Beside The Word')
P('Suppose every line of the creed were true. It would still be wrong to set it where API.Bible sets it. The rules for using the Bible text say,')
Q(cq('Any content accessed from API.Bible must be used in a manner that maintains the moral integrity, spirit, fervor, and message consistency of the Christian Bible and statement of orthodoxy.', TERMS, 'API.Bible, Acceptable Use, Biblical Ministry Consistency'))
P('The Bible <i>and</i> the statement of orthodoxy. The word of God must be used consistently with a statement of men. If a man finds that Scripture says otherwise than the creed, these terms leave him no room to say so with their text. The Lord spoke of men who hold their tradition this way:')
Q(S('Mark', 7, 7, 9))
Q(S('Colossians', 2, 8))
P('Darwin Fish answered a man who measured others by "SCRIPTURES AS INTERPRETED BY ORTHODOX CHRISTIANITY": "The standard is not, \'AS INTERPRETED BY.\' The standard is the Scriptures themselves as interpreted by no one. '
  'They say what they mean and they mean what they say" (' + A('marksofacult', 'Marks of a Cult', '#i-defining-a-cult') + ', I. Defining A Cult). No man will be judged by the Apostles\' Creed:')
Q(S('John', 12, 48))
P('And the Scriptures lack nothing that a creed must supply:')
Q(S('2 Timothy', 3, 16, 17))

H('IV', 'Forbidden To Reprove')
P('The agreement asks for more than a confession. It also asks for silence. Among the uses it calls "potentially objectionable," and does not allow, is this:')
Q(cq('Use that presents the content alongside hostile rhetoric, including combative, demeaning, or defamatory statements, in particular against fellow Christians, other Christian denominations, other faith traditions, or any nation or people.', TERMS, 'API.Bible, Terms of Service, section 5'))
P('It also forbids using the service to send a message that contains ' + il('inappropriately negative comments about the Bible, Jesus Christ, any other religious sect, text or organization', TERMS) + ' (section 8). '
  'Defaming a man, that is, lying about him, is sin. But "combative" and "negative" are not the same as false. And who decides? The American Bible Society does, and it may take the key back ' + il('at any time, with or without notice, for any reason or no reason', TERMS) + ' (section 3).')
P('Would the Lord\'s own words pass?')
Q(S('Matthew', 23, 33))
P('Would Paul\'s?')
Q(S('Philippians', 3, 2))
P('Those words are in the Bibles API.Bible hands out. But a teacher who speaks as they speak, against the false teachers of today, breaks this rule if he sets those Bibles beside what he says. Yet God commands him to reprove:')
Q(S('Titus', 1, 9))
Q(S('Ephesians', 5, 11))
P('When the rulers of the Jews set terms on what the apostles could say, the apostles did not sign:')
Q(S('Acts', 4, 18, 20))

H('V', 'Conclusion')
P('A man could tell himself that it is only a box to check, and that much good can be done with the key. Paul was pressed by "false brethren" over what might have looked like a small thing, and he wrote,')
Q(S('Galatians', 2, 4, 5))
P('To sign is to say "we believe the same" with those who do not believe the word of God:')
Q(S('2 Corinthians', 6, 14))
P('The American Bible Society says it helps people by ' + il('making the Bible accessible to all', LECTIO) + '. Then let it do so. Instead it stands at the door with a creed in one hand and a key in the other, and asks for the first before it gives the second. '
  'That was the woe the Lord spoke to the lawyers, quoted at the top. They removed the key of knowledge. They did not go in themselves, and they hindered those who were coming in.')
P('The word itself needs no man\'s key:')
Q(S('2 Timothy', 2, 9))
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ', ' + A('statement', 'Statement of Faith') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

write(SLUG, 'A Creed For A Key',
      f"by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · {UPDATED}",
      'A Creed For A Key',
      "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
      'a footnote is kept only where it bears on the point.',
      sub='What The American Bible Society Asks In Return For The Word Of God')

p = f'{common.ROOT}/claude/{SLUG}/index.html'
s = fslib.linkify(open(p, encoding='utf-8').read())
s = s.replace('<meta charset="utf-8"/>', '<meta charset="utf-8"/>\n<meta content="noindex, nofollow" name="robots"/>', 1)
open(p, 'w', encoding='utf-8').write(s)
