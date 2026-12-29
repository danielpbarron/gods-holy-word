# Builds docs/claude/rob-mccoy/index.html: "The False Teaching Of Rob McCoy", an article by Claude in the manner of
# Darwin Fish's articles, at Daniel's request (2026-12-20): Charlie Kirk's pastor, "focusing on doctrine not already
# covered in other articles", from transcripts Claude made of McCoy's own sermons. Listed under False Teachers as
# "Rob McCoy" (Daniel 2026-12-22); first published unlisted.
# Every McCoy quotation was transcribed by Claude from the Godspeak Calvary Chapel podcast audio (Buzzsprout, show 6238)
# with Whisper medium.en, and links to the second it starts. Transcripts: /mnt/project-files/rob-mccoy/transcripts/.
import os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import common, fslib

SLUG = 'rob-mccoy'
UPDATED = 'December 29, 2026'

EP = {  # Buzzsprout episode id: (title, date)
    '17718764': ('Endeavoring For Unity', 'August 22, 2025'),
    '15918798': ('Can You Lose Salvation', 'October 13, 2024'),
    '16886168': ('Is This Dividing The Church?', 'March 30, 2025'),
    '17379636': ('Doctrine Of Demons', 'June 22, 2025'),
    '17572108': ('Has God Cast Away His People', 'July 27, 2025'),
    '12729659': ('What Is Replacement Theology', 'April 26, 2023'),
    '16041352': ('No Other Doctrine', 'November 3, 2024'),
    '17843044': ("Charlie Kirk: Martyr's Seed Of Revival", 'September 14, 2025'),
    '19153287': ('The Fourth Turning', 'May 10, 2026'),
}
PAGE = {'17718764': '17718764-endeavoring-for-unity-romans-16-17-20-pastor-rob-mccoy', '15918798': '15918798-can-you-lose-salvation-philippians-4-1-8-pastor-rob-mccoy', '16886168': '16886168-is-this-dividing-the-church-luke-9-46-62-pastor-rob-mccoy', '17379636': '17379636-doctrine-of-demons-1-timothy-4-1-11-pastor-rob-mccoy', '17572108': '17572108-has-god-cast-away-his-people-romans-11-1-36-pastor-rob-mccoy', '12729659': '12729659-what-is-replacement-theology-pastor-rob-mccoy', '16041352': '16041352-no-other-doctrine-1-timothy-1-3-11-pastor-rob-mccoy', '17843044': '17843044-charlie-kirk-martyr-s-seed-of-revival-joshua-1-1-3-pastor-rob-mccoy', '19153287': '19153287-the-fourth-turning-john-2-1-5-pastor-rob-mccoy'}  # the episode's page on Buzzsprout; ?t= opens the player at that second
def at(eid, sec): return f'https://www.buzzsprout.com/6238/episodes/{PAGE[eid]}?t={sec}'
def stamp(sec): return f'{sec // 60}:{sec % 60:02d}'
def mq(text, eid, sec):
    """A block quotation of McCoy, linked to the second of the sermon where it begins."""
    t, d = EP[eid]
    return f'<blockquote class="tp"><p>{text} (<a href="{at(eid, sec)}">Rob McCoy, "{t}," Godspeak Calvary Chapel, {d}, at {stamp(sec)}</a>)</p></blockquote>'
def il(text, eid, sec): return f'"<a href="{at(eid, sec)}">{text}</a>"'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'
def S(book, ch, v1, v2=None):
    if book in fslib.DARWIN: return darwin(book, ch, v1, v2)
    return rendering('', book, ch, v1, ref=f'{book} {ch}:{v1}' + (f'-{v2}' if v2 and v2 != v1 else ''))
def own_note(html):
    """A footnote of the article's own (not on a quoted verse); it joins the list at the end."""
    common.NOTE_ID[0] += 1; nid = common.NOTE_ID[0]
    common.ALL_NOTES.append(f'<li id="n-{nid}"><a class="n" href="#r-{nid}">{roman(nid)}</a><div><p data-own="1">{html}</p></div></li>')
    return f'<sup class="fn"><a href="#n-{nid}" id="r-{nid}">{roman(nid)}</a></sup>'

TPF = 'https://tpusafaith.com/'
FOX = 'https://www.foxnews.com/lifestyle/who-pastor-rob-mccoy-charlie-kirks-pastor-delivers-emotional-tribute-memorial'
KCLU = 'https://www.kclu.org/covid-19/2020-04-05/south-coast-city-councilman-resigns-as-church-where-he-is-pastor-breaks-rules-holds-communion'
MAYOR = 'https://archive.org/details/toaksca-2019_State_of_The_City_Address_-_Mayor_Rob_McCoy_City_of_Thousand_Oaks'
FEED = 'https://www.buzzsprout.com/6238'
KIRK = '<a href="../charlie-kirk/">Charlie Kirk Is In Hell</a>'

Q(S('2 Timothy', 4, 3, 4))
P('Rob McCoy was the pastor of <a href="../charlie-kirk/">Charlie Kirk</a>. For 25 years he led <a href="' + FOX + '">Godspeak Calvary Chapel in Thousand Oaks, California</a>, '
  'and in 2021 he co-founded <a href="' + TPF + '">Turning Point USA Faith</a> with Kirk.' + own_note('Turning Point USA Faith (TPUSA Faith, also called Turning Point Faith) is the church branch of Turning Point USA, the organization Charlie Kirk founded. Its website says it "exists to unite the Church around primary doctrine and to eliminate wokeism from the American pulpit," and that it is "dedicated to empowering Christians to put their faith into action," equipping them "to defend our God-given rights" and to "articulate the connection between Faith and Freedom." It works through pastors and church small groups and holds a monthly event it calls "Freedom Night in America." An archived copy of the website is at <a href="https://archive.is/newest/' + TPF + '">archive.is</a>.') + ' He was also a Thousand Oaks city councilman and, in 2019, the city\'s '
  '<a href="' + MAYOR + '">mayor</a>, and in 2020 he <a href="' + KCLU + '">resigned from the council</a> when his church held services against the county\'s COVID orders. '
  'He has since retired from the pulpit, though he still preaches there at times.' + own_note(
      'Sources for this article: McCoy\'s sermons on the church\'s own podcast, <a href="' + FEED + '">Godspeak Calvary Chapel</a> (Buzzsprout), of which this article '
      'quotes nine, from 2023 to 2026. Claude transcribed 23 of his sermons from the audio; every quotation here was checked against the recording, and each link opens the sermon at the second the quotation begins. '
      'McCoy has also been a guest on many podcasts and radio shows (Glenn Beck, James Dobson, Michael Knowles\'s <i>The Book Club</i>, <i>Under God</i> with Stephen Martin and others), '
      'and he co-hosts the <i>Faith Forward</i> podcast. No book of his could be found, except that in one sermon, speaking of the ten commandments, he thanks his church for buying "the book I wrote," his first, a children\'s book.'))
P('The faith of Charlie Kirk is answered in ' + KIRK + ', and the faith of Calvary Chapel in Darwin Fish\'s ' + A('smith1', 'Chuck Smith &amp; Calvary Chapel') + '. '
  'What is weighed here is what McCoy himself teaches from the pulpit, measured against the word of God. A pastor is a teacher, and a teacher will receive the greater judgment:')
Q(S('James', 3, 1))

H('I', 'Predestined But Not Predetermined')
P('In August 2025 McCoy told his church where he stands on God\'s choosing:')
Q(mq('In this room right now as we\'re sitting here, there are folks who consider themselves five-point Calvinists. I don\'t happen to be one of those. I don\'t believe in limited atonement, '
     'and some of you don\'t know what that is, and it doesn\'t matter. I\'m just telling you that there are folks. We\'ve had this discussion, and I\'m not an Arminiust either, which, you know, '
     'takes away the sovereignty of God, and it\'s all involved. I consider myself a biblicist. I believe that for God so loved the world that He gave His only begotten Son. '
     'I believe that we\'re predestined, but not predetermined.', '17718764', 1535))
P('And of the teaching that God chooses whom He will save:')
Q(mq('And it\'s unconditional election because we\'re all sinners. So God gets to pick who he wants and discard who he doesn\'t. I struggle with that', '17718764', 1657))
P('To be "predestined" is to be determined beforehand. That is what the word means, and Scripture says God works all things after the counsel of His own will:')
Q(S('Ephesians', 1, 4, 5))
Q(S('Ephesians', 1, 11))
P('And God does pick whom He wants. He chose Jacob and not Esau before either was born or had done anything good or bad, and to the man who "struggles with that" Paul answers, "O man, who are you who answers back to the God?":')
Q(S('Romans', 9, 11, 13))
Q(S('Romans', 9, 18, 21))
Q(S('Acts', 13, 48))
P('As Darwin Fish writes, "God has certainly chosen, before time began (2 Timothy 1:9), many to eternal torment and few to eternal life (Matthew 7:13-14; Romans 9:6-28)" '
  '(' + A('calvinarmin', 'Calvinism &amp; Arminianism, Neither Are In The Truth', '#ii-unconditional-election-or-conditional-election-john-calvi') + ', II. Unconditional Election). '
  'McCoy rejects the Calvinist and the Arminian both, but not for the truth. He keeps "predestined" as a word and takes away what it means, so that God does not determine who is saved. '
  'Then salvation is left to the will of man, as in the gospel he preaches: "if you want to repent of your sins and give your heart to Christ" '
  '(<a href="' + at('17718764', 1689) + '">at 28:09</a>). Scripture says it is "not of the one who wills, nor of the one who runs, but of God who has mercy" (' + r('Romans', 9, 16) + '). '
  'The decision gospel Calvary Chapel preaches is answered in ' + KIRK + ', II. A Gospel Of Man\'s Decision.')

H('II', 'Nothing To Fear')
P('In October 2024 McCoy preached a sermon titled "Can You Lose Salvation." He said,')
Q(mq('we can\'t motivate mankind by fear, because if you motivate mankind to a salvation by fear, you can also remove him from a relationship with God by fear. '
     'Bible says it\'s God\'s kindness that has led us to repentance.', '15918798', 1645))
P('But the Lord Himself motivated men by fear:')
Q(S('Luke', 12, 4, 5))
Q(S('Matthew', 10, 28))
P('The apostles did the same. "Knowing, then, the fear of the lord, we persuade men" (' + r('2 Corinthians', 5, 11) + '). '
  'And the very passage McCoy names says that God\'s kindness leads to repentance and, in the next breath, that the hard and unrepentant heart stores up wrath:')
Q(S('Romans', 2, 4, 6))
P('"The fear of Yehvah is the beginning of knowledge" (' + r('Proverbs', 1, 7) + '). To teach men not to fear God is to teach them to be fools (see ' + A('fearofgod', 'The True Fear of God', '#ii-false-fear') + ', II. False Fear). '
  'In the same sermon he said,')
Q(mq('You can\'t obtain it and you can\'t maintain it. That may be insulting, but it\'s true. If you can\'t earn it by good works and obedience, how can we say we have to maintain it '
     'through good works and obedience? If there was absolutely nothing we could do to earn it, how can we say there\'s something we must do to preserve it?', '15918798', 1887))
P('and near the end, ' + il('You can\'t earn it and you can\'t maintain it. Case closed.', '15918798', 3027) + ' '
  'It is true that God saved us "not out of works which are in righteousness which we did" (' + r('Titus', 3, 5) + '), and that God\'s elect will certainly be saved (' + r('Romans', 8, 29) + '-30). '
  'But Scripture does say there is something we must do. God "will render each according to his work" (' + r('Romans', 2, 6) + '), and He sets conditions on the end:')
Q(S('Colossians', 1, 21, 23))
Q(S('Hebrews', 3, 14))
Q(S('Hebrews', 10, 26, 27))
Q(S('Philippians', 2, 12, 13))
P('God working in us is the reason we work it out with fear and trembling, not a reason to have no fear. Darwin Fish answers the Calvinist and the Arminian on this together: '
  '"We might typically think that since God is doing it all, then we need to do nothing. But, in reality, just the opposite is true" '
  '(' + A('security', 'Eternal Security? Yes and No.', '#vi-his-conclusion') + ', VI. His Conclusion). The warnings are given so that the elect heed them, and those who go out are ' + fslib.sq('manifested that they all are not of us', '1 John', 2, 19) + '. '
  'McCoy\'s "case closed" leaves the warnings with nothing to say.')
P('Where this leads came out in March 2025. Speaking of those who call unbelieving Jews the synagogue of Satan, he turned to his church:')
Q(mq('Let me ask you this, how many of you profess Christ as your savior, raise your hand. All right, now it\'s gonna get real personal. I won\'t ask you to stand. '
     'Are you still a Christian if you\'ve participated in an abortion? The murder of another human being?', '16886168', 2353))
P('He gave no answer from Scripture. He went on to Confederate generals who were "believers" and fought for slavery, and asked, ' + il('Do they lose their salvation?', '16886168', 2434) + ' But Scripture answers his question:')
Q(S('1 John', 3, 15))
Q(S('1 Corinthians', 6, 9, 11))
P('A murderer can be forgiven. Paul himself persecuted the way ' + fslib.sq('unto death', 'Acts', 22, 4) + ' and ' + fslib.sq('received mercy', '1 Timothy', 1, 13) + ', and of the sinners he lists he says, ' + fslib.sq('these things some of you were', '1 Corinthians', 6, 11).replace('you were"', 'you <i>were</i>"')[:-1] + ', italics added). But a man who has done such a thing and does not repent is not a Christian, whatever hand he raises, and a pastor who comforts him otherwise is saying "Peace, peace," when there is no peace (' + r('Jeremiah', 6, 14) + ').')

H('III', 'Christ-Rejecting Jews')
P('McCoy has preached sermon after sermon against "replacement theology," the teaching that the church has replaced Israel. Darwin Fish teaches that God\'s promises to the twelve tribes, the land included, stand forever '
  '(' + A('jews', 'Ten Lost Tribes? &amp; Who Are The Jews?') + '), and that is not what is answered here. What is answered is what McCoy says of the Jews who reject Christ. In June 2025 he said,')
Q(mq('However, even though generally speaking, they have rejected their Messiah, the Jews are still God\'s people. He\'s not abandoned his own. That bothers some of you that I say that.', '17379636', 2242))
Q(mq('And no, they haven\'t disqualified themselves and been removed from the sovereign hand of God any more than you have. He has been placed in the father\'s hand, no man can remove. '
     'He\'s faithful to them when they\'re unfaithful, just like he\'s faithful to you when you\'re unfaithful.', '17379636', 2275))
P('"In the Father\'s hand, no man can remove" is what the Lord said of His sheep (' + r('John', 10, 28, ) + '-29). But in the same place He told the Jews who did not believe Him that they were not His sheep:')
Q(S('John', 10, 25, 26))
P('He told them who their father was:')
Q(S('John', 8, 42, 44))
Q(S('1 John', 2, 22, 23))
P('Paul, who loved his countrymen, said of the unbelieving branches, "for the unbelief they were broken off," and that they are "concerning the good news, enemies," '
  'even while "concerning the election, beloved because of the fathers" (' + r('Romans', 11, 20) + ', ' + r('Romans', 11, 28) + '). Their place is a promise to the fathers, not a standing they have while they reject the Son. '
  'And he says who a Jew is:')
Q(S('Romans', 2, 28, 29))
Q(S('Romans', 9, 6, 8))
P('As Darwin Fish writes, "\'Jew\' is a term used for the spiritual faith of Abraham" (' + A('jews', 'Who Are The Jews?', '#ii-the-jews') + ', II. The Jews). '
  'McCoy will not let the Lord\'s words in Revelation mean this. Of "those who say themselves to be Jews, and are not, but a synagogue of the Satan" (' + r('Revelation', 2, 9) + '; 3:9), he prayed,')
Q(mq('You were born a Jew. Our salvation comes through the Jew. The synagogue of Satan, we\'re legalists, as the scripture defines.', '16886168', 3971))
P('Scripture nowhere defines the synagogue of Satan as legalists. The Lord says they are "those who say themselves to be Jews, and are not," and Scripture has already said who is not a Jew (' + r('Romans', 2, 28) + '). He also said, in a sermon on Romans 11,')
Q(mq('Jews didn\'t kill Jesus, Romans did, actually man did. But most had been educated to say the Jews killed Jesus.', '17572108', 2962))
P('Peter told the men of Israel to their faces, "this Joshua whom you crucified" (' + r('Acts', 2, 36) + '), and Paul wrote of "the Jews, who both killed the lord Joshua and their own prophets":')
Q(S('Acts', 3, 13, 15))
Q(S('1 Thessalonians', 2, 14, 15))
P('Herod and Pilate "with nations and people of Israel" were all gathered against Him (' + r('Acts', 4, 27) + '). To say the Jews did not kill Jesus is to contradict the apostles. '
  'And McCoy calls the teaching he opposes "a doctrine of demons" (' + il('replacement theology along with many others is simply this, it\'s a doctrine of demons', '17379636', 1582) + '), '
  'though the doctrines of demons Paul names in that passage are forbidding to marry and commanding to abstain from foods (' + r('1 Timothy', 4, 1) + '-3).')

H('IV', '"Tertiary" Doctrine')
P('In November 2024 McCoy explained which doctrines matter:')
Q(mq('And in this day and age, if we\'re going to divide and pick fly poop out of pepper over non-essentials. You know, there\'s essentials in the Christian faith, '
     'but non-essentials, which I call tertiary theological positions, like women in ministry, it\'s a tertiary issue. I would say eschatology is a tertiary issue.', '16041352', 619))
P('God does not call His commands about women "tertiary." Paul wrote them as "the lord\'s commandments," and of the man who will not know it he said, ' + fslib.sq('let him be ignorant', '1 Corinthians', 14, 38) + ':')
Q(S('1 Corinthians', 14, 34, 37))
Q(S('1 Timothy', 2, 12, 13))
P('(See ' + A('women', 'Scriptural View Of Women', '#ii-authority') + ', II. Authority.) What Scripture teaches about the last things is not tertiary either; denying the resurrection to come overthrows faith (' + r('2 Timothy', 2, 17, ) + '-18). '
  'To sort God\'s word into essentials and non-essentials is the broad way, where "wide and broad makes room for many divergent views" '
  '(' + A('savednot', 'You Think You\'re Saved, But You\'re Not!', '#i-the-broad-way') + ', I. The Broad Way). The Lord said to teach them "to keep all things which I commanded you" (' + r('Matthew', 28, 20) + ').')
P('With the bar set there, McCoy can call a Roman Catholic his sister. In the same sermon he said of Catholics, ' + il('I think Catholics venerate her too much and I don\'t think Protestants venerate her enough', '16041352', 1145) + ' '
  '(of Mary; the error of "venerating" her is answered in ' + KIRK + ', III), and of the Roman Catholic activist Lila Rose,')
Q(mq('We hold many of the same fundamentals. Some of our doctrines are different. I hold her to be a believer in Jesus Christ. She\'s my sister in the Lord.', '16041352', 2740))
P('Rome teaches another gospel and a false Christ in the Mass (' + A('catholicism', 'Roman Catholicism Leads to Hell', '#vi-false-gospel') + ', VI. False Gospel; VII. A False Christ). '
  'As Darwin Fish wrote of Chuck Smith\'s same teaching, "If anything should be clear, Catholics are in no way part of the Body of Christ" '
  '(' + A('smith1', 'Chuck Smith &amp; Calvary Chapel', '#iii-ecumenical') + ', III. Ecumenical). In March 2025 McCoy spoke of Paula White, the President\'s religious adviser:')
Q(mq('She\'s prosperity gospel, which is heretical. I would never send anyone to her church or have her sit under her teaching.', '16886168', 727))
Q(mq('But what she\'s doing here, she\'s doing a pretty good job. I\'ve met her. She\'s a nice lady.', '16886168', 756))
P('And of his own appearances on <i>Flashpoint</i>, a program of Kenneth Copeland\'s ministry:')
Q(mq('and I got I got like picked on for being on flashpoint because Flashpoint is Kenneth Copeland Ministries, who\'s prosperity gospel. And I was telling Garrett and, and Mike, I said, I\'m on, '
     'you, you, are you upset with me because I\'m on a prosperity gospel channel? I mean, I don\'t hold any of that, but that\'s good work that\'s happening', '16886168', 1895))
P('He calls their gospel heresy and then calls their work good and stands on their platform. Scripture says what to do with a heretic and with one who brings another doctrine:')
Q(S('Titus', 3, 10, 11))
Q(S('2 John', 1, 9, 11))
P('His own text for a sermon that August was Romans 16:17, "note those who make the divisions and the offenses contrary to the teaching that you learned, and turn aside from them" (' + r('Romans', 16, 17) + '). '
  'He preached it as a call to unity.' + own_note('On the unity Scripture commands, see Darwin Fish\'s article ' + A('unity', 'The Unity of the Saints') + '.'))

H('V', 'Politics As The Gospel')
P('McCoy has made voting a command of God. To a pastor who told his church he would not vote for either candidate in 2024, he said, ' + il('It\'s Gnosticism.', '16041352', 3039) + ' Then to everyone:')
Q(mq('Folks, everyone in this room, if you profess Christ as your savior, and you don\'t vote, show me in the scriptures where you have that right when the Bible commands you to love your neighbor as yourself.', '16041352', 3053))
P('Scripture commands Christians to pray for kings and those in authority (' + r('1 Timothy', 2, 1, ) + '-2) and to be subject to them (' + r('Romans', 13, 1) + '). It nowhere commands them to vote. '
  'To bind men with a command God did not give is adding to His words:')
Q(S('Proverbs', 30, 5, 6))
Q(S('Matthew', 15, 9))
P('After Charlie Kirk was killed, McCoy went further:')
Q(mq('If pastors would make a stand and quit being gnostics, heretics, by saying, I don\'t do politics, politics is dirty. I just preach the gospel. You\'re a heretic, you are a gnostic. '
     'You can read about it, it was an early church heresy, and that\'s exactly what it was. Again, politics is the highest form of community.', '17843044', 3975))
P('In that sermon he likened Kirk to Moses, and said the churches were seeing ' + il('the outpouring of love for a man that contended for the gospel more than any pulpit in America', '17843044', 3846) + '. '
  'Scripture names no heresy called Gnostic. The denial it does name is not confessing "Joshua Christ having come in flesh" (' + r('1 John', 4, 2, ) + '-3; see ' + r('2 John', 1, 7) + '), and that has nothing to do with declining politics. '
  'And the apostle who said "I determined not to know anything among you except Joshua Christ, and him crucified" (' + r('1 Corinthians', 2, 2) + ') is the one McCoy\'s words call a heretic. '
  'The Lord said,')
Q(S('John', 18, 36))
Q(S('2 Timothy', 2, 3, 4))
P('"Just preaching the gospel" is not a heresy. It is what Christ commanded (' + r('Mark', 16, 15) + '), and what a pastor is to do "in season, out of season" (' + r('2 Timothy', 4, 2) + '). '
  'Whatever one thinks of voting, to call the man who only preaches Christ a heretic, and a political activist the greatest contender for the gospel, is to make politics the gospel. '
  'Kirk\'s gospel itself is answered in ' + KIRK + '.')

H('VI', 'The Fourth Turning')
P('In May 2026, on Mother\'s Day, McCoy preached from Ecclesiastes 3, "To everything there is a season," and spent the sermon on a secular theory of history, ' + il('from a book called The Fourth Turning that was written by two authors', '19153287', 1127) + '. '
  'The book, by William Strauss and Neil Howe (1997), says history moves in cycles of about eighty years, a "saeculum" of four "turnings" with four generational "archetypes" that come round again and again: prophets, nomads, heroes and artists. '
  'McCoy taught it as the meaning of Solomon\'s words:')
Q(mq('These cycles in life, the unraveling, and then finally the crisis. We\'re in a crisis right now. It began in 2008. There are, as we have come to understand, history is cyclical. '
     'Our education systems have disregarded this reality in favor of linear time.', '19153287', 1722))
P('Solomon was not teaching that history repeats in eighty year cycles, and the generations of the world are not "prophets." Scripture gives history a beginning, an end and a judgment, '
  'and it all goes one way, to the day He has appointed:')
Q(S('Acts', 17, 30, 31))
Q(S('Hebrews', 9, 27))
P('A pastor is to preach the word (' + r('2 Timothy', 4, 2) + '), not the philosophy of men:')
Q(S('Colossians', 2, 8))
Q(S('1 Corinthians', 2, 4, 5))

H('VII', 'Conclusion')
P('Rob McCoy preaches a predestination that determines nothing, a salvation with nothing to fear and nothing to keep, Christ-rejecting Jews who are still in the Father\'s hand, '
  'a "tertiary" word of God, a Catholic for a sister and a heretic\'s work for good work, and politics for the gospel. That is the broad way, and he was Charlie Kirk\'s pastor in it. '
  'What Scripture says of the one who "teaches differently and does not come to healthy words, those of our lord Joshua Christ" is plain:')
Q(S('1 Timothy', 6, 3, 5))
Q(S('Matthew', 7, 13, 14))
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

write(SLUG, 'The False Teaching Of Rob McCoy',
      f"by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish · {UPDATED}",
      'The False Teaching Of Rob McCoy',
      "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
      'a footnote is kept only where it bears on the point. Each quotation of Rob McCoy was transcribed by Claude from the audio of his sermons on the Godspeak Calvary Chapel podcast and links to that point in the recording.')

p = f'{common.ROOT}/claude/{SLUG}/index.html'
s = fslib.linkify(open(p, encoding='utf-8').read())
open(p, 'w', encoding='utf-8').write(s)
