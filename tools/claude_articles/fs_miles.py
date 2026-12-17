# Builds docs/claude/fallenstate/krissy-miles/index.html, answering The Fallen State episode
# "Pastor Krissy Miles Joins Jesse Lee Peterson on The Fallen State! (#434)" (2025-12-19).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('434')

Q(rendering('', '1 John', 3, 4))

P('In December 2025 Jesse Lee Peterson had Krissy Miles, executive pastor of Influence Church, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 434</a>). '
  'Peterson asks her about obeying her husband, about being born again, and about sin, and then says that God never called drunkenness, homosexuality, lying or stealing sin. Miles says that men and women are equal in Christ, that a man is born again by inviting Jesus to be Lord, and that God never forces anything on us. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"God Never Said That Those Things Are Sin"')
P('Peterson says,')
Q(fs('But a lot of people, because they hear the preacher and the parents call those things sin, they think that when they are alcoholics or they think that when they\'re lesbians, homosexuals, or drug addicts, or they\'re lying and stealing and all those things, they feel guilty because they think that they are sinning.', 'Jesse Lee Peterson'))
P('and ' + fq('But God never said that those things are sin.') + ' But God wrote, "You shall not steal. You shall not answer against your neighbor as a witness of falsehood" (' + r('Exodus', 20, 15, 'Exodus 20:15-16') + '), and "the sin is the lawlessness" (quoted at the top). Of homosexuality He said, "It is an abomination" (' + r('Leviticus', 18, 22) + '). And Paul named the very things Peterson lists:')
Q(rendering('', '1 Corinthians', 6, 9, ref='1 Corinthians 6:9-10'))
P('Peterson is right that sin is of the heart. But Christ, who said so, named the deeds that come out of it:')
Q(darwin('Matthew', 15, 19, 20))
P('The heart and its deeds are both sin, and the men who did these things were not told they had no reason to feel guilty. They were told, "And these things some of you were. But you were washed" (' + r('1 Corinthians', 6, 11) + '). See ' + A('homosexuality', 'Homosexuality &amp; Marriage') + '.')

H('II', '"No Difference Between Male And Female"')
P('Asked whether she obeys her husband, Miles says, ' + fq('We are mutually submitted to one another, as Scripture says') + ', and')
Q(fs('So the Bible teaches that there is no difference between male and female.', 'Krissy Miles'))
P('Paul did write, "there is not male and female; for you are all one in Christ Joshua" (' + r('Galatians', 3, 28) + '). But that is about who is saved, not about who leads. The same apostle wrote, "I do not permit a woman to teach, nor to have authority over a man" (' + r('1 Timothy', 2, 12) + '), and "Wives, be subject to your own husbands... in everything" (' + r('Ephesians', 5, 22, 'Ephesians 5:22-24') + '). A woman who is "executive pastor" over men is not keeping that order. See ' + FS('garland-hunt', 'Let A Woman Learn In Quietness') + ' and <a href="../../atc/women/#ii-authority">Scriptural View Of Women, section II</a>.')

H('III', '"God Will Never Force Anything On Us"')
P('Asked how she knows she is born again, Miles says,')
Q(fs('We say, I\'m repenting from my past ways and I\'m asking Jesus to not only come in and wash me clean from my past sin, but I\'m also inviting him to be the Lord of my life.', 'Krissy Miles'))
P('and later, ' + fq('God will never force anything on us.') + ' But the new birth is not something a man does by inviting Jesus in:')
Q(darwin('John', 1, 12, 13))
Q(darwin('John', 6, 44))
P('"So then, it is not of the one who wills, nor of the one who runs, but of God who has mercy" (' + r('Romans', 9, 16) + '). See ' + A('whatmustido', 'What Must I Do To Be Saved?') + ' and <a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, section I</a>.')

H('IV', 'Conclusion')
P('Peterson calls sin only what is in the heart and says the deeds God named are not sin. Miles says a woman may lead men in the church and that a man is born again by his own choice. Both put their own ideas in place of what God wrote. "The sin is the lawlessness," and a man is born "not of the will of man, but of God."')

finish('krissy-miles', 'The Sin Is The Lawlessness: Pastor Krissy Miles On The Fallen State', 'The Sin Is The Lawlessness',
       'Peterson And Miles On Sin, Women Pastors, And The New Birth')
