# Builds docs/claude/fallenstate/christian-democrats/index.html, answering The Fallen State episode
# "Jesse Lee Peterson vs. Christian Democrats of America Director! (#112)" (2018-12-07).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('112')

Q(darwin('John', 3, 36))

P('In December 2018 Jesse Lee Peterson debated Christina Forrester, the founder of <a href="https://www.christiandemocratsofamerica.org/">Christian Democrats of America</a>,' + site('https://www.christiandemocratsofamerica.org/', 'The website is that of Christian Democrats of America, and it says the group was founded in 2006 by Christina Forrester.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 112</a>), asking whether a Christian can be a Democrat. '
  'Forrester says that God loves us as we are, that hate is not a Christian value, that every person is a child of God, that being born again is a personal choice of our free will, that God created the homosexual, that Jesus never spoke of abortion or homosexuality, that it is not her right as a Christian to judge, and that the gospel is a social justice gospel. '
  'This article answers what Forrester taught. Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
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
  'Forrester says she ' + fq('received Jesus Christ as my Savior as a child') + ', and so she speaks of salvation as something she did. But faith itself is given: ' + sq('this not from yourselves. It is the gift of God', 'Ephesians', 2, 8) + '. See <a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, Neither Are In The Truth, section I</a>.')

H('III', '"Hate Is Not A Christian Value"')
P('Forrester wears a shirt that reads, in her words, ' + fq('hate is not a Christian value.', 'hate is not a Christian value.') + ' She means it of everything: ' + fq('All forms of hate against all forms of people.') + ' And she says,')
Q(fs('As a Christian, I don\'t feel that it\'s okay to hate anybody, so I do not hate him.', 'Christina Forrester'))
P('It is true that God loves, and that Christ commands His own to love their enemies (' + r('Matthew', 5, 44) + '). But hate is also commanded: ' + sq('You who love Yehvah, hate bad', 'Psalms', 97, 10) + '. David, a man after God\'s heart, says,')
Q(S('Psalms', 139, 21, 22))
P('And Jesus commends the assembly in Ephesus, ' + sq('you hate the works of the Nicolaitans, which I also hate', 'Revelation', 2, 6) + '. God Himself hates: ' + sq('You hate all workers of iniquity', 'Psalms', 5, 5) + '. A Christianity without hate is not the Christianity of the Scripture. See ' + A('godhateseveryone', 'God Hates Everyone') + '.')

H('IV', '"Of Course They\'re God\'s Children"')
P('Asked about those who enter the country unlawfully, Forrester says,')
Q(fs('Of course they\'re God\'s children. The refugee in the caravan coming over from Central America is the same before God as I am, or you are, anyone in America who\'s documented.', 'Christina Forrester', 'Of course they\'re God\'s children.'))
P('It is true that God shows no partiality between nations (' + r('Acts', 10, 34, 'Acts 10:34-35') + '). All men are ' + sq('the offspring of the God', 'Acts', 17, 29) + '. But the right "to become children of God" is given to those who receive Him:')
Q(S('John', 1, 12, 13))
P('To men who claimed God as their father Jesus said, ' + sq('You are of the devil father', 'John', 8, 44) + '. There are two families: ' + sq('By this the children of the God and the children of the devil are manifest: everyone who does not practice righteousness is not of the God', '1 John', 3, 10) + '.')

H('V', '"Jesus Never Talked About Any Of Those Issues"')
P('Forrester says,')
Q(fs('Jesus never talked about any of those issues, and he talked about taking care of the least of these.', 'Christina Forrester', words='Jesus never talked about any of those issues that he talked about taking care of the least of these.'))
P('and of abortion, ' + fq('Jesus and Paul never brought it up.') + ' But Jesus is God, and every word of the Scripture is His. He said,')
Q(darwin('Matthew', 19, 4))
P('God said of the child in the womb that if he is harmed, "you shall give soul for soul" (' + r('Exodus', 21, 22, 'Exodus 21:22-23') + '), and ' + sq('You shall not kill', 'Exodus', 20, 13) + '. The one in the womb is a man from his conception. Job says of the night he was conceived that it said, ' + sq('A man is conceived', 'Job', 3, 3).replace('A man', 'A <u>man</u>', 1)[:-1] + ', underlining added)' + '. And of the homosexual God said,')
Q(darwin('Leviticus', 18, 22))
P('Forrester says, ' + fq('I think that people are created by God') + ', and, ' + fq('I think there\'s such a thing as sexual orientation', words='I think there is such a thing as sexual orientation') + '. God does make every man (' + r('Isaiah', 45, 7) + '; ' + r('Romans', 11, 36) + '), but the desire of a man for a man is not a natural "orientation." It is a punishment:')
Q(darwin('Romans', 1, 26, 27))
P('See ' + A('homosexuality', 'Homosexuality &amp; Marriage') + '.')

H('VI', '"Not My Right To Pass Judgment"')
P('Asked whether it is right for a woman to kill her child in the womb, Forrester says,')
Q(fs('And as a Christian, it is not my right to pass judgment on someone else\'s situation.', 'Christina Forrester'))
P('But Jesus commands,')
Q(darwin('John', 7, 24))
P('See ' + A('judging', 'Judging Is Believing') + '.')

H('VII', '"A Social Justice Gospel"')
P('Forrester says, ' + fq('I think that Jesus was a progressive.') + ' She says that ' + fq('The values of the Democratic Party, the platform, aligns much more with the values and teachings of Jesus Christ.') + ' And she says,')
Q(fs('Because the gospel is a social justice gospel.', 'Christina Forrester'))
P('But the gospel is not a program for society. Paul states it:')
Q(S('1 Corinthians', 15, 3, 4))
P('And of any other gospel he says, ' + sq('let him be accursed', 'Galatians', 1, 8) + '. Forrester takes her "social gospel" from the sheep and the goats: ' + fq('who is a sinner who\'s a saint? And that was based on taking care of the least of these.') + ' But the king says,')
Q(darwin('Matthew', 25, 40))
P('It is "the least of these my brethren," the brethren of Christ, those who do the will of His father (' + r('Matthew', 12, 50) + '). The sheep are not saved by a political program. They are saved by Christ, and their works show it (' + r('Ephesians', 2, 8, 'Ephesians 2:8-10') + '). And God forbids favoring a man in judgment because he is poor (' + r('Exodus', 23, 3) + '; ' + r('Leviticus', 19, 15) + ').')

H('VIII', '"I Can\'t Call Myself A Saint"')
P('Asked whether she is a saint or a sinner, Forrester says, ' + fq('I can\'t call myself a saint because if I did that then that would be prideful and boastful and that\'s sinful') + '. But the Scripture calls every believer a saint: ' + sq('to those sanctified in Christ Joshua, called saints', '1 Corinthians', 1, 2) + '. One who cannot say she is a saint is saying she is not one of them.')

H('IX', 'Conclusion')
P('Forrester preaches a God who never hates, a family of God that includes everyone, a new birth that is a man\'s own choice, and a gospel of social justice. But "unless someone has been born from above, he is not able to see the kingdom of God," no one is able to come to Christ unless the father drags him, and the good news is that Christ died on behalf of our sins and has been raised.')

finish('christian-democrats', 'The Love Of God Remains On Him: Christian Democrats Of America On The Fallen State', 'The Love Of God Remains On Him',
       'The False Teaching Of Christina Forrester')
