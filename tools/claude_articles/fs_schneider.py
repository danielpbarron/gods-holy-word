# Builds docs/claude/fallenstate/kirt-schneider/index.html, answering The Fallen State episode
# "Rabbi Kirt Schneider Joins Jesse Lee Peterson! (#478)" (2026-11-06).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('478')

Q(darwin('Matthew', 26, 28))

P('In November 2026 Jesse Lee Peterson had the Messianic Jewish pastor Kirt Schneider on <i>The Fallen State</i> (<a href="' + EPU + '">episode 478</a>) to talk about why the Jews reject Jesus. '
  'In it Peterson says that Jesus was against blood sacrifice, that Paul taught it against Jesus and James, and that Rome may have used Paul to start the Catholic Church. Schneider answers some of this rightly, but he calls God "multidimensional" and says a man becomes a Christian by the choice of his own will. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', 'Jesus Was Not Against Blood Sacrifice')
P('Jesse Lee Peterson says,')
Q(fs('Paul believed in the blood, sacrifice of blood, where Jesus did not. Jesus, he rebuked the sacrifice of blood.', 'Jesse Lee Peterson'))
P('and,')
Q(fs('Jesus was against blood sacrifice. And so was James and then and other disciples.', 'Jesse Lee Peterson'))
P('But Jesus Himself said of the cup, "this is my blood which is the new covenant which is shed for many for forgiveness of sins" (quoted at the top). John the Baptist said of Him, "Behold, the lamb of God who removes the sin of the world!" (' + r('John', 1, 29) + '). And,')
Q(rendering('', 'Hebrews', 9, 22))
P('Peterson takes his proof from the words "mercy and not sacrifice": ' + fq('I\'m here for mercy, not sacrifice. So cut out this sacrifice thing and have mercy.') + ' But that is not what Jesus said. He quoted Hosea against the Pharisees, who judged others while they kept the outward ceremonies:')
Q(darwin('Matthew', 12, 7))
P('He did not do away with the sacrifice. He was the sacrifice, and He fulfilled every one that went before Him (' + r('Hebrews', 10, 10, 'Hebrews 10:10-14') + '). Here Schneider answered rightly: ' + fq('the way that God is able to forgive a guilty sinner is when an innocent one dies in that guilty sinner\'s place.') + ' '
  'Yet when Peterson asked him for a yes or no, he said, ' + fq('No and yes.') + ' It is not "no and yes." A man who says Jesus was against the shedding of His own blood does not know Him. See ' + BC('sacrifice', 'The Lamb Of God') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

H('II', 'Paul And James')
P('Peterson asks,')
Q(fs('Why did James have a problem with Paul and Paul had a problem with James, the brother of Jesus?', 'Jesse Lee Peterson'))
P('and says that Barnabas')
Q(fs('he too walked away from Paul after James rebuked Paul.', 'Jesse Lee Peterson'))
P('It was the other way around. Paul rebuked Peter, and it was Barnabas who was carried away by the hypocrisy of those who came from James:')
Q(rendering('', 'Galatians', 2, 11, ref='Galatians 2:11-13'))
P('And James did not rebuke Paul. He agreed with him at the council in Jerusalem that the nations are saved without circumcision (' + r('Acts', 15, 13, 'Acts 15:13-21') + '), and he and Peter and John gave Paul "right hands of fellowship" (' + r('Galatians', 2, 9) + '). Schneider was right to say there was no conflict between them.')
P('Peterson then asks, ' + fq('Is it possible that the Romans leaders used Paul to start the Catholic Church so that they could control the Christians?') + ' and, ' + fq('Why do people believe Paul\'s story when no one saw it, there was no witnesses to it at all.') + ' '
  'But the men traveling with Paul "stood speechless, hearing indeed the voice and seeing no one" (' + r('Acts', 9, 7) + '). And Peter, who walked with Jesus, calls Paul "our beloved brother" and counts his letters with "the rest of the writings":')
Q(rendering('', '2 Peter', 3, 15, ref='2 Peter 3:15-16'))
P('To set Paul against Jesus is to twist the writings "unto their own destruction." Roman Catholicism did not come from Paul. It is the very thing his letters condemn. See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '.')

H('III', '"Multidimensional"')
P('Asked how God can have a son, Schneider says,')
Q(fs('We also kind of understand how there\'s only one God, but multidimensional in nature, father, son, and spirit.', 'Kirt Schneider'))
P('The Scripture does not speak of a God who is "multidimensional." It says, "He is holy Gods" (' + r('Joshua', 24, 19) + '), and God says, "Let us make man in our image" (' + r('Genesis', 1, 26) + '). The son is God (' + r('John', 1, 1) + '), and He has a God (' + r('John', 20, 17) + '). The answer to the Jew who says God has no son is not a word the Bible never uses, but what the Bible says. See ' + A('heisholygods', 'He Is Holy Gods') + '.')

H('IV', 'Not Of The Will Of Man')
P('Schneider says,')
Q(fs('A person becomes a Christian when they choose by the volition of their will to follow the Christ.', 'Kirt Schneider'))
P('and when Peterson asks why people believe the Bible, ' + fq('Right, because they choose to believe it.') + ' But the Scripture says of those who receive Christ,')
Q(darwin('John', 1, 12, 13))
P('And,')
Q(darwin('Romans', 9, 16))
P('Faith is given: "to you it was granted on behalf of Christ, not only to believe in him, but also to suffer on behalf of him" (' + r('Philippians', 1, 29) + '). See <a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, Neither Are In The Truth, section I</a>.')

H('V', 'Conclusion')
P('Peterson set Jesus against His own blood and against Paul, and Schneider, who knew better on the blood, would not tell him plainly that he was wrong. But "without shedding of blood there is no forgiveness," and "the blood of Joshua Christ his son cleanses us from all sin" (' + r('1 John', 1, 7) + ').')

finish('kirt-schneider', 'The Blood Of The Covenant: Rabbi Kirt Schneider On The Fallen State', 'The Blood Of The Covenant',
       'Jesse Lee Peterson Says Jesus Was Against Blood Sacrifice')
