# Builds docs/claude/fallenstate/catholic-nun/index.html, answering The Fallen State episode
# "Catholic Nun, Sister Rose Pacatte, Joins Jesse! (#171)" (2020-05-01).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('171')

Q(rendering('', '1 Corinthians', 3, 11))

P('In May 2020 Jesse Lee Peterson had Sister Rose Pacatte, a Catholic nun of the Daughters of St. Paul, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 171</a>). '
  'She explains Catholic belief: that the church is built on Peter and the popes, that its tradition stands beside the Scripture, that the church can say a man is forgiven, and that the pope cannot err in faith and morals. Peterson asks her about the order of God, and she says she does not believe men are over women and is not sure creation took six days. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Upon This Rock I Will Build My Church"')
P('Pacatte says the Catholic Church preserved the faith ' + fq('because Jesus said, you are Peter and upon this rock, I will build my church') + '. Jesus did say,')
Q(darwin('Matthew', 16, 18))
P('But the rock is not Peter and his successors. "No one is able to lay another foundation besides the one which is laid, which is Joshua Christ" (quoted at the top), and "the rock was the Christ" (' + r('1 Corinthians', 10, 4) + '). Peter called himself "the fellow elder" of the elders he wrote to (' + r('1 Peter', 5, 1) + '), not their head.')

H('II', '"Sacred Scripture And Sacred Tradition"')
P('She says,')
Q(fs('We believe that the sources of sacred scripture are the sources of our belief, our sacred scripture and sacred tradition, which is held by the teaching authority of the Pope given to the Pope through St. Peter by Jesus, and that has been carried through.', 'Rose Pacatte'))
P('and of the pope, ' + fq('when it comes to faith and morals, the pope cannot make a mistake') + '. But Jesus said to the men who held to their tradition, "nullifying the word of God with your tradition which you handed down" (' + r('Mark', 7, 13) + '). And Peter himself, the first "pope," made a mistake in the faith, and Paul said so: "Now when Peter came to Antioch, I opposed him to his face, because he was condemned" (' + r('Galatians', 2, 11) + '). See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '.')

H('III', '"If I Say You Are Forgiven"')
P('Pacatte says,')
Q(fs('The Catholic Church says, if I say you are forgiven, you are forgiven because of the seven sacraments.', 'Rose Pacatte'))
P('But the scribes were right about this one thing:')
Q(darwin('Mark', 2, 7))
P('Jesus answered them by showing that He is God and has that authority (' + r('Mark', 2, 10, 'Mark 2:10-11') + '). No priest shares it. "For there is one God, and one mediator of God and men, a man, Christ Joshua" (' + r('1 Timothy', 2, 5) + ').')

H('IV', '"I Don\'t Believe Men Are Over Women"')
P('Asked about the order of God, she says,')
Q(fs('I don\'t believe men are over women.', 'Rose Pacatte'))
P('and of the creation of the woman from the man, ' + fq('I believe that that\'s what the scriptures say') + ', but not whether creation took seven days. But Paul says, "For man is not out of woman, but woman out of man" (' + r('1 Corinthians', 11, 8) + '), and "the head of a woman is the man" (' + r('1 Corinthians', 11, 3) + '). And God wrote the days with His own finger:')
Q(darwin('Exodus', 20, 11))
P('See ' + BC('genesis-numbers', 'The Flood Was Real') + ' and ' + FS('john-west', 'The Head Of The Woman') + '.')

H('V', 'Conclusion')
P('Sister Pacatte is kind and sincere, but her church rests on Peter instead of Christ, on tradition beside the Scripture, and on a pope who "cannot make a mistake." Peterson is right about the order of God, and she sets it aside. "No one is able to lay another foundation besides the one which is laid."')

finish('catholic-nun', 'Another Foundation: Sister Rose Pacatte On The Fallen State', 'Another Foundation',
       'A Catholic Nun On Peter, Tradition, Forgiveness, And The Order Of God')
