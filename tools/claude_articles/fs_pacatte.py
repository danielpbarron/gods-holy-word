# Builds docs/claude/fallenstate/catholic-nun/index.html, answering The Fallen State episode
# "Catholic Nun, Sister Rose Pacatte, Joins Jesse! (#171)" (2020-05-01).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('171')
_keys_note = []
def keys_note():
    if _keys_note: return again(_keys_note[0])
    _keys_note.append(fn('It is the role of a true assembly to forgive its members or to put them out. Christ said, ' + sq('I give to you the keys of the kingdom of the heavens, and whatever you bind on the earth shall be bound in the heavens, and whatever you loose on the earth shall be loosed in the heavens', 'Matthew', 16, 19) + ', and to His disciples, ' + sq('If you forgive the sins of any, they are forgiven them. If you hold any, they have been held', 'John', 20, 23) + '. Of a brother who sins He said, ' + sq('if he refuses to hear even the assembly, let him be to you as the heathen and the tax collector. Truly I say to you, whatever you bind upon the earth shall be bound in the heaven', 'Matthew', 18, 17, 18) + '. So Paul told the assembly at Corinth, ' + sq('you will put away the evil one from among yourselves', '1 Corinthians', 5, 13) + ', and afterward, ' + sq('you should rather forgive and comfort him', '2 Corinthians', 2, 7) + '. But this is forgiveness in a different sense than that of God absolving sin.'))
    return _keys_note[0]

_preach_note = []
def preach_note():
    if _preach_note: return again(_preach_note[0])
    _preach_note.append(fn('Peterson\'s question was about women who "want to be preachers now and pastors and bishops," that is, leaders over an assembly, and that is what Scripture forbids: ' + sq('Let your women be silent in the assemblies', '1 Corinthians', 14, 34) + '. It is not wrong for a woman to preach in the sense of proclaiming the truth outside of an assembly. Of the Samaritan woman it is written, ' + sq('many of the Samaritans believed in him because of the word of the woman who testified', 'John', 4, 39) + '. Anna ' + sq('spoke about him to all who were waiting for redemption in Jerusalem', 'Luke', 2, 38) + ', and ' + sq('Mary the Magdalene comes announcing to the disciples that she saw the Lord', 'John', 20, 18) + '. ' + sq('The women who bring good news are a great host', 'Psalms', 68, 11) + '. As Darwin writes, "Women are not forbidden to speak under all circumstances" (<a href="../../atc/women/#iii-submission">Women, section III</a>).'))
    return _preach_note[0]


Q(rendering('', '1 Corinthians', 3, 11))

P('In May 2020 Jesse Lee Peterson had Sister Rose Pacatte, a Catholic nun of the <a href="https://pauline.org/">Daughters of St. Paul</a>,' + site('https://pauline.org/', 'The website is that of the Daughters of St. Paul, a Catholic congregation of sisters. It is the website of her order, not her own.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 171</a>). '
  'She explains Catholic belief: that the church is built on Peter and the popes, that its tradition stands beside the Scripture, that the church can say a man is forgiven,' + keys_note() + ' and that the pope cannot err in faith and morals. She also says that the creeds are what make men Christians, that a woman may preach,' + preach_note() + ' that not everything Paul said was right, and that the order of God made sense two thousand years ago but does not anymore. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Upon This Rock I Will Build My Church"')
P('Pacatte says the Catholic Church preserved the faith ' + fq('because Jesus said, you are Peter and upon this rock, I will build my church') + '. Jesus did say,')
Q(darwin('Matthew', 16, 18))
P('The assembly is built on the apostles and prophets, and Peter is one of them. It was ' + sq('built upon the foundation of the apostles and prophets, Joshua Christ himself being the chief cornerstone', 'Ephesians', 2, 20) + ', and of the holy city it is written, ' + sq('the wall of the city has twelve foundations, and upon them twelve names of the twelve apostles of the lamb', 'Revelation', 21, 14) + '. So Christ is the chief rock, but not the only rock: "the rock was the Christ" (' + r('1 Corinthians', 10, 4) + '), and "No one is able to lay another foundation besides the one which is laid, which is Joshua Christ" (quoted at the top). But Peter is not the only one it is built on, nor is he set over the rest, and Scripture gives him no successors. He called himself "the fellow elder" of the elders he wrote to (' + r('1 Peter', 5, 1) + '), not their head. The popes are another foundation.')

H('II', '"Sacred Scripture And Sacred Tradition"')
P('She says,')
Q(fs('We believe that the sources of sacred scripture are.. the sources of our belief are sacred scripture and sacred tradition, which is held by the teaching authority of the Pope given to the Pope through St. Peter by Jesus, and that has been carried through.', 'Rose Pacatte', words='We believe that the sources of sacred scripture are the sources of our belief, our sacred scripture and sacred tradition, which is held by the teaching authority of the Pope given to the Pope through St. Peter by Jesus, and that has been carried through.'))
P('and of the pope, ' + fq('when it comes to faith and morals, the pope cannot make a mistake') + '. But Jesus said to the men who held to their tradition, "nullifying the word of God with your tradition which you handed down" (' + r('Mark', 7, 13) + '). And Peter himself, the first "pope," made a mistake in the faith, and Paul said so: "Now when Peter came to Antioch, I opposed him to his face, because he was condemned" (' + r('Galatians', 2, 11) + '). See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '.')

H('III', '"If I Say You Are Forgiven"')
P('Pacatte says,')
Q(fs('The Catholic Church says, if I say you are forgiven, you are forgiven because of the seven sacraments.', 'Rose Pacatte'))
P('But the scribes were right about this one thing:')
Q(darwin('Mark', 2, 7))
P('Jesus answered them by showing that He is God and has that authority (' + r('Mark', 2, 10, 'Mark 2:10-11') + '). No priest shares it.' + keys_note() + ' "For there is one God, and one mediator of God and men, a man, Christ Joshua" (' + r('1 Timothy', 2, 5) + ').')

H('IV', '"It\'s The Creed That Makes Us All Christians"')
P('Pacatte says,')
Q(fs('Well, every Christian, every Christian believes in the Apostles\' Creed and in the Nicene Creed, which is a little bit slightly more elaborated version.', 'Rose Pacatte'))
P('and, ' + fq('So it\'s the creed that makes us all Christians.') + ' But no creed makes a Christian. The creeds were written by men centuries after the apostles, and the Scripture never names them. A man is saved by believing on Christ (' + r('Acts', 16, 31) + '), and those who believe are ' + sq('born not of blood, nor of the will of the flesh, nor of the will of man, but of God', 'John', 1, 13) + '. She adds, ' + fq('Christians believe in the Trinity, God the Father, the Son, and the Holy Spirit. That\'s what makes us Christians.') + ' The father, the son and the holy spirit are God. But the creed\'s own formula is not found in the Scripture. See <a href="../../atc/heisholygods/">He Is Holy Gods, section V, "An Unholy Creed"</a>.')

H('V', '"The Grace Of The Sacraments"')
P('Asked whether she has perfect peace, Pacatte says she has ' + fq('the grace of the sacraments of the Holy Eucharist and and reconciliation and and and being confirmed in the spirit') + ', and then, ' + fq('It\'s not God\'s job to give me peace.') + ' It is her own job to seek it, she goes on, and God grants it by working with her and with others. But grace does not come through rites worked by a priest:')
Q(S('Ephesians', 2, 8, 9))
P('And peace is exactly what Christ gives His own: ' + sq('Peace I leave to you. my peace I give to you', 'John', 14, 27) + '.')

H('VI', '"Not Everything He Said Was Right"')
P('When Peterson brings Paul\'s words about the man and the woman, Pacatte says of the apostle,')
Q(fs('But not everything he said was right.', 'Rose Pacatte'))
P('and, ' + fq('I think that our understanding of Christian teaching has grown from those initial words on a page.') + ' She says the Scripture is true and ' + fq('some of it really happened') + ', and she will not say ' + fq('whether or not God took a rib from Adam to make a woman') + '. But Paul wrote, ' + sq('let him acknowledge the things which I write to you, that they are the lord\'s commandments', '1 Corinthians', 14, 37) + '. ' + sq('Every writing is God-breathed', '2 Timothy', 3, 16) + ', and ' + sq('The head of your word is truth', 'Psalms', 119, 160) + '. The rib is written as plainly as anything:')
Q(S('Genesis', 2, 21, 22))
P('And God wrote the days of creation with His own finger:')
Q(darwin('Exodus', 20, 11))
P('See ' + BC('one-blood', 'From One Blood Every Nation', 'x-all-the-high-mountains') + '.')

H('VII', '"It Doesn\'t Make Sense Anymore"')
P('Asked about the order of God, she says,')
Q(fs('I don\'t believe men are over women.', 'Rose Pacatte'))
P('She calls herself ' + fq('a Christian feminist') + ', says a woman ' + fq('can preach') + ',' + preach_note() + ' and says of the order Paul gives,')
Q(fs('I think 2000 years ago, as society organized itself and the church organized itself based on secular world, I think that it made sense, but it doesn\'t make sense anymore.', 'Rose Pacatte'))
P('But Paul did not ground it in the society of his day. He grounded it in creation:')
Q(S('1 Timothy', 2, 12, 13))
P('Adam was formed first in every century. ' + sq('head of a woman is the man', '1 Corinthians', 11, 3) + ', and ' + sq('For man is not out of woman, but woman out of man', '1 Corinthians', 11, 8) + '. See ' + FS('john-west', 'Neither Is The Head Of The Other') + '.')

H('VIII', 'Conclusion')
P('Sister Pacatte is kind and sincere, but her church rests on popes instead of on the apostles and prophets with Christ the chief cornerstone, on tradition beside the Scripture, on creeds and sacraments, and on a pope who "cannot make a mistake," while the apostle Paul, she says, could. "No one is able to lay another foundation besides the one which is laid."')

finish('catholic-nun', 'Another Foundation Is Laid: Sister Rose Pacatte On The Fallen State', 'Another Foundation Is Laid',
       'The Errors Of Sister Rose Pacatte')
