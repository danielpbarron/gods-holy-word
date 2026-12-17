# Builds docs/claude/fallenstate/michael-shermer/index.html, answering The Fallen State episode
# "Atheist Michael Shermer Joins Jesse! (#173)" (2020-05-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('173')
CAUSE = '<a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, section I</a>'

Q(rendering('', 'Isaiah', 45, 7))

P('In May 2020 Jesse Lee Peterson had Dr. Michael Shermer, publisher of <i>Skeptic</i> magazine, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 173</a>). '
  'Shermer, who says he was a Christian for seven years before becoming an atheist, gives his main reason: why would an all-good, all-powerful God let children die of leukemia? Peterson answers that God allows such things but does not do them. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Why Would God Allow That?"')
P('Shermer asks,')
Q(fs('Why would innocent children be, you know, felled by cancer, by hurricanes and tsunamis? And why would God allow that? Well, maybe he can\'t. Maybe he\'s just not omniscient.', 'Michael Shermer'))
P('and concludes, ' + fq('In my opinion, there is no good answer other than, well, there\'s no God and just stuff happens.') + ' But the question assumes that there are innocent people and that God owes them a painless life. Scripture says "all sinned" (' + r('Romans', 3, 23) + '). When men asked Jesus about eighteen killed by a falling tower, He did not say they were worse than others, and He did not say God was absent:')
Q(darwin('Luke', 13, 4, 5))
P('And the man who demands that God explain Himself is answered: "Yet indeed, O man, who are you who answers back to the God?" (' + r('Romans', 9, 20) + ').')

H('II', '"He\'s Allowed To Happen, But He Doesn\'t Do It"')
P('Peterson answers Shermer,')
Q(fs('Well, you got it wrong when you say that God is doing it. He\'s allowed to happen, but he doesn\'t do it. It\'s a sin. It\'s a falling away from God that brings these things up on you and your family because you serve a different God.', 'Jesse Lee Peterson'))
P('and earlier, ' + fq('So God doesn\'t take life away like that.') + ' But Job, when his children were killed, said, "Yehvah gave, and Yehvah has taken. Blessed be the name of Yehvah" (' + r('Job', 1, 21) + '), and "In all this Job did not sin with his lips" (' + r('Job', 2, 10) + '). God says it Himself: "I form the light and create darkness. I make peace and create evil. I, Yehvah, do all these things" (quoted at the top). "If there is evil in a city, has not Yehvah done it?" (' + r('Amos', 3, 6) + '). To Moses He said,')
Q(darwin('Exodus', 4, 11))
P('And of a man born blind, Jesus said, "Neither this one sinned nor his parents, but that the works of God might be manifested in him" (' + r('John', 9, 3) + '). Peterson lays such things at the door of a family\'s falling away from God, but Jesus did not. "From him and through him and unto him are all things" (' + r('Romans', 11, 36) + '). See ' + CAUSE + ', where Darwin writes on God as the cause of all things.')

H('III', 'Conclusion')
P('Shermer cannot believe in a God who would let a child die, and Peterson tries to save God from the charge by saying He only allows it. Both make God smaller than He says He is. "Is it not from the mouth of the Most High that the bad and the good go out?" (' + r('Lamentations', 3, 38) + ').')

finish('michael-shermer', 'I Make Peace And Create Evil: Michael Shermer On The Fallen State', 'I Make Peace And Create Evil',
       'An Atheist On Why God Would Allow Suffering, And Jesse Lee Peterson\'s Answer')
