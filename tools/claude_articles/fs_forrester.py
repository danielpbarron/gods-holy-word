# Builds docs/claude/fallenstate/christian-democrats/index.html, answering The Fallen State episode
# "Jesse Lee Peterson vs. Christian Democrats of America Director! (#112)" (2018-12-07).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('112')

Q(darwin('John', 3, 36))

P('In December 2018 Jesse Lee Peterson debated Christina Forrester, the founder of Christian Democrats of America, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 112</a>), asking whether a Christian can be a Democrat. '
  'Forrester says that God loves everyone as they are, that being born again is a personal choice of our free will, that God created the homosexual, that Jesus never spoke of abortion or homosexuality, and that it is not her right as a Christian to judge. '
  'Peterson answers some of this rightly, but he says that everyone who has anger is a child of Satan, and that the Scripture nowhere speaks of free will. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"He Loves Us As We Are"')
P('Christina Forrester says,')
Q(fs('Of course, he loves us as we are.', 'Christina Forrester'))
P('Peterson rightly asks, ' + fq('So if he loves us as we are, why must we be born again?') + ' Jesus said,')
Q(darwin('John', 3, 3))
P('God does love His enemies (' + r('Romans', 5, 8) + '), but He does not leave those He saves as they are, and He also hates the wicked. "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '), and "the wrath of God remains upon him" who disobeys the son (quoted at the top). '
  'Forrester says God ' + fq('loved the thief on the cross') + ', but the thief was not saved as he was. He feared God and confessed his sin (' + r('Luke', 23, 40, 'Luke 23:40-43') + '). See ' + A('godhateseveryone', 'God Hates Everyone') + ' and ' + A('godislove', 'God Is Love') + '.')

H('II', 'Free Will')
P('Forrester calls being born again ' + fq('a personal salvation choice') + ', and says,')
Q(fs('if we didn\'t have free will then that takes away all of our choice to come to God.', 'Christina Forrester'))
P('But Jesus said,')
Q(darwin('John', 6, 44))
P('and the Scripture says,')
Q(darwin('Romans', 9, 16))
P('Those who receive Christ "were born not of blood, nor of the will of the flesh, nor of the will of man, but of God" (' + r('John', 1, 13) + '). '
  'Yet Peterson goes too far the other way when he says, ' + fq('There\'s not no way in the scripture that God gave us free will.') + ' The Scripture does speak of the will of man, as in "a freewill offering to Yehvah" (' + r('Exodus', 35, 29) + '). But it is not free of God: "from him and through him and unto him are all things" (' + r('Romans', 11, 36) + '), and it does not bring a man to salvation. See <a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, Neither Are In The Truth, section I</a>.')

H('III', '"Children Of Satan"')
P('Peterson asks Forrester, ' + fq('But isn\'t anger the nature of Satan?') + ' and then says,')
Q(fs('all men and women who have anger are children of Satan', 'Jesse Lee Peterson'))
P('But God is angry. "Gods is a righteous judge, and a God who is indignant every day" (' + r('Psalms', 7, 11) + '). And of Jesus it is written,')
Q(darwin('Mark', 3, 5))
P('The Scripture says, "Be angry, and do not sin" (' + r('Ephesians', 4, 26) + '). Anger at evil is not the nature of Satan. It is the nature of God. What makes a man a child of the devil is sin: "By this the children of the God and the children of the devil are manifest: everyone who does not practice righteousness is not of the God" (' + r('1 John', 3, 10) + ').')

H('IV', '"Jesus Never Talked About Those Issues"')
P('Forrester says,')
Q(fs('Jesus never talked about any of those issues that he talked about taking care of the least of these.', 'Christina Forrester'))
P('and of abortion, ' + fq('Jesus and Paul never brought it up.') + ' But Jesus is God, and every word of the Scripture is His. He said,')
Q(darwin('Matthew', 19, 4))
P('God said of the child in the womb that if he is harmed, "you shall give soul for soul" (' + r('Exodus', 21, 22, 'Exodus 21:22-23') + '), and "You shall not murder" (' + r('Exodus', 20, 13) + '). And of the homosexual God said,')
Q(darwin('Leviticus', 18, 22))
P('Forrester says, ' + fq('I think there is such a thing as sexual orientation and God creates all children.') + ' God does make every man (' + r('Isaiah', 45, 7) + '; ' + r('Romans', 11, 36) + '), but the desire of a man for a man is not a natural "orientation." It is a punishment:')
Q(darwin('Romans', 1, 26, 27))
P('See ' + A('homosexuality', 'Homosexuality &amp; Marriage') + '.')

H('V', '"Not My Right To Pass Judgment"')
P('Asked whether it is right for a woman to kill her child in the womb, Forrester says,')
Q(fs('And as a Christian, it is not my right to pass judgment on someone else\'s situation.', 'Christina Forrester'))
P('But Jesus commands,')
Q(darwin('John', 7, 24))
P('See ' + A('judging', 'Judging Is Believing') + '.')

H('VI', 'Saints And The Least Of These')
P('Asked whether she is a saint or a sinner, Forrester says, ' + fq('I can\'t call myself a saint because if I did that then that would be prideful and boastful and that\'s sinful') + '. But the Scripture calls every believer a saint: "to those sanctified in Christ Joshua, called saints" (' + r('1 Corinthians', 1, 2) + ').')
P('Forrester also says, ' + fq('I think that Jesus was a progressive.') + ' and she takes her "social gospel" from the sheep and the goats: ' + fq('who is a sinner who\'s a saint? And that was based on taking care of the least of these.') + ' But the king says,')
Q(darwin('Matthew', 25, 40))
P('It is "the least of these my brethren," the brethren of Christ, those who do the will of His father (' + r('Matthew', 12, 50) + '). The sheep are not saved by a political program. They are saved by Christ, and their works show it (' + r('Ephesians', 2, 8, 'Ephesians 2:8-10') + ').')

H('VII', 'Conclusion')
P('Forrester preaches a God who only loves, who never hates, and who leaves the choice to them. But "unless someone has been born from above, he is not able to see the kingdom of God," and no one is able to come to Christ unless the father drags him. And Peterson, who rightly asks why we must be born again, calls the anger of God the nature of Satan.')

finish('christian-democrats', 'Born From Above: Christian Democrats Of America On The Fallen State', 'Born From Above',
       'Christina Forrester Says God Loves Us As We Are')
