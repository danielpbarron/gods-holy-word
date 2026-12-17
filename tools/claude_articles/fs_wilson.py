# Builds docs/claude/fallenstate/psychic/index.html, answering The Fallen State episode
# "Professional Psychic & Occult Priestess Joins Jesse! (#158)" (2020-01-24).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('158')

Q(rendering('', 'Hebrews', 9, 27))

P('In January 2020 Jesse Lee Peterson had Rev. Korinne Wilson, a professional psychic and Wiccan priestess, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 158</a>). '
  'She says she worships a god and a goddess, receives messages from a spirit guide, hears the dead, believes souls are perfected over thousands of years of reincarnation, does not believe she sins, and says the devil is only a force. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Thousands Of Years Of Reincarnation"')
P('Asked whether human beings are in a fallen state, Wilson says,')
Q(fs('I believe that we are at a time, we\'ve had thousands of years of reincarnation to get our soul perfect, and you have either done it by now or you have not.', 'Korinne Wilson'))
P('But a man lives once and dies once, and then comes the judgment (quoted at the top). No soul is perfected by coming back. "For all sinned and fall short of the glory of the God" (' + r('Romans', 3, 23) + '), and the only way out is the One who died once for sins: "the Christ, having been offered once to bear sins of many" (' + r('Hebrews', 9, 28) + '). See ' + A('hell', 'Hell') + '.')

H('II', '"My Main Operator Spirit Guide"')
P('Wilson says her messages come from ' + fq('their spirit guides or angels and my people upstairs') + ', and of her own,')
Q(fs('So I have a main operator spirit guide, like he\'s my phone connector. And he is Hermes Trismegestus. Hermes is a Greek God, as you might know.', 'Korinne Wilson'))
P('Hermes appears once in the Bible. When Paul healed a lame man in Lystra, the crowd took him for that god:')
Q(darwin('Acts', 14, 11, 12))
P('Paul did not accept the name. He and Barnabas tore their clothes and told them to turn "from these worthless things to the living God, who made the heaven and the earth and the sea and all things in them" (' + r('Acts', 14, 15) + '). The spirit that answers to the name Hermes is no messenger of God, for "the things which the nations sacrifice, they sacrifice to demons and not to God" (' + r('1 Corinthians', 10, 20) + '). God forbids seeking such spirits at all:')
Q(darwin('Deuteronomy', 18, 10, 12))
P('See ' + FS('male-witch', 'Gods That Are Demons') + '.')

H('III', '"I Don\'t Believe I Sin"')
P('Asked whether she sins, Wilson says,')
Q(fs('I don\'t lie, I don\'t cheat, I don\'t steal. So I don\'t believe I sin.', 'Korinne Wilson'))
P('Yet in the same hour she says she worships a god and a goddess and speaks with a Greek god. The first commandment is the first sin to break: "You shall not have other gods upon my face" (' + r('Exodus', 20, 3) + '). "If we say that we do not have sin, we deceive ourselves, and the truth is not in us" (' + r('1 John', 1, 8) + ').')

H('IV', '"Buddha Means Anointed Or Christed"')
P('Wilson, who is also a Buddhist, says ' + fq('So Buddha means anointed or Christed. Same difference, only thousands of years before Christ.') + ' It does not. "Buddha" means "awakened." It is "Christ" that means "anointed," and there is only one: "the salvation is not in any other, for neither is another name that has been given in men in which it is necessary to save us" (' + r('Acts', 4, 12) + '). See ' + FS('buddhist-priest', 'No Other Name') + '.')

H('V', '"A God And A Goddess"')
P('Wilson says, ' + fq('I\'m Wiccan in particular, and we worship basically a god and a goddess, a masculine and feminine form') + '. Israel once did the same. They made ' + sq('cakes for the queen of the heavens', 'Jeremiah', 7, 18) + ', and God said it was to provoke Him. There is no goddess. ' + sq('Yehvah our Gods, Yehvah is one.', 'Deuteronomy', 6, 4) + ' Asked what God looks like, Wilson says, ' + fq('So when I see the highest high, the most high I see light and that\'s all that I see no details.') + ' But God is not a light without form. ' + sq('Yehvah is a man of war.', 'Exodus', 15, 3) + ' See ' + A('lordisaman', 'The LORD Is A Man') + '.')

H('VI', '"I Can Hear The Dead"')
P('Wilson says her dead father is in ' + fq('a purgatory realm') + ', ' + fq('an in between realm between here and heaven') + ', and that she comforted him there. She says, ' + fq('I\'ve helped disembodied spirits go home') + ' and ' + fq('I can hear them and I can hear the dead.') + ' But there is no realm in between, and no one helps the dead across. Abraham says to the rich man in torment,')
Q(S('Luke', 16, 26))
P('And God forbids the whole practice: ' + sq('Do not turn to the mediums and to the familiar spirits.', 'Leviticus', 19, 31) + ' The voices she hears are not the dead.')

H('VII', '"Satan Is Death"')
P('Asked whether there is a God and a devil, Wilson says, ' + fq('I believe there is a force that we call evil.') + ' Asked whether she has met Satan, she says, ' + fq('I\'ve looked for Satan everywhere and all I can find is death. Satan is death.') + ' But the devil is not a force. He is one who walks and seeks: ' + sq('Your adversary the devil walks around as a roaring lion, seeking whom he may swallow up', '1 Peter', 5, 8) + '. He is ' + sq('the ancient snake, who is called Devil and Satan, who deceives the whole inhabited world', 'Revelation', 12, 9) + ', and a woman who cannot find him has been deceived by him.')

H('VIII', '"The God Source From Within"')
P('Wilson says Buddhism is ' + fq('about being able to get to the God source from within') + '. But God is not a source inside every man. Of men as they are born it is written, ' + sq('There is none who seeks the God.', 'Romans', 3, 11) + ', and the spirit of God dwells only in those who are Christ\'s (' + r('Romans', 8, 9) + ').')

H('IX', 'Conclusion')
P('Wilson is sincere and searching, but every voice she trusts is one God told His people not to seek. "Should not a people seek their Gods? Should they seek the dead on behalf of the living?" (' + r('Isaiah', 8, 19) + '). There is no next life to try again: "it is appointed to men once to die, and after this judgment."')

finish('psychic', 'Appointed Once To Die: Rev. Korinne Wilson On The Fallen State', 'Appointed Once To Die',
       'The False Teaching Of Korinne Wilson')
