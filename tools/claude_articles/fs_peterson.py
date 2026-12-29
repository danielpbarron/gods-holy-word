# Builds docs/claude/fallenstate/jesse-lee-peterson/index.html: one article on the doctrines Jesse Lee Peterson
# himself teaches on The Fallen State, gathered from every transcribed episode
# (the log is /mnt/project-files/fallenstate/contradictions/instances.jsonl).
import os, sys, re, json, html as _h
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *
import common

EPS = {}
for x in json.load(open('/mnt/project-files/fallenstate/episodes.json')):
    m = re.search(r'#(\d+)\)', x['t'])
    if m: EPS[m.group(1)] = x
def ep(num):
    """Switches quotations to episode num and returns a link to it with its date."""
    u = episode(num); x = EPS[num]
    d = datetime.strptime(x['d'][5:16], '%d %b %Y').strftime('%B %Y')
    return f'<a href="{u}">episode {num}</a> ({d})'
def e(num): episode(num); return ''
JLP = 'Jesse Lee Peterson'
ATC = lambda page, anchor, name: f'<a href="../../atc/{page}/#{anchor}">{name}</a>'

Q(darwin('Deuteronomy', 18, 20))

P('Jesse Lee Peterson hosts ' + SHOW_LINK + '.' + show_note() + ' His guests change every week, but what he teaches does not. He puts the same few questions to nearly every guest and gives the same few answers, and many of them he gives as the words of God or of Christ. '
  'In the 102 episodes transcribed for these articles, Peterson himself says something contrary to the Scripture more than 1,200 times, and about three quarters of those fall under five teachings: that God said things He never said, that Satan is the woman\'s god, that anger is always of the devil, that Jesus is not God, and that a man is born again by forgiving his mother. '
  'This article answers those and the lesser ones that go with them. The guests are answered in the articles on their own episodes. '
  'The show publishes no transcripts, so the quotations below are from Claude\'s own transcription of each episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Because You Listen To That Woman"')
P('In 41 of the episodes Peterson says that a man suffers every time he listens to a woman, and he says that God said it. In ' + ep('430') + ':')
Q(fs('He said that every time you listen to the woman, you suffer.', JLP))
P('and in ' + ep('434') + ', ' + fq('Well, God said, because you listen to that woman, you suffer.') + ' What God said to Adam is this:')
Q(darwin('Genesis', 3, 17))
P('God did not say "every time." He spoke of one act, in which Adam listened to his woman <i>and ate from the tree</i> God had commanded him not to eat from. The command he broke was "You shall not eat from it." And the same God said to Abraham,')
Q(darwin('Genesis', 21, 12))
P('The man is the head of the woman (' + r('1 Corinthians', 11, 3) + '), and wives are to be subject to their own husbands (' + r('Ephesians', 5, 22) + '). But a word from a woman is not a curse. Abigail\'s counsel kept David from bloodshed, and he said, "blessed is your discretion, and blessed are you" (' + r('1 Samuel', 25, 33) + '). See ' + ATC('women', 'iv-the-wise-woman', 'Women, section IV') + ', and ' + FS('miguel-martinez', 'Not From David\'s Seed') + '.')

H('II', '"Satan Is The Woman\'s God"')
P('This is the teaching Peterson repeats most, in 45 of the episodes. In ' + ep('436') + ' he puts it this way:')
Q(fs('That the God above is the man God and the god below, small g god, Satan is the woman\'s god.', JLP, 'That the God above is the man God and the God below, small g God, Satan is the woman\'s God.'))
P('and in ' + ep('444') + ', of Adam, ' + fq('And then the woman became the man\'s god and now he suffers.', 'And then the woman became the man\'s God and now he suffers.') + ' In ' + ep('463') + ' he says, ' + fq('women have no love until they repent and return to God.') + ' The Scripture does call Satan a god, but not the god of women:')
Q(rendering('', '2 Corinthians', 4, 4))
P('He is "the god of this age," and those he has blinded are "the unbelievers," men and women alike. "The whole world lies in the evil one" (' + r('1 John', 5, 19) + '). And the Lord opens the hearts of women as He does of men:')
Q(darwin('Acts', 16, 14))
P('Timothy\'s faith "dwelt first" in his grandmother Lois and his mother Eunice (' + r('2 Timothy', 1, 5) + '), and Peter calls believing wives "joint heirs of grace of life" with their husbands (' + r('1 Peter', 3, 7) + '). See ' + ATC('women', 'v-precious-in-the-sight-of-god', 'Women, section V') + '.')
P('Peterson builds this on a story of the fall that is not the one in Genesis. In ' + ep('434') + ' he says of Eve, ' + fq('she was at the market and she kept going back, she finally listened to Satan.') + ' In ' + ep('207') + ', ' + fq('And so because Eve disobeyed her husband, you guys are suffering today.') + ' And in ' + ep('257') + ', ' + fq('And once she listened to the devil, she would no longer listen to her husband, who listened to God.') + ' But Eve was not away from her husband, and it was God\'s command she broke, not Adam\'s:')
Q(darwin('Genesis', 3, 6))
P('Her man was "with her." And the Scripture does not lay the fall on the woman. It lays it on the man:')
Q(darwin('Romans', 5, 12))
P('"Adam was not deceived, but the woman, being deceived, came to be in transgression" (' + r('1 Timothy', 2, 14) + '). She was deceived, and he sinned with his eyes open. Sin does not come down through the mother\'s nature. "In the Adam all die" (' + r('1 Corinthians', 15, 22) + ').')
P('He also says, in ' + ep('218') + ', ' + fq('She\'s made in the man\'s image, and the man is made in God\'s image, right?') + ' The woman was made from the man and for the man (' + r('1 Corinthians', 11, 8) + '), and she is "a glory of man" (' + r('1 Corinthians', 11, 7) + '). But the Scripture does not say she is made in man\'s image:')
Q(darwin('Genesis', 1, 27))

H('III', '"Anyone That Has Anger Is Of The Devil"')
P('In 50 of the episodes Peterson teaches that all anger is evil. In ' + ep('371') + ':')
Q(fs('But anger is evil, is wicked, is of the mind and emotions, and is of the devil. Anyone that has anger is of their father, the devil.', JLP))
P('In ' + ep('430') + ' he says, ' + fq('Because God is not an emotional God. Satan is, but not God. God is a dispassionate God. And Satan is a passionate god.', 'Because God is not an emotional God. Satan is, but not God. God is a dispassionate God. And Satan is a passionate God.') + ' And when a guest in ' + ep('291') + ' reminds him that Christ overturned the tables, he answers, ' + fq('He wasn\'t angry, he discerned.', 'He wasn\'t angry, he\'s discerned.') + ' But God is angry, and says so:')
Q(rendering('', 'Psalms', 7, 11))
Q(darwin('Exodus', 4, 14))
P('And so is His son:')
Q(darwin('Mark', 3, 5))
P('"God\'s wrath is revealed from heaven against all ungodliness and unrighteousness of men" (' + r('Romans', 1, 18) + '). Yehvah is "a jealous God and avenging," "an owner of fury" (' + r('Nahum', 1, 2) + '). If all anger were of the devil, God would be of the devil. And men are commanded, "Be angry, and do not sin" (' + r('Ephesians', 4, 26) + ').')
P('Peterson gives his teaching as a saying of God. In ' + ep('375') + ':')
Q(fs('God said that anyone that has anger is a murderer and that you should never trust an angry person.', JLP))
P('There is no such verse. What Christ said is,')
Q(darwin('Matthew', 5, 22))
P('It is the one who is "vainly" angry who is subject to the judgment. John wrote, "Everyone who hates his brother is a murderer" (' + r('1 John', 3, 15) + '), and Solomon wrote, "Do not make friends with an owner of anger" (' + r('Proverbs', 22, 24) + '). Neither says anger is murder.')

H('IV', '"He Never Said He Was God"')
P('In 21 of the episodes, mostly when a guest confesses that Jesus is God, Peterson denies it. In ' + ep('418') + ':')
Q(fs('God, Christ never said that he was God. And in the Bible it doesn\'t say that he\'s God, but it makes it clear that he\'s the Son.', JLP))
P('The Bible says it plainly:')
Q(darwin('John', 1, 1))
Q(darwin('John', 20, 28, 29))
P('Thomas called Him "My God," and He did not rebuke Thomas. He blessed those who believe the same. He said, "before Abraham was, I am" (' + r('John', 8, 58) + '), and the Jews understood Him, for by calling God His own father He was "making himself equal with God" (' + r('John', 5, 18) + '). Paul calls Him "the Christ according to the flesh, who is over all, God blessed unto the ages" (' + r('Romans', 9, 5) + '), and the Father says to the son, "Your throne, the God, is forever and ever" (' + r('Hebrews', 1, 8) + ').')
P('Peterson also says, in the same episode,')
Q(fs('When the people were worshiping him, he was like, don\'t worship me, it\'s not me, it\'s my Father in me.', JLP))
P('No such saying of His is written. When Peter was worshipped he said, "I also am myself a man" (' + r('Acts', 10, 26) + '), and the angel told John, "Worship the God" (' + r('Revelation', 22, 9) + '). But Jesus received worship. "Those in the boat came and worshipped him" (' + r('Matthew', 14, 33) + '). The women "took hold of his feet and worshipped him" (' + r('Matthew', 28, 9) + '). The man born blind "worshiped him" (' + r('John', 9, 38) + ').')
P('And in ' + ep('449') + ' he argues from the "greater works": ' + fq('Would God ever tell you that, that you could do greater ways than Him?') + ' Christ gave the reason Himself:')
Q(darwin('John', 14, 12))
P('That the son prays to the Father and does the Father\'s will shows that the Father and the son are two. It does not show that the son is not God. See ' + ATC('lordisaman', 'iii-distinctions-between-the-father-and-the-son', 'The Lord Is A Man of War, section III') + ' and ' + ATC('heisholygods', 'i-various-testimonies', 'He Is Holy Gods') + ', and ' + FS('calvin-robinson', 'Thus Says The Church') + ', section II.')

H('V', '"Forgive Your Mother"')
P('Peterson\'s gospel, given in 35 of the episodes, is that a man is born again when he forgives his mother. In ' + ep('365') + ':')
Q(fs('Anyone that\'s born through the woman must be born again, meaning that they must forgive and return to the father and be born of the spirit of the father.', JLP))
P('In ' + ep('300') + ', ' + fq('God said that before you enter into the kingdom of heaven, you must go and forgive.') + ' And in ' + ep('444') + ' he presses a pastor, ' + fq('is there any way in the Bible where Jesus said, you must confess Jesus as your Lord and Savior in order to be born again?') + ' It is true that we must forgive:')
Q(darwin('Matthew', 6, 14, 15))
P('But that is said of all men\'s transgressions, not of a mother\'s above others, and it is not the new birth. The new birth is God\'s work, and it is those who believe in His son who are His children:')
Q(darwin('John', 1, 12, 13))
P('Christ said to Nicodemus, in the same place He spoke of being born again, "He who believes in him is not condemned, but he who does not believe has already been condemned, because he has not believed in the name of the only begotten son of God" (' + r('John', 3, 18) + '). The apostles preached the same:')
Q(darwin('Romans', 10, 9))
Q(darwin('Acts', 16, 31))
P('Believers are "begotten again, not out of corruptible seed, but incorruptible, through a living word of God" (' + r('1 Peter', 1, 23) + '). Peterson\'s gospel has no need of that word, or of faith in Christ, or of His blood. A man who had never heard of Jesus could do all that Peterson requires.')
P('Nor does the Scripture teach that a man\'s sin is his mother\'s doing. "The soul who sins, she shall die. The son shall not bear the iniquity of the father" (' + r('Ezekiel', 18, 20) + '). "Each is tempted, being drawn away by his own desire" (' + r('James', 1, 14) + ').')
P('With this Peterson teaches that no one should ever ask to be forgiven. In ' + ep('301') + ':')
Q(fs('when God never said, ask anyone for forgiveness.', JLP, words='And when God never said, ask anyone for forgiveness.'))
P('But Christ commanded the one who has wronged his brother to go to him:')
Q(darwin('Matthew', 5, 23, 24))
P('"If he repents, forgive him" (' + r('Luke', 17, 3) + '). "Confess the trespasses to one another" (' + r('James', 5, 16) + '). And we are taught to ask God, "forgive us our debts" (' + r('Matthew', 6, 12) + ').')

H('VI', '"I\'m Not Here For Blood Sacrifice"')
P('In ' + ep('478') + ', with a Messianic rabbi, Peterson says,')
Q(fs('Paul believed in the blood, sacrifice of blood, where Jesus did not.', JLP))
P('and, ' + fq('But when Christ came onto the earth, He was like telling the Jews, uh-uh, I\'m not here for blood sacrifice.', 'But when Christ came onto the earth, He would like telling the Jews, uh-uh, I\'m not here for blood sacrifice.') + ' In ' + ep('474') + ' he says, ' + fq('But Jesus never said he died for your sins on the cross.') + ' Jesus said it the night before He died:')
Q(darwin('Matthew', 26, 28))
P('He said He came "to give his soul a ransom for many" (' + r('Matthew', 20, 28) + '). Paul did not preach another thing. He delivered "that which I also received, that Christ died on behalf of our sins according to the writings" (' + r('1 Corinthians', 15, 3) + '). We are "justified now in his blood" (' + r('Romans', 5, 9) + '), and "without shedding of blood there is no forgiveness" (' + r('Hebrews', 9, 22) + '). See ' + FS('kirt-schneider', 'Born Of The Will Of Man') + ', section IV.')

H('VII', '"God Never Called Them Sin"')
P('In ' + ep('434') + ', when a pastor names adultery and homosexuality as sins, Peterson asks,')
Q(fs('Why do you call those sins when God never called them sin?', JLP))
P('In ' + ep('365') + ' a guest asks him, ' + fq('So like adultery, would that be a sin?') + ' Peterson answers, ' + fq('No.', 'would that be a sin? No.') + ' And in ' + ep('429') + ', ' + fq('Your only sin is to play God by being angry at yourself and others') + '. But "the sin is the lawlessness" (' + r('1 John', 3, 4) + '), the breaking of God\'s law, and the law says "You shall not commit adultery" (' + r('Exodus', 20, 14) + '). Joseph called adultery sin: "how can I do this great bad and sin against Gods" (' + r('Genesis', 39, 9) + '). Christ named what defiles a man:')
Q(darwin('Matthew', 15, 19, 20))
P('These come out of the heart, as Peterson says sin does. But they are sins, and those who do them "will not inherit God\'s kingdom" (' + r('1 Corinthians', 6, 9) + ').')

H('VIII', '"The Word From God, But It\'s Not The Word Of God"')
P('Peterson sets the Bible beneath what he calls the word in the heart. In ' + ep('436') + ' he says of the Bible,')
Q(fs('It\'s the word from God, but it\'s not the word of God.', JLP))
P('In ' + ep('375') + ', ' + fq('You can\'t base Christianity on the Bible either.') + ' In ' + ep('463') + ', when a bishop quotes Paul against him, he asks, ' + fq('If Christ said that, who do you believe? Christ or Paul?') + ' But Christ called the written Scripture "the word of God" (' + r('Mark', 7, 13) + ') and said "the writing is not able to be destroyed" (' + r('John', 10, 35) + '). "Every writing is God-breathed" (' + r('2 Timothy', 3, 16) + '). And Paul\'s letters are not set against Christ: "the things which I write to you," he says, "are the lord\'s commandments" (' + r('1 Corinthians', 14, 37) + ').')
P('With this goes his saying, in ' + ep('449') + ' and many other episodes,')
Q(fs('Why did the Pope establish the Church when God said, let no man teach you?', JLP))
P('Roman Catholicism is false teaching, and no Pope established the assembly of God. Christ said, "I will build my assembly" (' + r('Matthew', 16, 18) + '). See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '. But Peterson uses this against all teachers, and God did not say what he quotes. John wrote "you have no need that anyone teach you" (' + r('1 John', 2, 27) + ') against "those who deceive you," and he was teaching them as he wrote it. Christ Himself "gave some apostles, and some prophets, and some evangelists, and some shepherds and teachers" (' + r('Ephesians', 4, 11) + ').')
P('Peterson teaches that thinking itself is evil. In ' + ep('300') + ', ' + fq('the intellect is of the devil') + ', and in ' + ep('472') + ', ' + fq('If you\'re in thought, you\'re talking to the devil.') + ' But the first commandment is to love God "in your whole mind" (' + r('Matthew', 22, 37) + '). Believers are "transformed in the renewal of your mind" (' + r('Romans', 12, 2) + '). The blessed man meditates in Yehvah\'s law "day and night" (' + r('Psalms', 1, 2) + '), and the Bereans were noble for "daily examining the writings" (' + r('Acts', 17, 11) + ').')

H('IX', '"He Has Returned"')
P('In ' + ep('369') + ' Peterson says of Christ,')
Q(fs('But he has returned, Revelation is finished, and it talks about those people in the past what happened, but everything is done.', JLP))
P('and in ' + ep('409') + ' he says of the Jews, ' + fq('They\'re still waiting for the Son, and the Messiah has already come and gone.') + ' In ' + ep('429') + ' he says of the resurrection, ' + fq('Well, the body\'s not gonna be saved, it\'s gonna be over.') + ' But the Messiah who came is coming again, and every eye will see it:')
Q(darwin('Acts', 1, 11))
P('"All the tribes of the earth shall mourn and see the son of the man coming upon the clouds of the heaven with power and great glory" (' + r('Matthew', 24, 30) + '). That has not happened. And the body will be saved. Believers are "eagerly waiting adoption, the redemption of our body" (' + r('Romans', 8, 23) + '), and of the dead it is written, "It is sown in corruption, it is raised in incorruption" (' + r('1 Corinthians', 15, 42) + '). For those who do not believe, hell is not anger on this earth. It is where God "is able to destroy both the soul and the body" (' + r('Matthew', 10, 28) + '). See ' + A('hell', 'Hell') + '.')

H('X', '"There Is No Hate In God"')
P('In ' + ep('327') + ' Peterson says,')
Q(fs('There is no hate in God.', JLP))
P('and, ' + fq('God discern things and he reject evil, but he doesn\'t hate it because you become like what you hate.') + ' He often says that God loves all, and that is not wrong. God so loved the world that He gave His only begotten son (' + r('John', 3, 16) + '), and He loves His enemies (' + r('Romans', 5, 8) + '). But the God who loves also hates. The Scripture says to Him, "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '), and "the wicked and the one who loves violence his soul hates" (' + r('Psalms', 11, 5) + ').')
Q(darwin('Romans', 9, 13))
P('He loves those whom He hates. See ' + ATC('godhateseveryone', 'i-god-hates-sinners', 'God Hates Everyone, section I') + ' and ' + A('godislove', 'God Is Love') + '. In ' + ep('173') + ', when an atheist says the God of the Bible sends disasters, Peterson answers, ' + fq('But you got it wrong when you say that God is doing it.', 'Well, you got it wrong when you say that God is doing it.') + ' But God says, "Forming light and creating darkness, making peace and creating bad, I, Yehvah, do all these" (' + r('Isaiah', 45, 7) + ').')
P('And Peterson teaches that it is wrong to help those who suffer. In ' + ep('472') + ':')
Q(fs('But if we try to help them, we get in the way of their suffering and that prevents them from crying out to God, and that\'s not love.', JLP))
P('In ' + ep('386') + ', ' + fq('God did not give us the right to feel sorry for anyone.') + ' But the Samaritan whom Christ commends "felt compassion" and "took care of him" (' + r('Luke', 10, 33, 'Luke 10:33-34') + '), and Christ said, "Go and you do likewise" (' + r('Luke', 10, 37) + '). "Weep with weeping ones" (' + r('Romans', 12, 15) + '). "He who is gracious to the poor lends to Yehvah" (' + r('Proverbs', 19, 17) + ').')

H('XI', 'His Guests')
import glob as _glob
_g = []
for _f in _glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fs_*.py')):
    _m = re.search(r"^finish\('([a-z-]+)', '((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)'", open(_f, encoding='utf-8').read(), re.M)
    if _m and _m.group(1) != 'jesse-lee-peterson':
        _who = _m.group(2).replace("\\'", "'").replace('? Pastor', '?: Pastor').split(': ', 1)[1].replace(' On The Fallen State', '')
        _g.append((_who, _m.group(1), _m.group(3).replace("\\'", "'")))
assert len(_g) == 27, len(_g)
P('What Peterson\'s guests said is answered in an article for each episode:')
P('<br>'.join(w + ': ' + FS(n, t) for w, n, t in sorted(_g, key=lambda x: x[0].lower())))

H('XII', 'Conclusion')
P('Much of what Peterson says against his guests is true. He says the man is the head of the woman, that women are not to be pastors, that homosexuality and abortion are evil, and that men must forgive. But the gospel he preaches is not the gospel of Christ. It has a god who is never angry and never hates, a Jesus who is not God and did not die for sins, a new birth without faith, and a Bible that is not the word of God, and it is held up by sayings God never spoke.')
Q(rendering('', 'Galatians', 1, 8, ref='Galatians 1:8-9'))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('jesse-lee-peterson', 'A Word I Did Not Command: The Doctrines Of Jesse Lee Peterson', 'A Word I Did Not Command',
       'What Jesse Lee Peterson Teaches On The Fallen State')
p = f'{common.ROOT}/claude/fallenstate/jesse-lee-peterson/index.html'
s = open(p, encoding='utf-8').read()
s, n = re.subn(r'Quotations of the episode are from Claude\\?\'s own transcription of <a href="[^"]+">its audio</a> \(the show publishes no transcript\), each linked to its moment in the audio\.',
           'Quotations of each episode are from Claude\'s own transcription of its audio (the show publishes no transcripts), each linked to its moment in the audio.', s)
assert n == 1
open(p, 'w', encoding='utf-8').write(s)
