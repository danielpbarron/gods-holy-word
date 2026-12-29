# Builds docs/claude/fallenstate/kirt-schneider/index.html, answering The Fallen State episode
# "Rabbi Kirt Schneider Joins Jesse Lee Peterson! (#478)" (2026-11-06).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('478')

Q(S('John', 1, 12, 13))

P('In November 2026 Jesse Lee Peterson had the Messianic Jewish pastor <a href="https://discoveringthejewishjesus.com/">Kirt Schneider</a>' + site('https://discoveringthejewishjesus.com/', 'The website is that of the ministry Discovering The Jewish Jesus and names Rabbi K. A. Schneider as the one who leads it.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 478</a>) to talk about why the Jews reject Jesus. '
  'Schneider rightly says that God forgives a sinner through the death of an innocent one in his place. But he says a man becomes a Christian by the choice of his own will, he calls God "multidimensional," he goes by the title Rabbi, and when Peterson says Jesus was against blood sacrifice he answers, "No and yes." '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"By The Volition Of Their Will"')
P('Schneider says,')
Q(fs('A person becomes a Christian when they choose by the volition of their will to follow the Christ.', 'Kirt Schneider'))
P('and when Peterson asks why people believe the Bible, ' + fq('Right, because they choose to believe it.') + ' The passage at the top says the opposite. Those who receive Christ were born ' + sq('not of blood, nor of the will of the flesh, nor of the will of man, but of God', 'John', 1, 13) + '. Schneider is right that no one is a Christian by his lineage, "not of blood." But John goes on, "nor of the will of man." And,')
Q(S('Romans', 9, 16))
Q(S('John', 6, 65))
P('Faith itself is given: ' + sq('to you it was granted on behalf of Christ, not only to believe in him, but also to suffer on behalf of him', 'Philippians', 1, 29) + '. See <a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, Neither Are In The Truth, section I</a>.')

H('II', '"Multidimensional"')
P('Schneider says the Jews count Christians as idol worshipers, because to them God has no son and God is not a man. His answer is,')
Q(fs('We also kind of understand how there\'s only one God, but multidimensional in nature, father, son, and spirit.', 'Kirt Schneider'))
P('The Scripture does not speak of a God who is "multidimensional." The answer to the Jew is in his own Scriptures. To "God is not a man," Moses says, ' + sq('Yehvah is a man of war', 'Exodus', 15, 3) + '. To "there is only one," Joshua says, ' + sq('he is holy Gods', 'Joshua', 24, 19) + ', and God says, ' + sq('Let us make man in our image', 'Genesis', 1, 26) + '. The son is God (' + r('John', 1, 1) + '), and He has a God (' + r('John', 20, 17) + '). See ' + A('heisholygods', 'He Is Holy Gods') + ' and ' + A('lordisaman', 'The Lord Is A Man of War') + '.')

H('III', '"Rabbi"')
P('Peterson introduces his guest as "Rabbi," and Schneider goes by that title in his ministry. Christ said,')
Q(S('Matthew', 23, 8))
P('He said it to the crowds and to His disciples (' + r('Matthew', 23, 1) + '), after saying of the scribes and Pharisees that they love ' + sq('to be called by men, \'Rabbi, Rabbi\'', 'Matthew', 23, 7) + '. A man who follows the Christ, as Schneider says he does, is commanded not to take that name.')

H('IV', '"No And Yes"')
P('Peterson says that Jesus was against blood sacrifice and came for mercy instead, and asks Schneider, yes or no. Schneider had already answered him rightly:')
Q(fs('The point is, the way that God is able to forgive a guilty sinner is when an innocent one dies in that guilty sinner\'s place.', 'Kirt Schneider'))
P('But to the question he says, ' + fq('No and yes.') + ' and, ' + fq('No, he came to give his blood and yes, he came to release God\'s mercy.') + ' The question was whether Jesus rebuked the sacrifice of blood, and the answer to that is no. Jesus said of the cup,')
Q(S('Matthew', 26, 28))
P('and ' + sq('without shedding of blood there is no forgiveness', 'Hebrews', 9, 22) + '. Mercy does not stand against the blood. It comes by the blood. Christ said, ' + sq('let your word be, yes yes, no no', 'Matthew', 5, 37) + '. See ' + BC('our-sins', 'Without Shedding Of Blood There Is No Forgiveness') + '.')

H('V', 'Conclusion')
P('Schneider knows that an innocent one died in the sinner\'s place. But he puts the new birth in the will of man, where John says it is not, he explains God with a word the Scripture never uses, and he wears a title Christ forbade.')

finish('kirt-schneider', 'Born Of The Will Of Man: Rabbi Kirt Schneider On The Fallen State', 'Born Of The Will Of Man',
       'The False Teaching Of Kirt Schneider')
