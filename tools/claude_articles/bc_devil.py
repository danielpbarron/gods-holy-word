# Builds docs/claude/basedcamp/devil/index.html, answering the Based Camp episode
# "Tract 7: The Devil & The Heavenly Host" (2024-07-05).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('tract-7-the-devil-the-heavenly-host')

Q(darwin('John', 8, 44))

P('In July 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their seventh "tract," <a href="' + EPU + '">on the devil and the heavenly host</a>. '
  'The tract says that the devil, the angels, and the holy spirit do not really exist, but are each a "framing device" given to help limited minds think about one God. The devil, it says, is "one avatar of God\'s will," and the holy spirit is the closest word ancient men had for a "cloud intelligence" of future humans. '
  'This is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'The Devil Is Not God')
P('The tract says,')
Q(bc('It seems fairly clear that the only sensible answer for a monotheistic tradition is that this evil entity does not exist distinct from God but instead that this entity is one avatar of God\'s will.'))
P('and')
Q(bc('There is only one God. The Devil does not exist as a meaningfully distinct supernatural entity.'))
P('The tract is right that the devil does nothing outside of God\'s will. God sends deception, and He does it by means of evil spirits (see ' + A('deception', 'Yehvah Is The Cause Of Deception') + ', section I):')
Q(darwin('1 Kings', 22, 19, 23))
P('But the spirit who stood before Yehvah was not Yehvah. He was sent by Him. In the same way Satan is not an "avatar" of God. Jesus called him "a liar and the father of it," in whom "truth is not" (quoted at the top). God cannot lie (' + r('Titus', 1, 2) + '). '
  'If Satan were God, God would be a liar and a murderer from the beginning. And God has prepared a fire for the devil:')
Q(darwin('Matthew', 25, 41))
P('God does not cast Himself into the eternal fire. The devil will be tormented there "day and night forever and ever" (' + r('Revelation', 20, 10) + ').')

H('II', 'The Temptation Of Jesus')
P('The tract says the temptation, as Christians read it, makes no sense:')
Q(bc('How could the Devil meaningfully tempt Christ with rulership over all the world kingdoms if Jesus knew he was God and would reunite with God? Satan is offering him stuff he already owns.'))
P('But Luke records what Satan said:')
Q(darwin('Luke', 4, 5, 8))
P('"They have been delivered to me." As Darwin\'s note says, this appears to be true, at least in part: "the whole world lies in the evil one" (' + r('1 John', 5, 19) + '). Jesus calls him "the ruler of this world" (' + r('John', 12, 31) + '). '
  'Satan offered Jesus the kingdoms without the cross. Jesus refused, and received all authority in heaven and on earth by His death and resurrection (' + r('Matthew', 28, 18) + '). '
  'The tract says instead that Jesus represents the elect, who are ' + bq('God, the Son of God, and Man all simultaneously', 'As such, these individuals are God, the Son of God, and Man all simultaneously.') + '. That is blasphemy. There is one Joshua Christ, and no man is God because he lives well.')

H('III', 'The Holy Spirit Is God')
P('The tract says the holy spirit is')
Q(bc('the singularish Holy Ghost which was the closest term people of that period could come to for cloud intelligence'))
P('and that the angels and the holy spirit ' + bq('do not really “exist.”', 'We will go through these entities in turn but we must be clear that they do not really “exist.”') + ' But Peter said that lying to the holy spirit is lying to God:')
Q(darwin('Acts', 5, 3, 4))
P('The holy spirit is not a future network of men. He is God (see ' + A('heisholygods', 'He Is Holy Gods') + '). And the angels are not framing devices. They ate with Abraham (see ' + BC('angels', 'The Messengers Ate') + ').')

H('IV', '"Not Impede Their Plans"')
P('The tract says of those who follow the devil,')
Q(bc('For that reason we are commanded to treat them with empathy and not impede their plans.'))
P('No such command is in the Scripture. God commands the opposite:')
Q(rendering('', 'Ephesians', 5, 11))
Q(rendering('', 'James', 4, 7))

H('V', '"If We Remove Revolations"')
P('The tract says its view is not in conflict with the Bible')
Q(bc('if we just go by what is in the Bible and we remove Revolations it is not.'))
P('But no one may remove a book of the Scripture:')
Q(rendering('', 'Revelation', 22, 19))

H('VI', 'Conclusion')
P('The tract makes the devil, the angels, the holy spirit, and Jesus into "frameworks," and makes the elect into God. But the Son of God was manifested "so that he might destroy the works of the devil" (' + r('1 John', 3, 8) + '), a real enemy, and God will crush Satan under the feet of His saints (' + r('Romans', 16, 20) + '). '
  'The tract also says it is "a form of idolatry most high" to try to know God directly. But Jesus said, "this is eternal life, that they might know you, the only true God" (' + r('John', 17, 3) + '). See ' + BC('idolatry', 'A Jealous God') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('devil', 'The Father Of Lies: Based Camp on the Devil', 'The Father Of Lies',
       'Based Camp Says The Devil Is An Avatar Of God')
