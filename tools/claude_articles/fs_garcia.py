# Builds docs/claude/fallenstate/damon-garcia/index.html, answering The Fallen State episode
# "Damon Garcia Joins Jesse! (#204)" (2021-01-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('204')
HATES = '<a href="../../atc/godhateseveryone/#i-god-hates-sinners">God Hates Everyone, section I</a>'
HOMO = '<a href="../../atc/homosexuality/#ii-homosexuality-is-evil">Homosexuality, section II</a>'

Q(darwin('Exodus', 23, 2, 3))

P('In January 2021 Jesse Lee Peterson had <a href="https://www.damongarcia.com/">Damon Garcia</a>,' + site('https://www.damongarcia.com/', 'The website presents itself as the site of Damon Garcia, an author, speaker and public theologian. It is matched to the guest by his name and that description.') + ' a YouTuber who calls himself a Christian socialist, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 204</a>). '
  'Garcia grew up Pentecostal and once trained to be a pastor. He now follows "liberation theology," and says it saved his faith. He tells Peterson that God made some people homosexual, that the Old Testament says life begins at first breath, that he cannot say what is fine with God, and that Jesus Himself rioted. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"From The Perspective Of The Poor And The Oppressed"')
P('Garcia explains,')
Q(fs('theology is simply interpreting the Bible and theology from the perspective of the poor and the oppressed.', 'Damon Garcia'))
P('and, ' + fq('But when I look at the Bible, the whole thing is written from the perspective of the poor and the oppressed.') + ' But God\'s law forbids exactly that tilt. "You shall not favor the poor in his dispute" (quoted at the top). And again:')
Q(darwin('Leviticus', 19, 15))
P('Jesus did say, "Blessed are the poor, because yours is the kingdom of God" (' + r('Luke', 6, 20) + '), and "woe to you who are rich, for you receive your comfort" (' + r('Luke', 6, 24) + '). Garcia reads this as ' + fq('God\'s way of saying that God is on the side of the poor') + '. But the kingdom Jesus offered the poor is not a share of anyone\'s goods. "My kingdom is not out of this world," He told Pilate (' + r('John', 18, 36) + '). A poor man who hates God is not blessed for being poor.')
P('Garcia also says, ' + fq('I think God loves everyone equally.') + ' God does love the world (' + r('John', 3, 16) + '), but not all equally: "The Jacob I loved, and the Esau I hated" (' + r('Romans', 9, 13) + '), and to God, "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '). See ' + HATES + '.')

H('II', '"Not To Privatize Them"')
P('Garcia says that Jesus was poor, and in that he is right. Jesus said of Himself, "The foxes have holes and the birds of heaven nests, but the son of the man has no where he may lay his head" (' + r('Matthew', 8, 20) + '). Paul wrote,')
Q(rendering('', '2 Corinthians', 8, 9))
P('But Paul says why He became poor: "for your sakes," "so that you through his poverty might become rich." That is grace to sinners, not a program for dividing property. Garcia says God put the earth\'s resources here ' + fq('so that people may have them not to Privatize them and hoard resources and keep them from others') + '. Yet God\'s law says, "You shall not steal" (' + r('Exodus', 20, 15) + '), which assumes that what a man owns is his. When Ananias sold his land and lied about the price, Peter did not tell him his land had belonged to everyone. He said, "Was it not remaining to you when it was remaining, and when sold, was it in your authority?" (' + r('Acts', 5, 4) + '). And Paul commanded "that if anyone does not want to work, neither let him eat" (' + r('2 Thessalonians', 3, 10) + ').')

H('III', '"Jesus Also Rioted"')
P('Garcia defends the riots of 2020, saying ' + fq('I think God demands justice and God and I believe that those protests were in the name of justice') + ', and then,')
Q(fs('Jesus also rioted. Remember that story of Jesus going into the temple and destroying property and looting?', 'Damon Garcia'))
P('Here is the story:')
Q(darwin('John', 2, 13, 17))
P('He looted nothing. He drove out men who were turning His Father\'s house into a market, and His disciples saw in it zeal for God\'s house, not a protest against Rome. As for the government, Jesus said, "Give, therefore, to Caesar the things of Caesar and to God the things of God" (' + r('Matthew', 22, 21) + '), and Paul wrote, "Let every soul be subject to higher authorities. For no authority exists, except by God" (' + r('Romans', 13, 1) + '). The ruler "does not vainly bear the sword. For he is a servant of God, an avenger for wrath to the one who does the bad" (' + r('Romans', 13, 4) + '). Burning another man\'s shop is the bad.')

H('IV', '"God Still Wanted Them To Be That Way"')
P('Asked whether God created men to be homosexuals and women to be lesbians, Garcia answers, ' + fq('Some of them.') + ' He goes on,')
Q(fs('But there are plenty of people that God created that society didn\'t accept and God still created them and God still wanted them to be that way.', 'Damon Garcia'))
P('Scripture does say that God gave them over to these passions, but it says so as judgment, not approval:')
Q(darwin('Romans', 1, 24, 27))
P('They "exchanged the truth of the God into the lie," and so "the God delivered them into dishonorable passions," and they receive "in themselves the penalty of their error which was due." That is a God who hands men over to their sin and punishes it, not a God who blesses it. Garcia says he sinned as an evangelical by not being ' + fq('fully inclusive') + '. But the sin, God says, is the thing itself. See ' + HOMO + '.')

H('V', '"Life Begins At First Breath"')
P('Asked whether God would be fine with a woman killing a child in her womb, Garcia answers,')
Q(fs('if we want to get, like, real traditional about it, in the Hebrew Bible, the Old Testament, it says that life begins at first breath. And so that\'s, I think, how God would see things if we\'re talking about the God of the Bible.', 'Damon Garcia'))
P('The verse usually cited for this is the making of Adam: Yehvah Gods "breathed in his nostrils the breath of life; and the man became a living soul" (' + r('Genesis', 2, 7) + '). But Adam was made from dust, not born of a woman. The children in Rebekah\'s womb "struggled together within her" (' + r('Genesis', 25, 22) + '). And when Mary greeted Elizabeth,')
Q(darwin('Luke', 1, 41, 44))
P('A baby who leaps for joy before he has breathed is alive. Job says of the night he was conceived that it said, ' + sq('A man is conceived', 'Job', 3, 3).replace('A man', 'A <u>man</u>', 1)[:-1] + ', underlining added)' + '. He was a man from his conception, not from his first breath. And the law says that if men fight and strike a pregnant woman "and if there is harm, then you shall give soul for soul" (' + r('Exodus', 21, 23) + '). See ' + FS('michael-lee', 'Choice For Soul') + '. Garcia also imagines a God who looks at what men fuss over and says ' + fq('I don\'t care') + '. But "Gods is a righteous judge, and God is indignant in every day" (' + r('Psalms', 7, 11) + ').')

H('VI', '"I Can\'t Say What\'s Fine With God"')
P('Peterson asks Garcia, who has said he is a preacher, why he cannot say what God approves. Garcia answers,')
Q(fs('Because I think there\'s a lot that we don\'t know. And I think it\'s irresponsible to tell people that I know exactly all the things God\'s okay with and exactly all the things God\'s not okay with.', 'Damon Garcia'))
P('But God has said what He is not okay with, and in a list: ' + sq('Do not be deceived. Neither sexually immoral ones, nor idolaters, nor adulterers, nor soft ones, nor men who lie with males, nor covetous ones, nor thieves, nor drunkards, not revilers, not swindlers will inherit God\'s kingdom', '1 Corinthians', 6, 9, 10) + '. A preacher who does not know is not a preacher. ' + sq('If they do not speak according to this word, it is because there is no dawn for them', 'Isaiah', 8, 20) + '.')
P('Garcia explains away what has been taught against homosexuality: ' + fq('the church has reflected the values of whatever society that it was in and then theologically justified those secular societal values') + '. That is true of many churches, and it is true of the ones he now praises as ' + fq('fully affirming of LGBTQ people') + ', which reflect the society of this day. But the commandment did not come from a society. It came from God at Sinai, and He gave it to a people who were to be unlike every nation around them (' + r('Leviticus', 18, 3) + '; ' + r('Leviticus', 18, 22) + ').')

H('VII', '"God\'s Children That Are Loved"')
P('Garcia says of the oppressed that ' + fq('we are actually free and children of God and worthy of love and belonging and worthy of justice') + '. But no one is a child of God for being oppressed, and no one is worthy for it. Children of God are those who receive Christ, ' + sq('born not of blood, nor of the will of the flesh, nor of the will of man, but of God', 'John', 1, 13) + '. And the man who commits sin is not free: ' + sq('everyone who practices sin is a slave of sin', 'John', 8, 34) + '.')

H('VIII', 'Conclusion')
P('Garcia reads the Bible through the eyes of the poor and finds a God who sides with the poor, loves everyone the same, calls homosexuality good because He made men so, marched with the rioters, and has not said what He approves. The God of the Bible judges without favoring the poor or the great, hates workers of iniquity, gives men over to their lusts as punishment, knows a child in the womb, and has spoken.')

finish('damon-garcia', 'You Shall Favor The Poor: Damon Garcia On The Fallen State', 'You Shall Favor The Poor',
       'The Errors Of Damon Garcia')
