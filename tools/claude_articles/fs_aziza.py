# Builds docs/claude/fallenstate/aziza/index.html, answering The Fallen State episode
# "Muslim Polygamist Aziza Joins Jesse! (#347)" (2024-02-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('347')
POLY = '<a href="../../atc/polygamy/">Polygamy</a>'
POLY2 = '<a href="../../atc/polygamy/#ii-polygamy-was-governed">Polygamy, section II, "Polygamy Was Governed"</a>'
HELL = '<a href="../../atc/hell/#i-the-place">Hell, section I, "The Place"</a>'

Q(rendering('', 'Hebrews', 9, 27))

P('In February 2024 Jesse Lee Peterson had Aziza, a Muslim woman in a polygamous marriage and the founder of CollectivelyMarried.com, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 347</a>). '
  'She explains why Islam lets a man have up to four wives but a woman only one husband. Peterson says God allows a man only one wife, and when Aziza asks about the day of judgment, he answers that there is no such thing as death. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"God Said That In The Quran"')
P('Aziza says she can have only one husband while her husband can have up to four wives ' + fq('Because God said so.') + ', and when Peterson asks where, ' + fq('God said that in the Quran.') + ' In the exchange that follows (the transcription does not mark who is speaking), one says,')
Q(fs('God doesn\'t say that men should have more than one wife. He said only have one. He says that in the Bible. I know in the Old Testament, He says you can have four if you treat them fairly.', 'Jesse Lee Peterson and Aziza'))
P('The Bible says neither thing. It never says "only have one," and it never says "four." The number four comes from the Quran. What the Bible does say is that a man had more than one wife without God calling it sin. God\'s law governs it:')
Q(darwin('Deuteronomy', 21, 15))
P('and "If he takes another woman for himself, he shall not diminish her meat, her covering, and her cohabitation" (' + r('Exodus', 21, 10) + '). The king was not to "multiply for himself women" (' + r('Deuteronomy', 17, 17) + '), yet David had many wives, and God says of him,')
Q(darwin('1 Kings', 15, 5))
P('Aziza is right on one point: a woman may have only one husband. "So then, while the man lives, she will be called an adulteress, if she becomes another man\'s" (' + r('Romans', 7, 3) + '). See ' + POLY + ' and ' + POLY2 + '.')

H('II', '"There\'s No Such Thing As Death"')
P('When Aziza asks about the day of judgment, Peterson says,')
Q(fs('The earth is never gonna end and we\'re never gonna die. What about all the people that have all said that? There\'s only one death and that is the death of the ego, the fossil. But we never die, we leave the body at some point, but we never die. There\'s no such thing as death. Death is just a word.', 'Jesse Lee Peterson'))
P('and that a man who still has anger will ' + fq('live a life of anger, of hell, right here on earth') + '. But death is not just a word. God said to Adam, "dust you are, and to dust you shall return" (' + r('Genesis', 3, 19) + '), and Paul says,')
Q(darwin('Romans', 5, 12))
P('"For the wages of the sin is death, but the gift of the God is eternal life in Christ Joshua our lord" (' + r('Romans', 6, 23) + '). After death comes judgment (quoted at the top), and hell is not "right here on earth." The rich man died and was buried, "And in Hades, lifting up his eyes, being in torment, he sees Abraham from a distance" (' + r('Luke', 16, 23) + '). And the earth will end: "the heavens will pass away with a rushing noise, and elements, burning, will be dissolved, and earth and the works in it will be burned up" (' + r('2 Peter', 3, 10) + '). Jesus said, "The heavens and the earth will pass away, but my words will by no means pass away" (' + r('Matthew', 24, 35) + '). See ' + HELL + ' and ' + FS('psychic', 'Appointed Once To Die') + '.')

H('III', '"He Sent Down The Prophet Muhammad"')
P('Aziza says God sent Judaism, then Jesus as a prophet, and then, ' + fq('when people kind of lost their way, he sent down the Prophet Muhammad peace be upon him') + '. But the apostles said ahead of time what to do with any later message: "But even if we, or a messenger out of heaven, should preach a good news to you contrary to what we preached to you, let him be accursed" (' + r('Galatians', 1, 8) + '). Jesus is not one prophet in a line. He is God\'s only begotten Son. See ' + FS('rizza-islam', 'The Only Begotten Son') + '.')

H('IV', 'Conclusion')
P('Peterson calls polygamy something God forbids, and Aziza says God limits it to four; the Bible says neither. But the greater error is Peterson\'s: that "there\'s no such thing as death." "It is appointed to men once to die, and after this judgment."')

finish('aziza', 'Death Is Not Just A Word: Aziza On The Fallen State', 'Death Is Not Just A Word',
       'A Muslim Polygamist On Plural Marriage, And Jesse Lee Peterson On Death')
