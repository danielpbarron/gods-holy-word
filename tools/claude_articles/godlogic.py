# Builds docs/claude/godlogic/index.html: "Answer Back To God: The False Teaching Of GodLogic", an article by Claude in
# the manner of Darwin Fish's articles, at Daniel's request (2026-12-24): his most frequent errors in one section, then
# the points no other article here covers, with special attention to what he says of Islam.
# Quotations are from Claude's own transcripts of his recordings (/mnt/project-files/godlogic/transcripts/), each heard a
# second time with another speech model; every quotation links to its source and to a short clip in docs/claude/godlogic/audio/
# (podcast files carry changing ads, so a time in the original does not land reliably).
# godlogic_clips.json: clip name -> source page, show, date, time and the words on the clip; quotes are checked against it.
# "cuts": the quotes taken from it, each with its own clip of only those words (Daniel 2026-12-28: "tighten the clip to just
# have the quoted audio"); a few words alone play the sentence they are in. Where the words alone don't show what he meant, the
# clip has the talk around them ("...-context", Daniel the same evening), and other quotes heard in it are "covered": they link to
# the recording only, and play_clips.json says which clip has them.
import os, re, sys, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, fslib
from fslib import sq

SLUG = 'godlogic'
UPDATED = 'December 30, 2026'
CLIPS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'godlogic_clips.json'), encoding='utf-8'))
USED = set()

def norm(t): return ' '.join(re.findall(r'[a-z0-9]+', re.sub(r'<[^>]+>', '', t).lower().replace("'", '').replace('\u2019', '')))
def checked(text, c):
    said = [norm(CLIPS[c]['text']), norm(CLIPS[c]['heard'])]
    for part in re.split(r'\.\.\.|\[[^\]]*\]', text):
        if not any(norm(part) in s for s in said): raise ValueError(f'not on clip {c}: {part}')
    USED.add(c)
def piece(text, c):
    """The clip with only the words quoted, or the whole one."""
    return CLIPS[c].get('cuts', {}).get(norm(text), c)
def label(c):
    m = CLIPS[c]; d = datetime.date.fromisoformat(m['date']); t = int(m['t'])
    ts = f'{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}' if t >= 3600 else f'{t // 60}:{t % 60:02d}'
    return f'{m["show"]}, {d:%B} {d.day}, {d.year}' + ('' if m['tiktok'] else f', at {ts}')
def gq(text, c, also=None):
    """A block quotation of GodLogic, linked to its source and to our clip of him saying it."""
    checked(text, c)
    if norm(text) in CLIPS[c].get('covered', []): return f'<blockquote class="tp"><p>{text} (<a href="{CLIPS[c]["url"]}">{label(c)}</a>)</p></blockquote>'
    return f'<blockquote class="tp"><p>{text} (<a href="{CLIPS[c]["url"]}">{label(c)}</a> · <a href="audio/{piece(text, c)}.mp3">listen</a>)</p></blockquote>'
def il(text, c):
    """An inline quotation of GodLogic, linked to our clip of him saying it."""
    checked(text, c)
    if norm(text) in CLIPS[c].get('covered', []): return f'"<a href="{CLIPS[c]["url"]}">{text}</a>"'
    return f'"<a href="audio/{piece(text, c)}.mp3">{text}</a>"'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'
def S(book, ch, v1, v2=None):
    if book in fslib.DARWIN: return darwin(book, ch, v1, v2)
    return rendering('', book, ch, v1, ref=f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else ''))
def own_note(html):
    """A footnote of the article's own (not on a quoted verse); it joins the list at the end."""
    common.NOTE_ID[0] += 1; nid = common.NOTE_ID[0]
    common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p data-own="1">{fslib.linkify(html)}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup>'

YT = 'https://www.youtube.com/@GodLogicApologetics'
REPORT = 'https://godreports.com/2024/07/god-logic-in-the-hunt-for-dawahs-in-england-and-elsewhere'
def quran(s, a, z=None): return f'<a href="https://quran.com/{s}/{a}{"-" + str(z) if z else ""}">S. {s}:{a}{"-" + str(z) if z else ""}</a>'

Q(S('Romans', 9, 18, 20))
P('GodLogic is the name used by Avery Austin Jr., who debates Muslims, ' + A('jw', 'Jehovah\'s Witnesses') + ', ' + A('mormonism', 'Mormons') + ', Unitarians and <a href="../fallenstate/hebrew-israelite/">Hebrew Israelites</a> on his <a href="' + YT + '">YouTube channel</a>,'
  + own_note('The channel is GodLogic Apologetics; the same man posts on TikTok as god_logic. His name is given in "<a href="' + REPORT + '">God Logic, in the hunt for \'dawah-gandists\' in England and elsewhere</a>" (GodReports, July 2024), which says he grew up in a church where his father was the pastor. '
             'An archived copy of the channel page is at <a href="https://archive.is/newest/' + YT + '">archive.is</a>.')
  + ' on TikTok, and as a guest on other people\'s podcasts. He also preaches in churches. He is known most of all for arguing against Islam.')
P('The Quran is false and Allah is a false god (see ' + A('quran', 'The Quran') + '). But a man may refuse a false god and still not know the true One. '
  'When GodLogic tells Muslims what is wrong with Allah, he says that Allah chooses who will believe, that Allah deceives, that Allah does evil, and that Allah looks like a man. '
  'Every one of these things is true of Yehvah. GodLogic thinks he is answering Muhammad, but he is answering back to God.')

H('I', 'What He Gets Wrong Most Often')
P('For this article Claude transcribed 84 debates, interviews and other long recordings of GodLogic and 299 of his TikTok videos, dated July 2023 to December 2026, and counted 225 statements that go against Scripture, about two thirds of them plainly and the rest arguably. '
  'Most are errors that Protestants and Catholics have in common, and other articles here answer them. These are the ones he repeats most.')
SUB('A', 'The Creed (46 times)')
P(il('One divine essence, one divine nature that consists of three distinct persons, inseparable', 'one-essence') + ' is how he defines God. To a church in November 2026 he said the Bible')
Q(gq('forces you to be Trinitarian. Like, you have no choice. It\'s either there\'s multiple gods in the Bible, or God exists as a multitude of persons.', 'forces-trinitarian'))
P('Scripture does not make us choose. "Yehvah is one" (' + r('Deuteronomy', 6, 4) + '), and He is also Gods:')
Q(S('Joshua', 24, 19))
P('"One essence" is the language of the creeds, and so is the denial that He is Gods. See ' + A('heisholygods', 'He Is Holy Gods', '#v-an-unholy-creed') + ', V. An Unholy Creed.')
SUB('B', 'God Became A Man (33 times)')
P(il('I don\'t believe that God is a man, essentially', 'man-essentially') + ', he tells a Muslim in a video posted in August 2026, and then,')
Q(gq('I do believe that God took on human nature eventually, but He\'s not essentially man like before.', 'not-man-before'))
P('But ' + sq('Yehvah is a man of war', 'Exodus', 15, 3) + ', and the Son was a Man before He was born of Mary: ' + sq('The second man is the lord out of heaven', '1 Corinthians', 15, 47) + '. See ' + A('lordisaman', 'The Lord Is A Man of War') + ' and section VI below.')
SUB('C', 'The Son\'s Place Under His Father Explained Away (39 times)')
P('The Lord says that ' + sq('my father is greater than I', 'John', 14, 28) + '. GodLogic says this is true only of the Son as a servant, and that the Father was not His God before He was born:')
Q(gq('Jesus, as the humble servant, humbles himself to the Father, took a lowly position, and in that way, the Father is greater than him in his flesh.', 'greater-in-flesh'))
Q(gq('It wasn\'t until he takes on flesh that the father becomes his God in that way.', 'becomes-his-god'))
P('But it is to the Son on His eternal throne that Scripture says "your God":')
Q(S('Hebrews', 1, 8, 9))
P('After He had ascended, Paul still wrote that ' + sq('Christ\'s head is the God', '1 Corinthians', 11, 3) + ', and when all things have been subjected to Him, ' + sq('then the son himself will also be subjected to the one who subjected all things to him', '1 Corinthians', 15, 28) + '. '
  'See ' + A('lordisaman', 'The Lord Is A Man of War', '#iii-distinctions-between-the-father-and-the-son') + ', III. Distinctions Between The Father and The Son. Two more errors of this kind are taken up in section VIII below and section IX below.')
SUB('D', 'Tradition (14 times)')
P('Asked how to tell who is a Christian and who is not, he answered,')
Q(gq('It\'ll be early tradition and early in the scriptures. So a tandem of both can give us a measuring stick of who is and who isn\'t.', 'measuring-stick'))
P('The Lord\'s measure is His word: ' + sq('If you remain in my word, truly you are my disciples', 'John', 8, 31) + '. Of men who set their tradition beside it He says, ' + sq('leaving the commandment of God, you hold the tradition of men', 'Mark', 7, 8) + '. '
  'See ' + A('earlychurchfathers', '"Early Church Fathers" were Catholic') + '.')
SUB('E', 'Bible Facts (11 times)')
P('He says Israel ' + il('was only supposed to be in the wilderness for 40 days', 'forty-days') + '. The forty days were the days of spying out the land, and Israel wandered forty years, ' + sq('a day for a year', 'Numbers', 14, 34) + '. '
  'He says that when Genesis 3:15 speaks of the woman\'s seed, ' + il('women don\'t have seed. Men have seed. But there was one woman who had her own seed', 'her-own-seed') + ', meaning Mary. Genesis itself speaks of Hagar\'s seed and Rebekah\'s (' + r('Genesis', 16, 10) + '; ' + r('Genesis', 24, 60, '24:60') + '). '
  'He says the one who heard the word and fell away was ' + il('the seed who was fallen on good ground', 'good-ground') + '. The Lord says it was ' + sq('the one sown upon the rocky ground', 'Matthew', 13, 20) + '.')
SUB('F', 'Man\'s Decision (8 times)')
P(il('You believe in him and who he truly is, make him your Lord in your heart and your life, and boom', 'make-him-lord') + ', he says of how a man is saved. No man makes Him Lord. ' + sq('God has made him both Lord and Christ', 'Acts', 2, 36) + ', and those who receive Him are born ' + sq('not of blood, nor of the will of the flesh, nor of the will of man, but of God', 'John', 1, 13) + '. '
  'See <a href="../charlie-kirk/#ii-a-gospel-of-man-s-decision">Charlie Kirk Is In Hell</a>, II. A Gospel Of Man\'s Decision.')
SUB('G', 'One Faith With Catholics And The Orthodox (7 times)')
P('On a stream with <a href="../fallenstate/jay-dyer/">Jay Dyer</a>, who is Eastern Orthodox, he said in September 2024,')
Q(gq('So, this is where we don\'t have denominational battles. You have Orthodox, Catholics, Protestants joining together to spread the gospel with one mission: that\'s spreading the kingdom of Jesus Christ.', 'no-battles'))
P('The Roman Catholic and the Orthodox preach another gospel (see ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#vi-false-gospel') + ' and <a href="../orthodoxy/">Eastern Orthodoxy Leads To Hell</a>), and Paul does not join with those who do:')
Q(S('Galatians', 1, 8, 9))

H('II', 'The Right God To Refuse')
P('Not everything GodLogic says about Islam is wrong. He says this, more than almost anything else:')
Q(gq('Allah is very clear in the Quran that He is not a father to anyone. He says in chapter 19, verse 93: He says, There\'s none in the heavens or the earth that can come to the most beneficent except as a slave. You cannot come to him as a son, whether it\'s metaphorical, literal, whatever.', 'no-father'))
P('That is what the Quran says (' + quran(19, 88, 93) + '), and it is enough. A god with no Son is not God:')
Q(S('1 John', 2, 22, 23))
P('No angel and no vision in a cave can change this, for even ' + sq('a messenger out of heaven', 'Galatians', 1, 8) + ' who preaches something else is accursed. GodLogic is also right that the Quran calls the earlier Scriptures true and then contradicts them, which Darwin Fish shows in '
  + A('quran', 'The Quran', '#i-the-hypocrisy-of-the-revelation') + ', I. The Hypocrisy of the "Revelation," and III. The False God Of The Quran.')
P('Even here he puts the creed ahead of the Son. Asked how to show a Muslim that Allah is not Yehvah, he said,')
Q(gq('You ask them, Is Allah a Trinity? They\'ll tell you no. Well, Yahweh is a Trinity. So that\'s a different God.', 'not-a-trinity'))
P('John\'s test is the Son, and not a word that is nowhere in the Bible. And when GodLogic goes on to say what kind of god Allah is, he stops arguing from Scripture and argues from what men think a god ought to be. The next four sections are about that. '
  'They are no defense of Allah, who is nothing (' + r('1 Corinthians', 8, 4) + '). They are about Yehvah, whom these arguments condemn.')

H('III', '"That Wouldn\'t Be Just"')
P('In August 2026 GodLogic debated a Muslim on the question, "Which Religion is Satanic?" He had him read ' + quran(81, 28, 29) + ', which says that no one wills to go straight unless Allah wills it, and pressed him:')
Q(gq('Okay, but you can\'t choose unless He chooses for you, right? Yeah. So your choice isn\'t really yours, it\'s his.', 'not-yours-its-his'))
Q(gq('And so, whether the choice is good or the choice is bad, Allah is choosing whether or not people choose to do good or bad and then punishing them for it, which would be a satanic religion because that wouldn\'t be just.', 'satanic-not-just'))
P('He uses a saying of Muhammad the same way (<a href="https://sunnah.com/muslim:2662c">Sahih Muslim 2662c</a>), in which Allah made some for paradise and some for hell while they were still in their fathers\' loins. GodLogic holds up the thought of one going to hell '
  + il('because Allah created them for hell. Even if they didn\'t do anything wrong', 'created-for-hell') + '. And to a woman who had left Islam after debating him about free will he said,')
Q(gq('the Quran demonstrates it doesn\'t matter what you do, it\'s not your choice. You are a believer based upon Allah, and you are a disbeliever based upon Allah. And then He\'s gonna send you to heaven or paradise based off of His own decision.', 'doesnt-matter'))
P('Put the true God\'s name where he says "Allah," and most of this is what Scripture teaches. What a man does does matter, for God is the one ' + sq('who will render each according to his work', 'Romans', 2, 6) + '. But who believes and who does not is God\'s own decision. He chose between Jacob and Esau when they were in the womb and had done nothing:')
Q(S('Romans', 9, 11, 18))
P('The very next words are GodLogic\'s objection, and God\'s answer to it, ' + '<a href="#top-quote">quoted at the top</a>: "Why does he still find fault? For who has resisted his plan?" "O man, who are you who answers back to the God?" Paul goes on:')
Q(S('Romans', 9, 21, 23))
Q(S('Proverbs', 16, 4))
P('GodLogic says that would not be just. Paul raises the same charge himself and answers it: ' + sq('There is not unrighteousness with the God, is there? May it not be!', 'Romans', 9, 14) + ' God is not measured by our justice. ' + sq('For all his ways are justice', 'Deuteronomy', 32, 4) + '.')
P('A questioner at the same debate brought up Pharaoh, and predestination, and asked GodLogic how he himself dealt with "the same thing that you kind of put on him." He answered,')
Q(gq('When God says that he hardened Pharaoh\'s heart, this isn\'t God forcing Pharaoh to choose evil, but this is God taking his hand off of Pharaoh and giving him over to his desires.', 'pharaoh'))
P('That is not what God says. Before Moses had spoken one word to Pharaoh, Yehvah said,')
Q(S('Exodus', 4, 21))
P('He says "I will harden his heart," and not that He would let go of it. Paul sums it up, ' + sq('who he wills he hardens', 'Romans', 9, 18) + '. A minute later GodLogic said of ' + r('Ephesians', 2, 8) + ' that ' + il('the free gift is from God, not your faith', 'doesnt-choose') + ', and,')
Q(gq('He didn\'t force you to believe, He doesn\'t choose for you to believe', 'doesnt-choose'))
P('But the Lord says, ' + sq('no one is able to come to me unless it has been given him from my father', 'John', 6, 65) + '. Paul says it was ' + sq('granted', 'Philippians', 1, 29) + ' to us to believe. And Luke writes of the nations at Antioch,')
Q(S('Acts', 13, 48))
P('GodLogic says otherwise when he is not arguing with a Muslim. In a video posted in December 2026 he tells a woman who thinks he should not debate Muslims,')
Q(gq('it\'s the Holy Spirit that convinces the heart, and it\'s the grace of God that someone comes into the faith. It\'s not by your own doing.', 'not-your-own-doing'))
P('That is true, and it is the very thing he called satanic in Allah: ' + il('your choice isn\'t really yours, it\'s his', 'not-yours-its-his') + '. The Muslim has the wrong god, but GodLogic did not show it by this. He showed only that his argument is against what God says of Himself. '
  'See ' + A('calvinarmin', 'Calvinism &amp; Arminianism, Neither Are In The Truth', '#ii-unconditional-election-or-conditional-election-john-calvi') + ', II. Unconditional Election, and ' + A('howcanagodoflovesendpeopletohell', 'How Can A God Of Love Send People To Hell?') + '.')

H('IV', '"The Greatest Of All Deceivers"')
P('The Quran calls Allah the best of planners, or of schemers (' + quran(3, 54) + '), and says that the crucifixion of Jesus was only made to appear so (' + quran(4, 157) + '). GodLogic makes much of this. He tells how he goes about')
Q(gq('showing them how Allah is really the devil and not in disguise, but really the devil, the greatest of all deceivers and whatnot', 'greatest-deceiver'))
P('and when Muslims say that the books the Quran confirms were corrupted, he answers,')
Q(gq('Or maybe Allah is playing games with us, and he\'s a deceitful liar and a Satan. And he says he\'s telling them, yeah, the Quran is confirming corrupted books on purpose to mislead us.', 'playing-games'))
P('Of the crucifixion he says there are two problems:')
Q(gq('Prophecy, God said it would happen, and so if it didn\'t, then he\'s a liar. And then two, the confusion and the deception that it causes because he made it look like it happened without sending clarification until 600 years later.', 'confusion-deception'))
P('The first is sound. God said by the prophets that the Christ would be killed (' + r('Isaiah', 53, 8) + '-10), and God ' + sq('cannot lie', 'Titus', 1, 2) + '. That alone shows the Quran to be false. But the second is not. A god is not shown to be Satan because he misleads men on purpose. Yehvah says that He does:')
Q(S('Ezekiel', 14, 9))
Q(S('1 Kings', 22, 20, 23))
Q(S('2 Thessalonians', 2, 11, 12))
P('The Lord told His disciples why He spoke to the multitudes in parables:')
Q(S('Mark', 4, 11, 12))
P('He left them without clarification, and He did it so that they would not understand. God does not lie. He sends the lie to those who do not love the truth, and He is righteous in it. See ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')
P('GodLogic says of Muhammad himself,')
Q(gq('I think that he was deceived. I think an evil, he had an, in an encounter with an evil spirit that deceived him.', 'evil-spirit'))
P('That may well be. But who sent the spirit that deceived Ahab? ' + sq('Yehvah has given a spirit of deception into the mouth of all these your prophets', '1 Kings', 22, 23) + '. Islam is not God\'s word, but it is God\'s work, as all things are (' + r('Romans', 11, 36) + '), '
  'and those who do not receive the love of the truth believe the lie because He has sent it. A man who teaches Muslims that a god who deceives must be the devil has taught them that the God of Ezekiel is the devil.')
Q(S('Isaiah', 5, 20))

H('V', '"A God That Does Evil"')
P('In June 2026 GodLogic posted a video titled "Allah Gives People Cancer?!" The Muslim says that Allah sends down both the illness and the cure. GodLogic answers with what he himself calls ' + il('an atheist argument', 'cancer') + ':')
Q(gq('Is it wrong for Allah to give an innocent baby cancer for no reason? ... Do you agree that to inflict an innocent human being without cause is evil?', 'cancer'))
P('The Muslim says that Allah is the creator of both good and evil, and does evil only in the sense that ' + il('He creates the act', 'cancer') + '. GodLogic ends,')
Q(gq('I don\'t even know how you can trust a God that does evil.', 'cancer'))
P('Then he cannot trust Yehvah:')
Q(S('Isaiah', 45, 7))
Q(S('Amos', 3, 6))
Q(S('Exodus', 4, 11))
P('"I strike and I heal," He says (' + r('Deuteronomy', 32, 39) + '). When David sinned, it was the child who was struck: ' + sq('And Yehvah struck the child whom Uriah\'s woman bore to David, and he became sick', '2 Samuel', 12, 15) + '. '
  'As for inflicting a man without cause, these are God\'s own words about Job, whose sons and daughters had just been killed:')
Q(S('Job', 2, 3))
P('Job knew whose hand it was, and he trusted Him: ' + sq('Shall we indeed accept the good from the Gods, and shall we not accept the bad?', 'Job', 2, 10) + ' And there was One who had done no wrong at all:')
Q(S('Isaiah', 53, 9, 10))
P('If it is enough to say that the one who suffers is innocent, then the cross is evil and the Father cannot be trusted. God had His reason at the cross, and He has His reason in all that He does, whether He tells us or not. GodLogic\'s argument is the atheist\'s, as he says, and it does not become true when a man borrows it to use on Allah. '
  'God creates the bad and is not wicked in it: ' + sq('Far be it from God to do wickedness, and from the Almighty to do injustice', 'Job', 34, 10) + '.')
P('What does GodLogic say when the God in question is his own? Asked at a church in November 2026 what to say to those who suffer, and speaking himself of a baby who died or was born with a defect, he said to assure them of')
Q(gq('the type of world we\'re in and how God never designed it this way', 'never-designed'))
P('Scripture says God subjected the creation to futility, ' + sq('not willingly, but because of the one who subjected upon hope', 'Romans', 8, 20) + ', and that He ' + sq('works the all according to the counsel of his will', 'Ephesians', 1, 11) + '. '
  'When the disciples asked about a man blind from birth, the Lord did not tell them God never designed it. He said it was so ' + sq('that the works of God might be manifested in him', 'John', 9, 3) + '. And to the rapper Lecrae he explained suffering this way:')
Q(gq('God knows all things, He has all wisdom, and He\'s able to see the good out of suffering when we can\'t.', 'good-out-of-suffering'))
P('That is what the Muslim had tried to tell him: ' + il('we don\'t know what the destiny of that baby was', 'cancer') + '. GodLogic would not take that answer for Allah, but he gives it for God.')
Q(S('Proverbs', 20, 10))
P('See ' + A('letusreason', 'Let Us Reason Ministries Is Not Biblically Reasonable', '#vii-the-origin-of-evil') + ', VII. The Origin of Evil.')

H('VI', '"Allah Looks Exactly Like A Man"')
P('Muhammad said that Allah made Adam in his own image (<a href="https://sunnah.com/muslim:2612e">Sahih Muslim 2612e</a>). GodLogic mocks it:')
Q(gq('according to your hadith, Allah looks exactly like a man. Your Allah has a hand, your Allah has a foot, your Allah has, well, two right hands, really. That\'s kind of confusing. That\'s not necessarily a human-like, but some type of strange creature. Yeah, your Allah has a face.', 'looks-like-a-man'))
P('The words he is laughing at were Moses\' long before they were Muhammad\'s:')
Q(S('Genesis', 1, 26, 27))
P('Yehvah has feet, and the elders of Israel saw what was under them:')
Q(S('Exodus', 24, 9, 11))
P('He has a hand, a back and a face:')
Q(S('Exodus', 33, 20, 23))
P('And when Ezekiel saw Him on His throne, He looked like a man:')
Q(S('Ezekiel', 1, 26, 28))
P('Is this "some type of strange creature"? What GodLogic says to shame the Muslim, he says to shame Moses and Ezekiel. Then he gives the Muslim the one thing he should never have given him:')
Q(gq('the Muslims are right in that God entering into creation, taking on flesh, is beneath his majesty. They\'re right. They\'re right. That absolutely goes against the holiness and perfection of God.', 'beneath-majesty'))
P('He says this to praise the love of God, who left His throne, he goes on, and came down among sinful men to die for them. That is love indeed (' + r('Romans', 5, 8) + '). But the Muslims are not right. God does nothing against His holiness. He is ' + sq('righteous in all his ways, and kind in all his works', 'Psalm', 145, 17) + '. The Son ' + sq('humbled himself', 'Philippians', 2, 8) + ', and His lowliness is part of His glory, not a stain on it (' + r('Matthew', 11, 29) + '). '
  'That ' + sq('God was manifested in flesh', '1 Timothy', 3, 16) + ' is the mystery of godliness. And it was not strange for God to be seen as a man, since man was made in His image from the beginning. '
  'The Muslim denies the Son because he thinks flesh is unworthy of God, and GodLogic told him he is right to think so.')
P('He tells his own hearers the same: ' + il('There\'s nothing in creation that is like your God', 'nothing-like-god') + '. Scripture does say, ' + sq('there is none like me', 'Isaiah', 46, 9) + '. Yet it also says man was made ' + sq('according to our likeness', 'Genesis', 1, 26) + ', and Paul calls man ' + sq('image and glory of God', '1 Corinthians', 11, 7) + '. '
  'And in the debate on which religion is satanic, when he was asked why he believes, he gave as a reason ' + il('the continuity of the prophets, what they teach about God coming in human form', 'god-in-human-form') + '. So the prophets taught that God comes in human form, and it is a joke when Muhammad says that Allah looks like a man. '
  'See ' + A('lordisaman', 'The Lord Is A Man of War', '#v-does-god-have-a-body') + ', V. Does God Have A Body?')

H('VII', '"There Isn\'t One Prophet"')
P('Muhammad said that the angel who came to him in the cave pressed him three times until he could not bear it, and that he went home trembling (<a href="https://sunnah.com/bukhari:3">Sahih al-Bukhari 3</a>). To GodLogic this proves that it was a demon:')
Q(gq('There isn\'t one prophet that was oppressed, that was frightened, that felt like they were demon-possessed.', 'not-one-prophet'))
Q(gq('You\'ll never ever see where an angel comes up and oppresses the person that they\'re coming to, right?', 'no-angel-oppresses'))
P('He names Gabriel and Daniel to show the difference, because Gabriel helped Daniel up. But Daniel says, ' + sq('when he came, I was afraid and fell upon my face', 'Daniel', 8, 17) + ', and afterward he ' + sq('was sick for days', 'Daniel', 8, 27) + '. And this same Gabriel came to Zacharias:')
Q(S('Luke', 1, 18, 20))
P('To Balaam, whom Peter calls a prophet (' + r('2 Peter', 2, 16) + '), the messenger of Yehvah came with a drawn sword and said, ' + sq('now I also would have killed you', 'Numbers', 22, 33) + '. And to Moses came Yehvah Himself:')
Q(S('Exodus', 4, 24))
P('Fear and a heavy hand prove nothing, one way or the other. Neither do slaves or wives. Among the things about Muhammad that shake Muslims, GodLogic lists')
Q(gq('Finding out that Muhammad had slaves and didn\'t free all slaves like they\'re told', 'muhammad-slaves'))
P('and among the marks of a ' + il('false messenger', 'false-messenger') + ' he names ' + il('promoting multiple wives', 'false-messenger') + '. The Law that Yehvah gave by Moses says of slaves from the nations,')
Q(S('Leviticus', 25, 44, 46))
P('and Yehvah said to David by the prophet Nathan,')
Q(S('2 Samuel', 12, 8))
P('Abraham was a prophet (' + r('Genesis', 20, 7) + '), and he had slaves and more than one woman. So did Jacob. If these things make a false prophet, they fall with Muhammad. '
  'They trouble people now because the world is against them, and not because God is. See ' + A('slavery', 'Slavery') + ' and ' + A('polygamy', 'Polygamy') + '. '
  'Muhammad had plenty else to answer for, but Scripture gives a test that needs none of this. It asks which God a prophet leads men to:')
Q(S('Deuteronomy', 13, 1, 3))
P('Muhammad spoke for a god who has no Son. By that he is known.')

H('VIII', 'Nor The Son')
P('Muslims bring up the Lord\'s words about the day of His coming:')
Q(S('Mark', 13, 32, 35))
P('They say that since He did not know, He is not God. GodLogic answers, in at least eight recordings, that He did know:')
Q(gq('Jesus isn\'t talking about cognitive, his own cognitive knowledge, but he\'s talking about declarative knowledge, meaning it\'s not for anyone, not man, not himself, or the angels to make known or declare the hour', 'declarative'))
Q(gq('Not that Jesus is ignorant of the hour, but it\'s not for anyone, not the angels, not anyone else or himself to declare or make it known.', 'not-ignorant'))
P('The Lord did not say "no one declares." He said "no one knows." The same word comes twice more in the next breath, "you do not know when the time is," and "you do not know when the Lord of the house is coming," and there it cannot mean "you do not declare." '
  'He points to Paul, who ' + sq('determined not to know anything among you except Joshua Christ, and him crucified', '1 Corinthians', 2, 2) + '. But Paul says that he determined it. The Son says that He does not know.')
P('Nor does his reading hold together. In one of these answers, after saying that it is not for the Son to declare the day, he says,')
Q(gq('whenever the father announces or declares something, he does it through the son.', 'through-the-son'))
P('Then it would be for the Son to declare it after all. He leans on a Jewish wedding custom in which the father announces a day that the groom already knows, but that is not in Scripture. '
  'And he tells us why he will not take the words as they stand. Of another explanation, that the Son did not know because He had veiled the knowledge from Himself, he says,')
Q(gq('the problem with that explanation is that it leaves a hole in it, because what about the Holy Spirit?', 'leaves-a-hole'))
P('If the Lord\'s words leave a hole in a doctrine, the doctrine is wrong, and not the words.')
P('Peter did say to Him, ' + sq('Lord, you know all things', 'John', 21, 17) + '. The Son tells us Himself how He knows: ' + sq('the father loves the son and shows him all things that he does', 'John', 5, 20) + ', and ' + sq('just as my father teaches me, these I speak', 'John', 8, 28) + '. What the Father kept in His own authority (' + r('Acts', 1, 7) + ') He said He did not know.'
  + own_note('Before He destroyed Sodom, Yehvah said, ' + sq('I will go down now and I will see whether they have done altogether according to the outcry against it that has come to me, and if not, I will know', 'Genesis', 18, 21) + '. '
    'He went down to find out for certain, and He says He would know once He had gone. When Abraham had bound Isaac, He said, ' + sq('now I know that you fear Gods', 'Genesis', 22, 12) + '. '
    + sq('His understanding has no number', 'Psalms', 147, 5, ref='Psalm 147:5') + ', and yet this is how He speaks of His own knowing. It is a mystery, and it is to be believed as it is written. If Yehvah speaks this way of Himself, it is no strange thing for the Son to say that He does not know the day. '
    'Darwin Fish sets Genesis 18:21 beside Mark 13:32 in ' + A('westminster', 'Westminster Confession of Faith', '#iv-false-god') + ', IV. False God, B. No Contingencies, No Uncertainty, and says, "Jesus\' own return is uncertain to Him. He knows not when."') + ' '
  'And this did not end when He left the earth. The last book of the Bible opens,')
Q(S('Revelation', 1, 1))
P('The Muslim thinks that One who has a God over Him cannot be God, and so he throws out the Son. GodLogic half agrees with him, and so he explains away the verse. Scripture says both. Thomas called Him ' + sq('My Lord and My God!', 'John', 20, 28) + ' and He Himself said, ' + sq('my father is greater than I', 'John', 14, 28) + '. '
  'See ' + A('lordisaman', 'The Lord Is A Man of War', '#iii-distinctions-between-the-father-and-the-son') + ', III. Distinctions Between The Father and The Son.')

H('IX', '"Not My Will"')
P('On the night before He died the Lord prayed,')
Q(S('Luke', 22, 42))
P('Here are the Father\'s will and the Son\'s will, as plain as words can make them. GodLogic says that both of them are the Son\'s:')
Q(gq('So, yeah, so two distinct natures would mean that he has two distinct minds: a divine mind, a human mind, human will, divine will, which is why we see, like, for example, Jesus says, Let not my will be done but yours, because that human will he brings under subjection to the divine will.', 'two-minds'))
Q(gq('Jesus taking on a human nature acquires a human will that he submits to the divine will.', 'acquires-will'))
P('He holds that the Father and the Son have one divine will between them. Then when the Son said "not my will, but yours," the will He called the Father\'s was His own as well, and the will He called His own was only half of what He willed. He was not talking to Himself. He said, "Father."')
P('The Son had a will of His own that was not the Father\'s before He ever came to that garden, and before He was born:')
Q(S('John', 6, 38))
P('GodLogic has seen this. In December 2024 he was arguing with someone who holds that the Father and the Son are one person, and that only the flesh is speaking in this verse. GodLogic told him,')
Q(gq('the flesh did not come down from heaven, right? Okay. So the I who came down from heaven is not in flesh yet. Yet he says he\'s gonna do, not his own will, but the will of him who sent him.', 'own-will-before-flesh'))
P('He is wrong that the Son was not yet a Man (section I above), but the rest is right, and it takes away his human will and his divine will together. The One who came down out of heaven already had His own will, and already came to do Another\'s. '
  'So "not my will" needs no second will and no second mind. There is one Son, who says "I," and there is His Father, who is greater than He is. ' + sq('I do not seek my will, but the will of the father who sent me', 'John', 5, 30) + '.')
P('The teaching of two wills in Christ is nowhere in the apostles\' writings. It was decreed by a council at Constantinople in 681, and when GodLogic explains Christ\'s two minds, he himself looks to how the word was used "in the councils."')
Q(S('Colossians', 2, 8))

H('X', 'The Father Worships No One')
P('Muslims also say that Jesus cannot be God because He worshiped God. GodLogic answers that the worship goes both ways:')
Q(gq('I would say in our paradigm the Father also worships and glorifies the Son.', 'father-worships'))
Q(gq('if within the essence of God, the persons share and cooperate in perfect love, it shouldn\'t surprise us that the persons would worship each other', 'worship-each-other'))
P('It does surprise us, because Scripture never says it. The Father does glorify the Son (' + r('John', 17, 1) + ', 5), but to glorify is not to worship. He glorifies us too: ' + sq('whom he justified, these also he glorified', 'Romans', 8, 30) + '. Does He worship us?')
P('He who worships has a God. The Son has One, and says so, even in heaven:')
Q(S('John', 20, 17))
Q(S('Revelation', 3, 12))
P('The Father has no God, and nowhere does He call anyone His God. The Father calls the Son "God" (' + r('Hebrews', 1, 8) + ', quoted in section I above), and in the next verse He does not say "my God" but "your God." '
  'He commands worship for the Son, and He commands it of others: ' + sq('let all messengers of God worship him', 'Hebrews', 1, 6) + '. The Father Himself ' + sq('is seeking such to worship him', 'John', 4, 23) + '. '
  'GodLogic\'s answer comes from the creed. If the Father and the Son must be equal in every way, then whatever the Son does to the Father, the Father must do to the Son. It is "our paradigm," as he says, and not the word of God.')

H('XI', '"Not Our Job"')
P('GodLogic has spent years persuading people, yet he says,')
Q(gq('it is not our job to convince anyone. When we start to think that it is our job to convince the person we\'re talking to or to convince anybody, that\'s when we have stepped out of our bounds and out of our calling', 'not-our-job'))
Q(gq('it\'s not your job to convince that guy. You plant the seed. That is your only job.', 'only-job'))
P('It is true that no one plants or waters to any profit unless God gives the growth (' + r('1 Corinthians', 3, 6) + '-7). But the man who wrote that also wrote, ' + sq('Knowing, then, the fear of the lord, we persuade men', '2 Corinthians', 5, 11) + '. It was his custom (' + r('Acts', 17, 2) + '), and he did it for months on end:')
Q(S('Acts', 19, 8))
Q(S('Acts', 28, 23, 24))
P('Timothy was told that by his teaching he would ' + sq('save both yourself and those who hear you', '1 Timothy', 4, 16) + '. God does the convincing, and He does it by men who set out to convince. About a minute before he said "that is your only job," GodLogic had told the same church that in Acts the hearers ' + il('heard and were persuaded', 'were-persuaded') + '. Someone was persuading them.')
P('At the same time he puts his own work ahead of the gospel. Muslims, he says, will not receive the gospel if you simply preach it to them:')
Q(gq('I do not like when Christians think that they, if they preach to the Muslim, that they\'re gonna accept Christ. Meaning, they\'re going up there, hey, guys, you know, all respect, Jesus loves you. You know, and you know, I respect your religion. Jesus loves you and wants you to be saved. Repent of your sins.', 'never-work'))
Q(gq('What I\'ve noticed with Muslims, you have to break down the wall of Islam first. Then, miraculously, the gospel makes sense to them.', 'wall-first'))
P('A Christian should not tell a Muslim that he respects his religion, and it is right to pull down false reasonings (' + r('2 Corinthians', 10, 4) + '-5) and to ' + sq('reprove those who speak against it', 'Titus', 1, 9) + '. But it is not true that the gospel must wait until a debater has cleared the way for it. It clears its own way. '
  'It is ' + sq('power of God unto salvation to everyone who believes', 'Romans', 1, 16) + ', and Paul preached it to people who thought it was nonsense:')
Q(S('1 Corinthians', 1, 20, 25))
P('At Athens he told idolaters that God ' + sq('commands all men everywhere to repent', 'Acts', 17, 30) + '. He came to Corinth not with ' + sq('persuasive words of human wisdom', '1 Corinthians', 2, 4) + ', so that their faith ' + sq('would not be in wisdom of men, but in power of God', '1 Corinthians', 2, 5) + '. '
  'A man argued out of Islam by GodLogic\'s logic, who has learned that a God who chooses is satanic and a God who sends calamity cannot be trusted, has not been brought to the gospel. He has been given one more wall between him and Yehvah.')
P('He says he would tell a Muslim, ' + il('you probably are a good person having this conversation. You\'re a cool dude, cool girl. But you\'re not in line with Islam. Islam is a hate religion and it\'s evil and it\'s violent.', 'good-person') + ' '
  'So the religion is evil, but the person is probably good. Joshua said, ' + sq('There is no one good except one, God', 'Mark', 10, 18) + '. And of Jews and Greeks alike it is written, ' + sq('There is none righteous, not even one', 'Romans', 3, 9, 10) + '.')

H('XII', 'Conclusion')
P('GodLogic is well named. He has a picture of what God must be like, and he tests Allah by it. God must leave the choice to us. God must never deceive. God must do no evil. God must not look like a man. Allah fails the test. But Yehvah fails the same test, for He hardens whom He wills, He puts a spirit of deception in the mouth of prophets, He creates bad, and He is a man of war. '
  'Where the Scriptures about the Son do not fit the picture, GodLogic changes what they say, so that the Son knew what He said He did not know, had two wills where He spoke of one, and is worshiped by His own God.')
P('Yehvah said to a better man than this,')
Q(S('Job', 40, 2))
Q(S('Job', 40, 8))
P('Job put his hand over his mouth (' + r('Job', 40, 4) + '). GodLogic should do the same, and so should all who learned from him to speak this way, and repent, and believe what God says of Himself. The Muslim should not be put off by him. The God of the Bible is not the one GodLogic defends. He is the Father of the Lord Joshua Christ, He does as He pleases, and He commands you to repent and to honor His Son:')
Q(S('John', 5, 22, 23))
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

write(SLUG, 'Answer Back To God: The False Teaching Of GodLogic',
      f"by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · {UPDATED}",
      'Answer Back To God',
      "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
      'a footnote is kept only where it bears on the point. Each quotation of GodLogic was transcribed by Claude from the recording and links to the episode or video it is from and to a short clip of him saying it. '
      'Times are those of the copy Claude heard, and may differ a little where a podcast changes its advertisements.', sub='The False Teaching Of GodLogic')

p = f'{common.ROOT}/claude/{SLUG}/index.html'
s = fslib.linkify(open(p, encoding='utf-8').read())
open(p, 'w', encoding='utf-8').write(s)
unused = set(CLIPS) - USED
if unused: print('clips not used:', sorted(unused))
print('clips used:', len(USED))
