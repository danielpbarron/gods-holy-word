# Builds docs/claude/fallenstate/buddhist-priest/index.html, answering The Fallen State episode
# "Buddhist Priest Joins Jesse! (#209)" (2021-03-05).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('209')

Q(darwin('Acts', 4, 12))

P('In March 2021 Jesse Lee Peterson had Rev. Gyokei Yokoyama, a priest of the Sozenji Buddhist Temple in Montebello, California, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 209</a>). '
  'Peterson asks him whether there is a God above the Buddha, whether Satan is real, and what happens after death. Yokoyama answers that understanding comes from God and from the self, that Satan is a state of mind, and that a future Buddha will come. Peterson, for his part, says men fall away from God as children when their families make them angry. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"From The God And Comes From The Self"')
P('Asked whether his understanding comes from God or from himself, Yokoyama says,')
Q(fs('My personal take is that this understanding comes from the God and comes from the self.', 'Gyokei Yokoyama'))
P('and he speaks of the self as ' + fq('the embodiment of the God') + '. But God says,')
Q(rendering('', 'Isaiah', 45, 22))
P('"I am Yehvah, and there is no other" (' + r('Isaiah', 45, 5) + '). Man is not a piece of God waiting to be awakened. He is a creature, and to look inward for the divine is to serve "the creature rather than the creator" (' + r('Romans', 1, 25) + ').')

H('II', '"A State Of Human Mind"')
P('Asked whether there is a Satan, Yokoyama says, ' + fq('We see that more as a state of human mind.') + ' But Jesus said,')
Q(darwin('John', 8, 44))
P('The devil is a person, "the ancient snake, who is called Devil and Satan, who deceives the whole inhabited world" (' + r('Revelation', 12, 9) + '). Calling him a state of mind is one of his deceptions.')

H('III', '"There\'s A Future Buddha"')
P('Yokoyama speaks of the realms of rebirth, and says,')
Q(fs('But then there\'s a future Buddha who will appear in the Buddha.', 'Gyokei Yokoyama'))
P('But men are not reborn in other realms: "it is appointed to men once to die, and after this judgment" (' + r('Hebrews', 9, 27) + '). And the one who is coming is not a new teacher but the same one who left:')
Q(darwin('Acts', 1, 11))
P('Jesus did not say He was one awakened teacher among many. He said, "I am the way and the truth and the life. No one comes to the father except through me" (' + r('John', 14, 6) + '). "Neither is another name" (quoted at the top).')

H('IV', '"We Fall Away From God When We\'re Born Into Families"')
P('Asked whether men are in a fallen state, Peterson gives his own answer:')
Q(fs('I believe that we fall away from God, when we\'re born into families that are all screwed up.', 'Jesse Lee Peterson'))
P('and ' + fq('They call, as little children, they call you to fall away from God by making you angry and judgmental.') + ' But a child does not start out with God and then lose Him when his mother makes him angry. "The wicked are estranged from the womb. They go astray from the belly, speaking lies" (' + r('Psalms', 58, 3) + '). Men are fallen because "through one man the sin entered into the world" (' + r('Romans', 5, 12) + '), not because of their parents. See ' + FS('miguel-martinez', 'Through One Man') + '.')

H('V', 'Conclusion')
P('Yokoyama is gracious, and he admits that the age of the Dharma and the coming Buddha are "more like a myth." But a self that is partly God, a Satan who is only a mood, and a Buddha yet to come cannot save anyone. "The salvation is not in any other."')

finish('buddhist-priest', 'No Other Name: A Buddhist Priest On The Fallen State', 'No Other Name',
       'Rev. Gyokei Yokoyama On God, Satan, And The Future Buddha')
