# Builds docs/claude/fallenstate/male-witch/index.html, answering The Fallen State episode
# "Male Witch, Wicca BluMoon, Joins Jesse! (#212)" (2021-03-26).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('212')

Q(darwin('Deuteronomy', 18, 10, 12))

P('In March 2021 Jesse Lee Peterson had a male witch who calls himself Wicca BluMoon, a minister of the Church of Spiritual Humanism, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 212</a>). '
  'He says there are many gods and goddesses, that there is no devil, that he has lived on earth three times before, and that the dead go to a "Summerland" in the spirit realm. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"I Know That There Are Gods"')
P('Asked whether he believes in God, he says,')
Q(fs('I do believe in I know that there are gods and I know that there are goddesses as well.', 'Wicca BluMoon'))
P('and that his power comes from ' + fq('my God and my goddess') + ', the horned god and the goddess, who ' + fq('helps guide us to To our I would say to our summerland which is the afterlife') + '. The Scripture does not deny that there are such beings. It names them:')
Q(darwin('Deuteronomy', 32, 17))
Q(rendering('', '1 Corinthians', 10, 20))
P('There are "many gods and many lords" (' + r('1 Corinthians', 8, 5) + '), but the gods of the nations are demons. Only Yehvah made the heavens and the earth, and "The gods that did not make the heavens and the earth will perish from the earth and from under these heavens" (' + r('Jeremiah', 10, 11) + ').')

H('II', '"We Don\'t Acknowledge That There Is A Devil"')
P('He says,')
Q(fs('But we don\'t acknowledge that there is a devil.', 'Wicca BluMoon'))
P('But he says his path began with a voice: ' + fq('I heard a voice and She was calling to me by my name') + '. A voice that calls a man away from Yehvah to other gods does not need to call itself the devil. "The Satan himself transforms himself into a messenger of light" (' + r('2 Corinthians', 11, 14) + '). Peterson rightly says, ' + fq('I noticed that witches cast spells on people and God cast spells out of people.') + ' Every one of the things listed at the top, the spell, the medium and the "seeker to the dead ones," is "an abomination of Yehvah." When the Ephesians believed, those who practiced magic did not keep it as a gift. They burned their books:')
Q(darwin('Acts', 19, 19))
P('See ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')

H('III', 'Three Lives And The Summerland')
P('He says he has lived on earth three times before, and asked whether he was a witch then, he says, ' + fq('Yes, I was still a witch.') + ' He says he has even talked with the spirit of a daughter from another life, and that when he dies,')
Q(fs('I believe I will go to the afterlife, the Summerland again.', 'Wicca BluMoon'))
P('But a man does not come back:')
Q(rendering('', 'Hebrews', 9, 27))
P('When the rich man died, he did not go to a summerland or come back for another life. He was in torment, and there was no way across:')
Q(darwin('Luke', 16, 22, 23))
Q(darwin('Luke', 16, 26))
P('The spirits that speak to a man who seeks the dead are not his daughter. Seeking them is the abomination of Deuteronomy 18:11. And of the sorcerers the Scripture says that "their part is in the lake that burns with fire and brimstone, which is the second death" (' + r('Revelation', 21, 8) + '). See ' + A('hell', 'Hell') + '.')

H('IV', 'Conclusion')
P('This witch serves gods that the Scripture calls demons. He denies a devil while following a voice in his head, and he hopes for a summerland that the Scripture never mentions. Peterson asks him, ' + fq('Do you love God?') + ' and he answers, ' + fq('I love my gods.') + ' But "to us there is one God, the father, out of whom are all things, and we unto him, and one lord, Joshua Christ, through whom are all things, and we through him" (' + r('1 Corinthians', 8, 6) + ').')

finish('male-witch', 'Gods That Are Demons: A Male Witch On The Fallen State', 'Gods That Are Demons',
       'Wicca BluMoon On Gods, Goddesses, Reincarnation, And The Summerland')
