# Builds docs/claude/fallenstate/aziza/index.html, answering The Fallen State episode
# "Muslim Polygamist Aziza Joins Jesse! (#347)" (2024-02-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('347')
POLY = '<a href="../../atc/polygamy/">Polygamy</a>'
POLY2 = '<a href="../../atc/polygamy/#ii-polygamy-was-governed">Polygamy, section II, "Polygamy Was Governed"</a>'
HELL = '<a href="../../atc/hell/#i-the-place">Hell, section I, "The Place"</a>'

Q(S('Galatians', 1, 8))

P('In February 2024 Jesse Lee Peterson had Aziza, a Muslim woman in a polygamous marriage and the founder of CollectivelyMarried.com, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 347</a>). '
  'She says that God sent Judaism, then Jesus as a prophet, then Muhammad, that the Quran came down from God, that Jews, Christians and Muslims all believe in the same God, that God lets a man have four wives, and that her husband will be her husband in the next world. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"He Sent Down The Prophet Muhammad"')
P('Aziza explains why she is a Muslim:')
Q(fs('He sent down Jesus peace be upon him We see him as a prophet to bring people back to the message of God and that was Christianity And then again, when people kind of lost their way, he sent down the Prophet Muhammad peace be upon him.', 'Aziza'))
P('But Jesus is not one prophet in a line, to be followed by another. God spoke by the prophets, and then ' + sq('upon the last of these days spoke to us in a son, whom he set heir of all things', 'Hebrews', 1, 1, 2) + '. After the Son there is no one greater to send. The faith was ' + sq('once for all delivered to the saints', 'Jude', 1, 3, ref='Jude 3') + ', and the apostles said ahead of time what to do with any later message, even one brought by a messenger out of heaven (quoted at the top). See ' + FS('rizza-islam', 'The Only Begotten Son') + ' and ' + FS('muslim-lantern', 'Today I Have Begotten You') + '.')

H('II', '"God Said That In The Quran"')
P('Aziza speaks of the Quran as God\'s own word: ' + fq('The Quran came down at a specific time to the prophet, right?') + ' Asked why she may have one husband and he four wives, she says ' + fq('Because God said so.') + ', and when Peterson asks where, ' + fq('God said that in the Quran.') + ' But God did not say it there. His words are in the writings He breathed (' + r('2 Timothy', 3, 16) + '), which were complete before Muhammad was born. ' + sq('Your word is truth', 'John', 17, 17) + '. A book that denies the Son is not from the Father (' + r('1 John', 2, 23) + '). God does send strong delusion (' + r('2 Thessalonians', 2, 11) + '), but not as His word. See ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')

H('III', '"All Of Us Believe In The Same God"')
P('Aziza says,')
Q(fs('And I truly believe that all of us believe in the same God, you know, and so I don\'t see you different.', 'Aziza'))
P('But she has just said that Jesus is a prophet and not the Son. ' + sq('Everyone who denies the son does not have the father either', '1 John', 2, 22, 23, ref='1 John 2:23') + '. The God of the Bible has a son, and the god of the Quran does not. They are not the same.')

H('IV', '"You Can Have Four If You Treat Them Fairly"')
P('Peterson tells her that God said a man is to have only one wife. Aziza answers,')
Q(fs('I know in the Old Testament, He says you can have four if you treat them fairly.', 'Aziza'))
P('The Old Testament does not say that. The number four comes from the Quran. What the Bible does say is that a man had more than one wife without God calling it sin. God\'s law governs it:')
Q(darwin('Deuteronomy', 21, 15))
P('and "If he takes another woman for himself, he shall not diminish her meat, her covering, and her cohabitation" (' + r('Exodus', 21, 10) + '). The king was not to "multiply for himself women" (' + r('Deuteronomy', 17, 17) + '), yet David had many wives, and God says of him,')
Q(darwin('1 Kings', 15, 5))
P('Aziza is right on one point: a woman may have only one husband. ' + sq('while the man lives, she will be called an adulteress, if she becomes another man\'s', 'Romans', 7, 2, 3, ref='Romans 7:3') + '. But she has the right thing from the wrong book, and with it a number God never gave. See ' + POLY + ' and ' + POLY2 + '.')

H('V', '"Kind Of Like Emotions"')
P('Asked how God speaks to her, Aziza says,')
Q(fs('God speaks to us, we call it wahi, which is kind of like emotions, right? Like you feel at peace with certain people and some people you look at them and you\'re like, that\'s the devil.', 'Aziza'))
P('She says she found her way back to Islam the same way: ' + fq('And I found peace in Islam') + '. But a feeling of peace is not the voice of God. ' + sq('He who trusts in his own heart is a fool', 'Proverbs', 28, 26) + ', and ' + sq('There is a way that seems right before a man, but its end is the ways of death', 'Proverbs', 14, 12) + '.')

H('VI', '"In The Next World"')
P('Aziza says of her husband,')
Q(fs('Even if he passed away, I wouldn\'t find another husband because I really believe this is my husband on this earth and in the next world, insha\'Allah.', 'Aziza'))
P('But death ends a marriage (' + r('Romans', 7, 2) + '), and Jesus said, ' + sq('in the resurrection neither do they marry nor are they given in marriage', 'Matthew', 22, 30) + '. What comes after death is not a household. ' + sq('it is appointed to men once to die, and after this judgment', 'Hebrews', 9, 27) + '. See ' + HELL + '.')

H('VII', 'Conclusion')
P('Aziza is modest and devoted to her husband, and she honors a book she believes God sent down. But it came six hundred years after the faith was once for all delivered, and it denies the Son. "Even if we, or a messenger out of heaven, should preach a good news to you contrary to what we preached to you, let him be accursed."')

finish('aziza', 'A Messenger Out Of Heaven: Aziza On The Fallen State', 'A Messenger Out Of Heaven',
       'The False Teaching Of Aziza')
