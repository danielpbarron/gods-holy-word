# Builds docs/claude/fallenstate/male-witch/index.html, answering The Fallen State episode
# "Male Witch, Wicca BluMoon, Joins Jesse! (#212)" (2021-03-26).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('212')

Q(darwin('Deuteronomy', 18, 10, 12))

P('In March 2021 Jesse Lee Peterson had a male witch who calls himself Wicca BluMoon, a minister of the Church of Spiritual Humanism, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 212</a>). '
  'He says there are many gods and goddesses, that there is no devil, that he has lived on earth three times before, that witchcraft is mostly used for good, that all religions are welcome, and that the dead go to a "Summerland" in the spirit realm. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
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

H('IV', '"To Better Themselves"')
P('He says of his craft,')
Q(fs('But actually witchcraft doesn\'t hold a lot of negativity unless you mean for it to. But a lot of people use it for healing, use it for the better themselves, not only physically but actually spiritually.', 'Wicca BluMoon'))
P('God does not divide witchcraft into good and bad uses. The whole of it is on the list at the top, and sorcery stands among the works of the flesh, ' + sq('of which I tell you beforehand, just as I also said before, that those who practice such things will not inherit God\'s kingdom', 'Galatians', 5, 19, 21) + '. ' + sq('Woe to those who call bad good, and good bad, who put darkness for light, and light for darkness', 'Isaiah', 5, 20) + '.')

H('V', '"We Like To Welcome Everyone"')
P('Of his church he says,')
Q(fs('Not only if you\'re Wiccan, if you\'re Christian, if you\'re Muslim, if you\'re atheist, heathenism, Luciferian. We like to talk to all religions, to all, to everyone to help better our knowledge of those areas and to welcome everyone with open arms.', 'Wicca BluMoon'))
P('But there are not many paths. ' + sq('what fellowship has light with darkness? And what agreement has Christ with Belial?', '2 Corinthians', 6, 14, 15) + '. Jesus said, "I am the way and the truth and the life. No one comes to the father except through me" (' + r('John', 14, 6) + ').')

H('VI', 'Conclusion')
P('This witch serves gods that the Scripture calls demons. He denies a devil while following a voice in his head, and he hopes for a summerland that the Scripture never mentions. Peterson asks him, ' + fq('Do you love God?') + ' and he answers, ' + fq('I love my gods.') + ' But "to us there is one God, the father, out of whom are all things, and we unto him, and one lord, Joshua Christ, through whom are all things, and we through him" (' + r('1 Corinthians', 8, 6) + ').')

finish('male-witch', 'Gods That Are Demons: A Male Witch On The Fallen State', 'Gods That Are Demons',
       'The False Teaching Of Wicca BluMoon')
