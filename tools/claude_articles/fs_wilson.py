# Builds docs/claude/fallenstate/psychic/index.html, answering The Fallen State episode
# "Professional Psychic & Occult Priestess Joins Jesse! (#158)" (2020-01-24).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('158')

Q(rendering('', 'Hebrews', 9, 27))

P('In January 2020 Jesse Lee Peterson had Rev. Korinne Wilson, a professional psychic and Wiccan priestess, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 158</a>). '
  'She says she worships a god and a goddess, receives messages from a spirit guide, believes souls are perfected over thousands of years of reincarnation, and does not believe she sins. '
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

H('V', 'Conclusion')
P('Wilson is sincere and searching, but every voice she trusts is one God told His people not to seek. "Should not a people seek their Gods? Should they seek the dead on behalf of the living?" (' + r('Isaiah', 8, 19) + '). There is no next life to try again: "it is appointed to men once to die, and after this judgment."')

finish('psychic', 'Appointed Once To Die: Rev. Korinne Wilson On The Fallen State', 'Appointed Once To Die',
       'A Psychic And Wiccan Priestess On Reincarnation, Spirit Guides, And Sin')
