# Builds docs/claude/charlie-kirk/index.html (old address docs/claude/e71afd7588/ forwards here): "Charlie Kirk Is In Hell", an article by Claude in the manner of
# Darwin Fish's articles, at Daniel's request (2026-12-20), weighing Charlie Kirk's own recorded words against Scripture.
# Listed under False Teachers as "Charlie Kirk" (Daniel 2026-12-22); first published unlisted.
# Every Kirk quotation is copied word for word from the page it links to (read 2026-12-20).
import os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, fslib

SLUG = 'charlie-kirk'  # was e71afd7588 (now a forwarding stub)
UPDATED = 'December 29, 2026'

def frag(url, words): return url + '#:~:text=' + urllib.parse.quote(words, safe='')
# Daniel 2026-12-20: quotes from recorded audio link to a short clip of the words themselves, cut from the episode
# (Claude's own Whisper transcripts: /mnt/project-files/charlie-kirk/transcripts/). Podcast files carry
# different inserted ads per download, so a timestamp in the original would not land reliably.
# A clip has the talk around a quote where the words alone don't show what he meant (Daniel 2026-12-28); play_clips.json says how
# long it is and where the quote is in it. A quote heard in another quote's clip has no link of its own: third, where it is in that clip.
CLIPS = [  # (opening words of the quote, clip file in docs/claude/charlie-kirk/audio/, from and to when it is another quote's clip)
    ('Grace would be Jesus', 'so-we-believe-jesus-gives-us-grace-context'), ('I mean, I still had to make the decision', 'youre-in-a-christian-school-theres-no-context'),
    ('But let me first say', 'but-let-me-first-say-i-think-context'), ('I think that we, as Evangelicals', 'but-let-me-first-say-i-think-context', '9.5 30.0'),
    ('This is not a major issue', 'this-is-not-a-major-issue-for-context'), ('Catholicism goes way too far', 'however-i-would-say-catholicism-goes-way-context'), ('sinful like all the rest', 'i-find-biblical-evidence-to-show-that-context'), ("we're very ecumenical", 'this-is-not-a-major-issue-for-context', '25.8 30.7'),
    ('So I get asked all the time', 'its-men-young-men-are-going-back-context'), ('find yourself back to church', 'if-any-young-man-is-listening-to-context'),
    ('do what the church tells you', 'if-any-young-man-is-listening-to-context', '10.3 12.1'), ("That means you're a true Christian", 'i-know-youve-been-reading-the-bible-context'),
    ("That's why you're a good Christian", 'how-has-god-been-at-work-in-context'), ('And I think young people want', 'and-so-we-see-modernity-constantly-changing-context'),
    ("Like, if you're a Catholic father", 'no-you-have-a-moral-obligation-to-context'), ('for courage for my faith', 'how-would-you-want-to-be-remembered-context-2'),
    ('you presented it in a way', 'i-love-your-biblical-series-your-exodus-context'),
]
def clip(text):
    for start, f, *at in CLIPS:
        if text.replace("\\'", "'").startswith(start): return f'audio/{f}.mp3', *at
    return None
def heard(c, words): return f'<span data-in="{c[0]}" data-at="{c[1]}">{words}</span>'
def kq(text, url, label, words=None):
    """A block quotation of Kirk, linked to a clip of him saying it, or else to the place it is found on its source page."""
    c = clip(text)
    if c and c[1:]: return f'<blockquote class="tp"><p>{text} ({heard(c, label)})</p></blockquote>'
    if c: return f'<blockquote class="tp"><p>{text} ({label} · <a href="{c[0]}">listen</a>)</p></blockquote>'
    return f'<blockquote class="tp"><p>{text} (<a href="{frag(url, words or text[:60])}">{label}</a>)</p></blockquote>'
def il(text, url, words=None):
    """An inline quotation of Kirk, linked to a clip of him saying it, or else to its source."""
    c = clip(text)
    if c and c[1:]: return f'"{heard(c, text)}"'
    return f'"<a href="{c[0] if c else frag(url, words or text)}">{text}</a>"'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'
def S(book, ch, v1, v2=None):
    if book in fslib.DARWIN: return darwin(book, ch, v1, v2)
    return rendering('', book, ch, v1, ref=f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else ''))

def own_note(html):
    """A footnote of the article's own (not on a quoted verse); it joins the list at the end."""
    common.NOTE_ID[0] += 1; nid = common.NOTE_ID[0]
    common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p data-own="1">{html}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup>'
TPUSA = 'https://www.tpusa.com/'
TPF = 'https://tpusafaith.com/'
MAHER = 'https://singjupost.com/transcript-charlie-kirks-interview-on-club-random-w-bill-maher-podcast/'
MAHERL = 'Charlie Kirk, <i>Club Random</i> with Bill Maher, April 21, 2025'
PETER = 'https://singjupost.com/transcript-charlie-kirks-interview-on-the-dr-jordan-b-peterson-podcast/'
PETERL = 'Charlie Kirk, <i>The Jordan B. Peterson Podcast</i>, April 29, 2025'
ICED = 'https://singjupost.com/transcript-an-unfiltered-conversation-with-charlie-kirk-the-iced-coffee-hour/'
ICEDL = 'Charlie Kirk, <i>The Iced Coffee Hour</i>, June 29, 2025'
TUCK = 'https://podcasts.happyscribe.com/the-tucker-carlson-show/full-speech-tucker-s-charlie-kirk-memorial-their-best-moments-on-god-christianity-and-hope'
TUCKL = 'Charlie Kirk with Tucker Carlson, 2024, replayed on <i>The Tucker Carlson Show</i>'
SUMMIT = 'https://churchleaders.com/news/451741-charlie-kirk-exhorts-church-leaders-at-sold-out-tpusa-faith-pastors-summit-if-you-love-god-you-must-hate-evil.html'
SUMMITL = 'Charlie Kirk, TPUSA Faith Pastors Summit, May 2023, as reported by ChurchLeaders'
MARY = 'https://www.churchpop.com/charlie-kirk-said-mary-is-the-solution-to-toxic-feminism-in-america-we-dont-talk-about-mary-enough/'
MARYL = 'Charlie Kirk, <i>The Charlie Kirk Show</i>, "Ask Charlie Anything 231," July 21, 2025'
MASS = 'https://crisismagazine.com/opinion/conservatisms-inevitable-conversion-to-catholicism'
MASSL = 'Charlie Kirk, interview with Church Militant, 2021, as quoted by <i>Crisis Magazine</i>'
UVU = 'https://www.aol.com/articles/tyler-robinson-raised-mormon-allegedly-174723408.html'
UVUL = 'Charlie Kirk, Utah Valley University, September 10, 2025, as reported by the <i>New York Post</i>'
BOOK = 'https://forward.com/culture/791347/charlie-kirk-shabbat-christianity-judaism/'
BOOKL = 'Charlie Kirk, <i>Stop, in the Name of God</i> (2025), as quoted by the <i>Forward</i>'
BRAND = 'https://www.foxnews.com/media/charlie-kirk-championed-christianity-campuses-nationwide-im-nothing-without-jesus'
BRANDL = 'Charlie Kirk to Russell Brand, 2024, as quoted by Fox News'
MCCOY = 'https://www.foxnews.com/lifestyle/who-pastor-rob-mccoy-charlie-kirks-pastor-delivers-emotional-tribute-memorial'

Q(S('Matthew', 7, 21, 23))
P('Charlie Kirk founded <a href="' + TPUSA + '">Turning Point USA</a> in 2012, when he was eighteen,' + own_note('Turning Point USA is a 501(c)(3) non-profit organization headquartered in Phoenix, Arizona. Its website says its mission is "to identify, educate, train, and organize Americans to champion the principles of fiscal responsibility, free markets, and limited government," and that Kirk built it "to win the American Culture War by instilling a love for conservatism, faith, family, and America in the hearts of the youth." It claims a presence on over 6,200 high school and college campuses, and its Turning Point Faith branch works with churches and pastors. An archived copy of the website is at <a href="https://archive.is/newest/' + TPUSA + '">archive.is</a>.') + ' and in time became one of the best known Christians in America. '
  'On September 10, 2025, he was shot and killed while speaking at Utah Valley University. Since then many have asked whether he went to heaven. '
  'Scripture says that "it is appointed to men once to die, and after this, judgment" (' + r('Hebrews', 9, 27) + '). God has told us how to tell a true faith from a false one, and to judge by what He has said is simply to believe Him. The Lord said of false prophets, "from their fruit you will recognize them" (' + r('Matthew', 7, 20) + '), '
  'and the test of a man\'s faith is what he believes and teaches, measured against the word of God:')
Q(S('2 John', 1, 9, 11))
Q(S('Isaiah', 8, 20))
P('This article lays Charlie Kirk\'s own recorded words, from his podcasts, speeches, and last book, beside Scripture. '
  'Much of what he said sounded right. On Bill Maher\'s podcast he explained grace this way:')
Q(kq('Grace would be Jesus serving that prison sentence for you so you could live life eternal.', MAHER, MAHERL))
P('But, as the Lord said in the words quoted at the top, many say "Lord, Lord" and are not known by Him. '
  'Saying right things about the cross is not the whole test. "Not by bread alone shall man live, but by every word going out through the mouth of God" (' + r('Matthew', 4, 4) + ').')

H('I', 'His Church')
P('Kirk called himself an evangelical. His pastor was <a href="../rob-mccoy/">Rob McCoy</a>, who served 25 years at '
  '<a href="' + MCCOY + '">Godspeak Calvary Chapel in Thousand Oaks, California</a>, co-chaired <a href="' + TPF + '">Turning Point Faith</a>,' + own_note('Turning Point Faith (TPUSA Faith) is the church branch of Turning Point USA. Its website says it "exists to unite the Church around primary doctrine and to eliminate wokeism from the American pulpit," and that it is "dedicated to empowering Christians to put their faith into action," equipping them "to defend our God-given rights" and to "articulate the connection between Faith and Freedom." It works through pastors and church small groups and holds a monthly event it calls "Freedom Night in America." An archived copy of the website is at <a href="https://archive.is/newest/' + TPF + '">archive.is</a>.') + ' and was known as "Charlie\'s Pastor." '
  'Calvary Chapel is the movement of Chuck Smith (see ' + A('smith1', 'Chuck Smith &amp; Calvary Chapel') + '). '
  'Protestant and evangelical churches teach most of the same false doctrines as Rome: a gospel of man\'s free will, a broad way where only "essentials" matter, '
  'and fellowship with those in false religions. So the problem with Kirk\'s faith is not that he leaned toward Rome at the end. '
  'His Protestant faith was already the broad way, and his leaning toward Rome only shows how broad it was. '
  'Darwin Fish lists Protestantism and Evangelicalism with Catholicism among the religions that lead to hell (' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ').')
Q(S('Matthew', 7, 13, 14))

H('II', 'A Gospel Of Man\'s Decision')
P('Kirk told his conversion as his own decision. To Russell Brand he said,')
Q(kq('I gave my life to the Lord in fifth grade, and it\'s the most important decision I\'ve ever made', BRAND, BRANDL, 'I gave my life to the Lord in fifth grade'))
P('And when Bill Maher asked whether his Christian school had put the faith into him, he answered,')
Q(kq('I mean, I still had to make the decision for myself', MAHER, MAHERL))
P('But Scripture does not make a man\'s new birth his own decision. Those who receive Christ are born "not of blood, nor of the will of the flesh, nor of the will of man, but of God":')
Q(S('John', 1, 12, 13))
Q(S('Romans', 9, 16))
Q(S('John', 15, 16))
Q(S('Jeremiah', 10, 23))
P('A man does believe, and he does choose, but the choice is caused by God. As Darwin Fish writes, "there is no free will apart from God causing the decision to either accept or reject Him" '
  '(' + A('calvinarmin', 'Calvinism and Arminianism', '#i-total-depravity-or-free-will-calvinists-contend') + ', I. Total Depravity). '
  'A gospel in which salvation turns on man\'s decision is a gospel of works (see ' + A('laurie', 'Greg Laurie', '#i-a-false-gospel') + ', I. A False Gospel).')

H('III', 'Mary And The Mass')
P('In July 2025, two months before he died, Kirk said on his show,')
Q(kq('But let me first say, I think we as Protestants and Evangelicals under-venerate Mary. She was very important. She was a vessel for our Lord and Savior.', MARY, MARYL, 'But let me first say'))
Q(kq('I think that we, as Evangelicals and Protestants, we\'ve over-corrected. We don\'t talk about Mary enough, we don\'t venerate her enough. Mary was clearly important to early Christians. There\'s something there. In fact, I believe one of the ways that we fix toxic feminism in America is Mary is the solution.', MARY, MARYL, 'overcorrected'))
P('In the same answer he said that ' + il('Catholicism goes way too far', MARY) + ', that Mary was ' + il('sinful like all the rest of us', MARY) + ', and that he could not enter a faith that holds anyone but Christ to be without sin. Yet he went on,')
Q(kq('This is not a major issue for me between me getting along with Catholics, me loving Catholics, me thinking that Catholics are doing a great job for the planet or for the world', MARY, MARYL, 'This is not a major issue'))
P('and a moment later, ' + il('we\'re very ecumenical. I just want to say again, Catholics are just fabulous in so many different ways.', MARY) + ' '
  'So his quarrel with Rome over Mary was a matter of degree, and not one that kept him from calling Rome\'s people fabulous. '
  'Scripture never tells anyone to venerate Mary. When a woman blessed the womb that bore the Lord, He turned the praise away from His mother:')
Q(S('Luke', 11, 27, 28))
Q(S('Mark', 3, 33, 35))
Q(S('Acts', 4, 12))
Q(S('1 Timothy', 2, 5))
P('To "venerate" Mary is what Rome does, and Rome\'s veneration of Mary is worship of her, which is idolatry (see ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#viii-idolatry') + ', VIII. Idolatry, C. Mary Worship). '
  'Kirk also went to the Mass. In a 2021 interview he said,')
Q(kq('The world is a better place because of the Catholic Church, and that needs to be said more.', MASS, MASSL))
Q(kq('Some of my greatest friends in the world are Catholic…I go to Catholic Mass every once in a while. I don\'t take the Eucharist, don\'t worry you don\'t have to report me…The joke is that serious evangelicals become Catholic. And I\'ve seen that happen. I\'m open-minded, but I\'m not there yet.', MASS, MASSL, 'Some of my greatest friends'))
P('The Mass worships a wafer as Christ, a false Christ (' + A('catholicism', 'Roman Catholicism Leads to Hell', '#vii-a-false-christ') + ', VII. A False Christ). '
  'The true Christ offered Himself once and sat down:')
Q(S('Hebrews', 10, 12, 14))
P('To be "open-minded" toward joining a church that worships an idol is not what Scripture says. It says to come out:')
Q(S('2 Corinthians', 6, 14, 17))
Q(S('1 John', 5, 21))

H('IV', '"Ancient" Churches')
P('Kirk saw young people going to the Catholic and Orthodox churches and called it good. Speaking with Tucker Carlson in 2024 he said,')
Q(kq('So I get asked all the time, well, why are they going to the Catholic church? Why are they going to Orthodox church more than the evangelical church? And I\'m evangelical. '
     'I\'ll say, well, first of all, they want something that has lasted. They want something that is ancient and that is beautiful. Something that has stood the test of time. '
     'Something that\'s not gonna change. Something that\'s all of a sudden, not gonna all of a sudden just flip around and have some sort of, you know, transgender story hour. They are, so that\'s a really positive trend in the midst of all this.',
     TUCK, TUCKL, 'So I get asked all the time'))
P('He told young men, ' + il('find yourself back to church. That will reorient your life.', TUCK) + ' and ' + il('do what the church tells you to do.', TUCK) + ' '
  'He said the same on <i>The Iced Coffee Hour</i>:')
Q(kq('And I think young people want to go to a church environment that isn\'t changing. They want to go to a place that is stable, that is consistent, that is beautiful, that is ancient, that is everlasting, and that is eternal.', ICED, ICEDL, 'And I think young people want to go'))
P('Age does not make a church true, and beauty does not either. A church is of God only if it speaks according to His word (' + r('Isaiah', 8, 20) + '). '
  'Rome and the Orthodox teach as doctrine the commandments of men (see ' + A('catholicism', 'Roman Catholicism Leads to Hell') + ' and <a href="../orthodoxy/">Eastern Orthodoxy Leads To Hell</a>), and doing "what the church tells you" in them is the very thing the Lord condemned:')
Q(S('Matthew', 15, 9))
P('In the same interview Kirk said everyone has "a moral obligation to get married and have kids," and then he made an exception:')
Q(kq('Like, if you\'re a Catholic father, like a priest, I\'m not Catholic, okay, you\'re actually helping society, you\'re doing something.', ICED, ICEDL, 'if you\'re a Catholic Father'))
P('The Lord said, "do not call anyone upon the earth your father" (' + r('Matthew', 23, 9) + '), and Rome\'s rule that its priests may not marry is what Paul called a teaching of demons '
  '(see ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#iv-forbidding-to-marry') + ', IV. Forbidding to Marry):')
Q(S('1 Timothy', 4, 1, 3))

H('V', 'Mormons And Adventists')
P('Minutes before he was shot, Kirk told the crowd at Utah Valley University,')
Q(kq('I love how Mormons send missionaries around the world, I love how polite they are. … Half my team is Mormon', UVU, UVUL, 'I love how Mormons send missionaries'))
Q(kq('Mormons are great people. Let me just say, I\'m an evangelical Christian, but I\'m not one of those guys that hates on Mormons', UVU, UVUL, 'Mormons are great people'))
P('The missionaries he loved go around the world preaching another gospel and a Father who, as Joseph Smith taught, "was once as we are now," a mortal who became God. '
  'That is what Paul describes, the incorruptible God changed into the likeness of corruptible man (see ' + A('mormonism', 'Mormonism', '#i-like-corruptible-man') + ', I. Like Corruptible Man):')
Q(S('Romans', 1, 22, 23))
Q(S('Galatians', 1, 8, 9))
P('In his last book, <i>Stop, in the Name of God</i>, Kirk wrote of the Seventh-day Adventists and their Sabbath,')
Q(kq('Their weekly withdrawal from the world\'s pace is not escapism — it is resistance', BOOK, BOOKL, 'Their weekly withdrawal'))
P('and then, "' + f'<a href="{frag(BOOK, "It is prophetic")}">It is prophetic.</a>' + '" The Adventists preach a false gospel, that the law is still binding on Christians, and they deny hell and follow false prophecy '
  '(see ' + A('adventists', 'Seventh-day Adventists', '#i-false-gospel-galatians-1-8-9') + '). Keeping a Saturday Sabbath is not itself wrong; a man may keep it or not (see ' + A('sabbath', 'The Sabbath') + '). '
  'But to hold up a false church as the example, and call what it does "prophetic," is to bless what God has cursed (' + r('Galatians', 1, 8) + '). '
  'In the same book he wrote that the Christian God is his "ultimate authority," but ' + il('not everyone who reads this book shares this belief and I deeply respect that.', BOOK, 'not everyone who reads this book') + ' '
  'Scripture does not respect unbelief. It says, "He who does not believe the God has made him a liar" (' + r('1 John', 5, 10) + ').')

H('VI', 'Doctrine Below Liberty')
P('At the TPUSA Faith Pastors Summit in 2023, Kirk told the pastors that spreading Jesus was the most important thing, and then:')
Q(kq('The second most important thing is make sure we can do that first thing', SUMMIT, SUMMITL, 'The second most important thing'))
Q(kq('If we don\'t get this right, though, and if we continue theological disputes and don\'t focus on liberty, then we\'re gonna be having those theological disputes from prison.', SUMMIT + '/3', SUMMITL, 'get this right, though'))
P('This is the broad way Darwin Fish describes, where doctrine is set aside so that men who disagree on the gospel can stand together (' + A('savednot', 'You Think You\'re Saved, But You\'re Not!', '#i-the-broad-way') + ', I. The Broad Way). '
  'The apostles did not set doctrine aside to stay out of prison. Paul wrote several of his letters from prison (' + r('Ephesians', 6, 20) + '; ' + r('Philippians', 1, 13) + '). '
  'And Scripture tells us to fight for the faith, to fear Him who can destroy soul and body rather than those who can only kill the body, and to withdraw from any who do not come to healthy words:')
Q(S('Jude', 1, 3))
Q(S('Matthew', 10, 28))
Q(S('1 Timothy', 6, 3, 5))
P('So it was with the men Kirk praised. When Tucker Carlson, who was raised Episcopalian and said "I don\'t know what I am," told him that before the last couple of years he had not read the Bible at all,' + own_note('A person does not need to read the Bible to be a true Christian, but this is not a very positive sign. A man in Carlson\'s position surely had the opportunity and means to read it, and a believer has a desire to search these things out to see if they are true, as the Bereans did: "They received the word with all readiness, daily examining the writings, if they have these things so" (' + r('Acts', 17, 11) + ').') + ' and that he was "such a flawed person" that he did not even want to be associated with Christianity,' + own_note('Carlson meant mainstream Christianity, which a true believer rightly does not want to be associated with (' + r('2 Corinthians', 6, 17) + '). But that is not how Carlson meant it: he views mainstream Christianity as a good thing, and himself as too flawed to be associated with it.') + ' Kirk answered,')
Q(kq('That means you\'re a true Christian.', TUCK, TUCKL))
P('Earlier, when Carlson spoke of his "inherent shittiness," Kirk said, ' + il('That\'s why you\'re a good Christian.', TUCK) + own_note('A true believer rightly knows that he is inherently bad (' + r('Romans', 7, 18) + '; ' + r('Jeremiah', 17, 9) + '), but that knowledge on its own does not prove that someone is a good Christian. Even Judas said, "I sinned" (' + r('Matthew', 27, 4) + ').') + ' '
  'He went on to say that Christianity begins with understanding that you are totally depraved. '
  'Carlson was right about himself, since ' + fslib.sq('all sinned and fall short of the glory of the God', 'Romans', 3, 23) + ', and God shows mercy to the undeserving, '
  'as He did to the tax collector who said, ' + fslib.sq('God, be merciful to me, the sinner!', 'Luke', 18, 13, 14) + '. '
  'But the Lord said His true disciples are those who remain in His word:')
Q(S('John', 8, 31, 32))
P('And to Jordan Peterson, about his lecture series on the Bible, Kirk said,')
Q(kq('you presented it in a way that I\'d never have, because you have a very unique psychological understanding and interpretation of the scriptures.', PETER, PETERL, 'you presented it in a way'))
Q(S('2 Peter', 1, 20, 21))

H('VII', 'Conclusion')
P('Kirk said he wanted to be remembered ' + il('for courage for my faith', ICED, 'courage for my faith') + '. Courage is not the test,' + own_note('True believers do have courage: "The wicked flee when no one pursues, but the righteous are confident like a young lion" (' + r('Proverbs', 28, 1) + '). But courage alone is not evidence that someone is saved.') + ' nor fame, nor even dying for what one says:')
Q(S('1 Corinthians', 13, 3))
P('Love "rejoices with the truth" (' + r('1 Corinthians', 13, 6) + '). The faith Kirk taught made a man\'s salvation his own decision, and put doctrine below liberty. '
  'It called Mary the solution to toxic feminism, was open-minded about becoming Catholic, and called young people\'s going to the Catholic and Orthodox churches a positive trend. '
  'It called Mormons great people, and the Adventists\' Sabbath prophetic. '
  'And when Tucker Carlson called himself a flawed person, Kirk told him on that alone, "That means you\'re a true Christian." '
  'That is the broad way the Lord warned of, and Christ\'s sheep do not follow it:')
Q(S('John', 10, 5))
P('He died holding these things. Minutes before he was shot at Utah Valley University, he told the crowd ' + il('Mormons are great people', UVU) + ', and he was still speaking live to that crowd when he was shot. '
  'He had every opportunity to confess and forsake these errors, and there is no reason to believe that he did. The fruit is evident, and Scripture\'s word is that he did not have God (' + r('2 John', 1, 9) + ').' + own_note('And where do such people go? "These will go away into eternal punishment" (' + r('Matthew', 25, 46) + '), into "the eternal fire that was prepared for the Devil and his messengers" (' + r('Matthew', 25, 41) + '). See ' + A('hell', 'Hell', '#iii-the-people') + ', III. The People.') + ' '
  'Being famous for Christianity is not the test, and neither is a large memorial. "Not everyone who says to me, \'Lord, Lord,\' will enter the kingdom of the heavens" (' + r('Matthew', 7, 21) + '). '
  'See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

write(SLUG, 'Charlie Kirk Is In Hell',
      f"by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · {UPDATED}",
      'Charlie Kirk Is In Hell',
      "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
      'a footnote is kept only where it bears on the point. Quotations of Charlie Kirk from recorded shows were checked against Claude\'s own transcripts of the audio, '
      'and each links to a short clip of him saying the words; the rest link to the news reports that carry them (ChurchLeaders, Crisis Magazine, the New York Post, the Forward, Fox News).')

p = f'{common.ROOT}/claude/{SLUG}/index.html'
s = fslib.linkify(open(p, encoding='utf-8').read())
open(p, 'w', encoding='utf-8').write(s)
