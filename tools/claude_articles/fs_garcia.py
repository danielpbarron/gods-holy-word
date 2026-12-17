# Builds docs/claude/fallenstate/damon-garcia/index.html, answering The Fallen State episode
# "Damon Garcia Joins Jesse! (#204)" (2021-01-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('204')
HATES = '<a href="../../atc/godhateseveryone/#i-god-hates-sinners">God Hates Everyone, section I</a>'
HOMO = '<a href="../../atc/homosexuality/#ii-homosexuality-is-evil">Homosexuality, section II</a>'

Q(darwin('Exodus', 23, 2, 3))

P('In January 2021 Jesse Lee Peterson had Damon Garcia, a YouTuber who calls himself a Christian socialist, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 204</a>). '
  'Garcia grew up Pentecostal and once trained to be a pastor. He now follows "liberation theology," and says it saved his faith. He tells Peterson that God made some people homosexual, that the Old Testament says life begins at first breath, and that Jesus Himself rioted. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"From The Perspective Of The Poor And The Oppressed"')
P('Garcia explains,')
Q(fs('theology is simply interpreting the Bible and theology from the perspective of the poor and the oppressed.', 'Damon Garcia'))
P('and, ' + fq('But when I look at the Bible, the whole thing is written from the perspective of the poor and the oppressed.') + ' But God\'s law forbids exactly that tilt. "You shall not favor the poor in his dispute" (quoted at the top). And again:')
Q(darwin('Leviticus', 19, 15))
P('Jesus did say, "Blessed are the poor, because yours is the kingdom of God" (' + r('Luke', 6, 20) + '), and "woe to you who are rich, for you receive your comfort" (' + r('Luke', 6, 24) + '). Garcia reads this as ' + fq('God\'s way of saying that God is on the side of the poor') + '. But the kingdom Jesus offered the poor is not a share of anyone\'s goods. "My kingdom is not out of this world," He told Pilate (' + r('John', 18, 36) + '). A poor man who hates God is not blessed for being poor.')
P('Garcia also says, ' + fq('I think God loves everyone equally.') + ' Scripture says otherwise: "The Jacob I loved, and the Esau I hated" (' + r('Romans', 9, 13) + '), and to God, "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '). See ' + HATES + '.')

H('II', '"Who Want A Poor And Oppressed God?"')
P('Peterson pushes back on Garcia\'s claim that Jesus was poor:')
Q(fs('But God, nor his son are poor and oppressed. Who want a poor and oppressed God?', 'Jesse Lee Peterson'))
P('Here Garcia has the better of it. Jesus said of Himself, "The foxes have holes and the birds of heaven nests, but the son of the man has no where he may lay his head" (' + r('Matthew', 8, 20) + '). Paul wrote,')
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
P('A baby who leaps for joy before he has breathed is alive. And the law says that if men fight and strike a pregnant woman "and if there is harm, then you shall give soul for soul" (' + r('Exodus', 21, 23) + '). See ' + FS('michael-lee', 'Soul For Soul') + '. Garcia also imagines a God who looks at what men fuss over and says ' + fq('I don\'t care') + '. But "Gods is a righteous judge, and a God who is indignant every day" (' + r('Psalms', 7, 11) + ').')

H('VI', 'Conclusion')
P('Garcia reads the Bible through the eyes of the poor and finds a God who sides with the poor, loves everyone the same, made men homosexual on purpose, and marched with the rioters. The God of the Bible judges without favoring the poor or the great, hates workers of iniquity, gives men over to their lusts as punishment, and knows a child in the womb. Peterson is right to reject Garcia\'s politics, but wrong to say that God\'s Son was never poor. He was poor "for your sakes" (' + r('2 Corinthians', 8, 9) + ').')

finish('damon-garcia', 'You Shall Not Favor The Poor: Damon Garcia On The Fallen State', 'You Shall Not Favor The Poor',
       'A Christian Socialist On Liberation Theology, And Jesse Lee Peterson')
