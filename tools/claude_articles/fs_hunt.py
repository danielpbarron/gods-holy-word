# Builds docs/claude/fallenstate/garland-hunt/index.html, answering The Fallen State episode
# "Bishop Garland Hunt Joins Jesse Lee Peterson! (#463)".
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('463')
WOMEN = '<a href="../../atc/women/#iii-submission">Scriptural View Of Women</a>'

Q(rendering('', '1 Timothy', 2, 11, ref='1 Timothy 2:11-12'))

P('Jesse Lee Peterson had Bishop Garland Hunt of The Father\'s House in Atlanta on <i>The Fallen State</i> (<a href="' + EPU + '">episode 463</a>). '
  'Most of the hour is about the Bible. Hunt says God calls women to preach, because "a calling is not based on gender." Peterson rightly says God does not, but then he says that not everything in the Bible is true, that Satan is the woman\'s god, and that Paul "made up" the command "Be angry, and do not sin." '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"A Calling Is Not Based On Gender"')
P('Hunt\'s wife preaches with him as a co-pastor. Peterson says, ' + fq('But God doesn\'t call women to preach.') + ' and ' + fq('God would never put a woman over men.') + ' Hunt answers,')
Q(fs('Because I believe that God also has a calling, and a calling is not based on gender, the calling is based on the anointing.', 'Garland Hunt'))
P('Peterson is right here, and Paul says so plainly. After the words quoted at the top he gives the reason:')
Q(rendering('', '1 Timothy', 2, 13, ref='1 Timothy 2:13-14'))
P('and to the Corinthians,')
Q(rendering('', '1 Corinthians', 14, 34, ref='1 Corinthians 14:34-35'))
P('Hunt says of this, ' + fq('No, it was the Hebrew tradition that there was separation.') + ' But Paul does not give a tradition as the reason. He gives the order of creation ("Adam was formed first") and the law ("just as also the law says"). And he says,')
Q(rendering('', '1 Corinthians', 14, 37))
P('Hunt names Deborah the judge. God did set Deborah over Israel (' + r('Judges', 4, 4) + '), and He still puts women in authority (' + r('Romans', 13, 1) + '). But Isaiah calls that a mark of a people led astray: "My people, children are their oppressors, and women rule over them" (' + r('Isaiah', 3, 12) + '). A woman may pray or prophesy with her head covered (' + r('1 Corinthians', 11, 5) + '), but she is not to teach or have authority over a man in the assembly. See Darwin Fish, ' + WOMEN + ', section III.C, "Submission In The Church."')

H('II', '"Everything In The Bible Is Not True"')
P('Hunt says that Christ ' + fq('first appeared to women') + ' after He rose. Peterson answers, ' + fq('But Christ never said that.') + ' and then,')
Q(fs('But everything in the Bible is not true.', 'Jesse Lee Peterson'))
P('and ' + fq('And the reason Luke said it is because the woman is nosy and they love it.') + ' But it is Mark who says it, in so many words:')
Q(darwin('Mark', 16, 9))
P('And Christ himself sent her with the message:')
Q(darwin('John', 20, 17))
P('Peterson calls on the Bible against women preachers in one breath and says it is not all true in the next. But if Mark and Luke can be set aside when they are unwelcome, so can Paul\'s "I do not permit a woman to teach." The Scripture does not leave that choice open:')
Q(rendering('', '2 Timothy', 3, 16))
P('Mary was sent to tell the brethren what she had seen. That was an errand, not a pulpit, and it does not overturn 1 Timothy 2:12. Hunt\'s proof does not prove his point, but Peterson\'s answer to it denies the word of God.')

H('III', '"Satan Is The Woman\'s God"')
P('Peterson asks Hunt, ' + fq('Is it true that the God above is the man\'s God, and the god below, little god, Satan, is the woman\'s god?', 'Is it true that the God above is the man\'s God, and the God below, little God, Satan, is the woman\'s God?') + ' Hunt asks, "What Bible are you reading for that one?" Peterson then tells the fall in his own words, ending,')
Q(fs('And so the woman became the man\'s god and the serpent, Satan became the woman\'s god and the fall happened.', 'Jesse Lee Peterson', 'And so the woman became the man\'s God and the serpent, Satan became the woman\'s God and the fall happened.'))
P('Part of this is true. God did say to Adam,')
Q(darwin('Genesis', 3, 17))
P('But Adam did not fall because he was fooled by his wife. "Adam was not deceived, but the woman, being deceived, came to be in transgression" (' + r('1 Timothy', 2, 14) + '). He was standing there, "her man with her" (' + r('Genesis', 3, 6) + '), and he ate knowing what God had said. So it is through him that the sin entered:')
Q(darwin('Romans', 5, 12))
P('Satan is not the woman\'s god as against the man\'s. He is "the god of this age" who "has blinded the minds of the unbelievers" (' + r('2 Corinthians', 4, 4) + '), men and women alike. Hunt is right that ' + fq('Anybody that submits to him or follows him, that could be man or woman.') + ' And both men call the fruit an apple, but Genesis only says "fruit."')

H('IV', '"Paul Made That Up"')
P('Hunt says, "It says be angry, but sin not." Peterson asks who said it, and when Hunt shows him Ephesians, Peterson says, ' + fq('Paul made that up.') + ' He adds,')
Q(fs('There\'s no righteousness in anger because anger is evil and anyone who is angry is of their father, the devil.', 'Jesse Lee Peterson'))
P('and ' + fq('Why did Christ say don\'t even trust an angry person?') + ' But Christ did not say that. Solomon wrote, "Do not make friends with an owner of anger, and do not go with a man of rages" (' + r('Proverbs', 22, 24) + '). What Christ said was,')
Q(darwin('Matthew', 5, 22))
P('"Vainly angry," without cause. Christ himself looked around at the Pharisees "with anger" (' + r('Mark', 3, 5) + '), and "Gods is a righteous judge, and a God who is indignant every day" (' + r('Psalms', 7, 11) + '). Anger at sin is not the devil\'s nature. See ' + FS('christian-democrats', 'Born From Above') + ' and ' + FS('steve-wohlberg', 'To Depart And Be With Christ') + ', where Peterson says the same thing.')
P('Peterson asks Hunt, "who do you believe? Christ or Paul?" But Paul did not speak against Christ. He wrote "the lord\'s commandments" (' + r('1 Corinthians', 14, 37) + '), and Peter put his letters with "the rest of the writings" (' + r('2 Peter', 3, 16) + '). Peterson cannot keep Paul when Paul says women are to be silent and drop him when Paul says "Be angry, and do not sin." Both are the same apostle in the same Scripture.')

H('V', 'Conclusion')
P('Peterson and Hunt each hold part of the truth. Peterson is right that God does not call women to preach to men, and Hunt is right that the Bible is true and that anger is not always sin. But Peterson keeps what he likes in the Scripture and calls the rest a lie, and Hunt sets a "calling" above what the Scripture plainly says. "Let the God be true and every man a liar" (' + r('Romans', 3, 4) + ').')

finish('garland-hunt', 'Let A Woman Learn In Quietness: Bishop Garland Hunt On The Fallen State', 'Let A Woman Learn In Quietness',
       'Peterson And Hunt On Women Preachers, The Fall, And Anger')
