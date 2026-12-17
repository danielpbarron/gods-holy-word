# Builds docs/claude/fallenstate/buddhist-priest/index.html, answering The Fallen State episode
# "Buddhist Priest Joins Jesse! (#209)" (2021-03-05).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('209')

Q(darwin('Acts', 4, 12))

P('In March 2021 Jesse Lee Peterson had Rev. Gyokei Yokoyama, a priest of the Sozenji Buddhist Temple in Montebello, California, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 209</a>). '
  'Peterson asks him whether there is a God above the Buddha, whether Satan is real, and what happens after death. Yokoyama answers that understanding comes from God and from the self, that Satan is a state of mind, that there are deities everywhere, that the spirits of the dead are invited back with ceremonies, that the self returns to everything and comes back, and that a future Buddha will come. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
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

H('IV', '"Vastness Or Suchness"')
P('Asked whether there is a God above the Buddha, Yokoyama says the God Christians speak of is ' + fq('more kind of close to Dharma, the truth itself we talk about') + ', and,')
Q(fs('The way Zen people describe this truth, we sometimes use the word vastness or suchness', 'Gyokei Yokoyama'))
P('He says we ' + fq('emerge out of, we use the word emptiness') + '. But God is not a vastness, and men did not emerge out of emptiness. ' + sq('In the beginning Gods, he created the heavens and the earth', 'Genesis', 1, 1) + '. He speaks, He sees, He has a name: ' + sq('Yehvah is a man of war. Yehvah is his name', 'Exodus', 15, 3) + '. See ' + A('lordisaman', 'The LORD Is A Man') + '.')

H('V', '"Deities Everywhere"')
P('Yokoyama says, ' + fq('We suggest that we respect the Buddha, Dharma, and Sangha.') + ' and of Japan,')
Q(fs('Everywhere we have deities in the corner of the street in Japan and there\'s the deities in the shrine in the temple.', 'Gyokei Yokoyama'))
P('God has spoken of such things:')
Q(S('Exodus', 20, 4, 5))
P('And of the images themselves, ' + sq('They have a mouth, but they do not speak. They have eyes, but they do not see', 'Psalms', 115, 4, 8) + '. ' + sq('Those who make them will be like them, everyone who trusts in them', 'Psalms', 115, 4, 8, ref='Psalms 115:8') + '.')

H('VI', '"Ceremonies To Invite Them All"')
P('Yokoyama tells of commemorating the spirits of men who died in battle hundreds of years ago:')
Q(fs('We are afraid, yes, people are afraid, but we also have a ritual or ceremonies to invite them all.', 'Gyokei Yokoyama'))
P('He says a Protestant friend told him he could not do that. The friend was right. Among the things God calls an abomination is ' + sq('a seeker to the dead ones', 'Deuteronomy', 18, 10, 12, ref='Deuteronomy 18:11') + '. The dead are not wandering battlefields as ' + fq('lost souls') + ' waiting for a ceremony. ' + sq('the spirit returns to the Gods who gave it', 'Ecclesiastes', 12, 7) + ', and after death is the judgment.')

H('VII', '"We Just Return To Everything"')
P('Asked what happens when a man leaves the body, Yokoyama says,')
Q(fs('This self is made of everything other than what we perceive as a self. So we just return to everything. And we come back and then we have the same conscience we may see it as.', 'Gyokei Yokoyama'))
P('Asked what he would come back as, he says, ' + fq('Can I say dolphin?') + ' But a man is not dissolved into everything, and he does not return as a beast. He is a soul whom God can ' + sq('destroy both the soul and the body in hell', 'Matthew', 10, 28) + '. He dies once (' + r('Hebrews', 9, 27) + '), and he will be raised, ' + sq('those who did good, unto a resurrection of life, but those who did evil, unto a resurrection of condemnation', 'John', 5, 29) + '.')

H('VIII', 'Conclusion')
P('Yokoyama is gracious, and he admits that the age of the Dharma and the coming Buddha are "more like a myth." But a self that is partly God, a Satan who is only a mood, images on every corner, and a Buddha yet to come cannot save anyone. "The salvation is not in any other."')

finish('buddhist-priest', 'No Other Name: A Buddhist Priest On The Fallen State', 'No Other Name',
       'The False Teaching Of Gyokei Yokoyama')
