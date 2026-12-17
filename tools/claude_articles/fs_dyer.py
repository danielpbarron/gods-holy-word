# Builds docs/claude/fallenstate/jay-dyer/index.html, answering The Fallen State episode
# "Jay Dyer Joins Jesse Lee Peterson! (#449)" (2026-04-17).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('449')
FATHERS = '<a href="../../atc/earlychurchfathers/#viii-conclusion">The Early Church Fathers, section VIII</a>'
IDOL = '<a href="../../atc/catholicism/#viii-idolatry">Roman Catholicism Leads to Hell, section VIII</a>'

Q(darwin('Mark', 7, 7, 9))

P('In April 2026 Jesse Lee Peterson had Jay Dyer, a writer and YouTuber who was raised Baptist and became Eastern Orthodox, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 449</a>). '
  'Dyer explains why he believes the Orthodox Church is the true church: its tradition, its bishops, its liturgy, and its prayers to Mary and the saints. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"They\'re The Successors To The Apostles"')
P('Dyer says,')
Q(fs('So if you read the church fathers after the apostles of the first, second and third century, whether it\'s Irenaeus or Cyprian or Ignatius or Clement, they all teach the same thing that we teach and they\'re the successors to the apostles.', 'Jay Dyer'))
P('and that Paul ' + fq('established worship services for the church that are not directly written in scripture') + '. But a church cannot be proved true by its age or by a line of bishops. Jesus told the leaders of His own day, who had a far older line than any bishop, "in vain they worship me, teaching teachings, commandments of men" (quoted at the top). Paul warned, "Beware lest there will be anyone who carries you off as spoil through the philosophy and empty deceitfulness, according to the tradition of the men" (' + r('Colossians', 2, 8) + '). Even in the apostles\' own lifetime, wolves were rising up from among the elders (' + r('Acts', 20, 29, 30) + '). What the apostles taught is written, and the Scripture is "God-breathed" (' + r('2 Timothy', 3, 16) + '). Darwin has gone through the fathers Dyer names. See ' + FATHERS + '.')

H('II', '"Queen Of Heaven"')
P('Asked where the Bible says Mary prays for us, Dyer answers,')
Q(fs('So the answer would be, if you look at Hebrews 11 and you look at Revelation 12 and you look at Revelation 5, 6, 7, 8, you can see that the saints are in heaven.', 'Jay Dyer'))
P('and later, ' + fq('And that\'s why in Revelation 12, you see Mary presented as the Queen of Heaven, we believe.') + ' But Revelation 12 does not name Mary or call anyone a queen:')
Q(rendering('', 'Revelation', 12, 1))
P('The Scripture uses the words "queen of the heavens" for one thing only, the goddess that Judah burned incense to, the idolatry that brought Jerusalem down. The people answered Jeremiah,')
Q(rendering('', 'Jeremiah', 44, 17))
P('Mary herself said, "my spirit rejoices in God my Savior" (' + r('Luke', 1, 47) + '). She needed a Savior. When a woman cried out to Jesus, "Blessed is the womb which bore you," He answered, "Yet indeed, blessed are those who hear the word of God and keep it!" (' + r('Luke', 11, 27, 28) + ').')
P('As for Revelation 5, the "golden bowls full of incense" are "the prayers of the saints" (' + r('Revelation', 5, 8) + '), offered up to God. Nothing there tells the living to pray to the dead. The law calls "a seeker to the dead ones" an abomination (' + r('Deuteronomy', 18, 11) + '), and "there is one God, and one mediator of God and men, a man, Christ Joshua" (' + r('1 Timothy', 2, 5) + '). See ' + IDOL + ', and ' + FS('catholic-nun', 'Another Foundation') + '.')

H('III', '"Y\'all Cry Over Jesus"')
P('Peterson mocks the Orthodox for weeping over the death of Christ every year, since Jesus is alive. Dyer answers that the point is to weep over the sins that put Him there. On this the Scripture is plain. As Jesus was led out to be crucified,')
Q(darwin('Luke', 23, 27, 28))
P('Christ, "rising from the dead, dies no more. Death no longer rules over him" (' + r('Romans', 6, 9) + '). Jesus told the women to weep for themselves, not for Him. Dyer\'s answer, that the tears are for sin, is closer to that than a yearly mourning over His death.')

H('IV', '"Jesus Said Anyone That Has Anger Is A Murderer"')
P('Peterson tells Dyer,')
Q(fs('Jesus said anyone that has anger is a murderer, and you should not trust an angry person.', 'Jesse Lee Peterson'))
P('Dyer is right to answer, ' + fq('No, that\'s not what Jesus said.') + ' Jesus said,')
Q(darwin('Matthew', 5, 22))
P('"Vainly" angry. And it is John, not Jesus, who wrote that "Everyone who hates his brother is a murderer" (' + r('1 John', 3, 15) + '). God Himself is "a God who is indignant every day" (' + r('Psalms', 7, 11) + '), and Jesus was "looking around at them with anger" (' + r('Mark', 3, 5) + '). Peterson also says ' + fq('God did not give you emotions.') + ' But God "is love" (' + r('1 John', 4, 8) + '), God hates (' + r('Psalms', 5, 5) + '), and Jesus wept (' + r('John', 11, 35) + ').')

H('V', '"Nowhere In The Bible Where He Said, I Am God"')
P('Peterson presses his usual point, ' + fq('But nowhere in the Bible where he said, I am God.') + ' Dyer answers with the Angel who bore God\'s name (' + r('Exodus', 23, 21) + ') and with Thomas, who said to the risen Jesus, "My Lord and My God!" (' + r('John', 20, 28) + '). Jesus did not correct him. And the Father says to the Son, "Your throne, the God, is forever and ever" (' + r('Hebrews', 1, 8) + '). See ' + FS('theo-kousouli', 'Before Abraham Was, I Am') + '.')

H('VI', 'Conclusion')
P('Dyer looked for the oldest church and found one that prays to a "Queen of Heaven," a name the Bible gives only to an idol. Peterson sees the problem with Mary but then misquotes Jesus on anger and denies that Jesus is God. The answer to both is the written word: "Well do you leave the commandent of God, so that you might keep your tradition" (' + r('Mark', 7, 9) + ').')

finish('jay-dyer', 'Queen Of The Heavens: Jay Dyer On The Fallen State', 'Queen Of The Heavens',
       'An Orthodox Christian On Tradition, Mary And The Saints, And Jesse Lee Peterson')
