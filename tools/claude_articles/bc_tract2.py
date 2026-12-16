# Builds docs/claude/basedcamp/fertility/index.html, answering the Based Camp episode
# "Tract 2: Fertility Collapse Is Proof..." (2024-02-23).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('tract-2-fertility-collapse-is-proof')

Q(darwin('Genesis', 1, 26, 27))

P('In February 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their second "tract," <a href="' + EPU + '">on fertility collapse</a>. '
  'It says that falling birth rates are God\'s fire, a "great culling" of the weak; that God is not a God who made man in His image, but mankind\'s own far-future destiny; and that a God who existed before all things is the most unlikely of all possibilities. '
  'All of this is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'God Made Man In His Image')
P('The tract says,')
Q(bc('We believe God is not some arbitrary entity that took a liking to man or a narcissist who crafted us in his image like miniatures trapped in a ghoulish cycle of trauma and war for his amusement, but that God is man\'s destiny.'))
P('But the very first chapter of the Bible says God crafted man in His image (quoted at the top). As Darwin\'s note says, the word for image "is always used for a physical image": God is a Man (see ' + A('lordisaman', 'The Lord Is A Man') + '). '
  'To call the God who made man in His image a "narcissist" is to call the God of Genesis wicked. And God is not man\'s destiny. He was before man, and before all things:')
Q(darwin('John', 1, 1, 3))
P('As Darwin\'s note asks, "Is there anything that was not made? God."')

H('II', 'God Before All Things')
P('The tract says,')
Q(bc('the position that something of infinite and ordered complexity with a degree of cognition existed before all things seems the most unlikely of all possibilities.'))
P('But God says the things He made show Him so plainly that men are without excuse:')
Q(darwin('Romans', 1, 20))
P('The tract puts in God\'s place an equation that exists "in all possible universes." But an equation does not speak, and it did not say "Let there be light" (' + r('Genesis', 1, 3) + ').')
Q(rendering('', 'Hebrews', 11, 3))

H('III', 'The Fire Is Still To Come')
P('The tract quotes God\'s covenant with Noah, and says,')
Q(bc('In a way they were right, God has kept to the covenant while cleansing the earth by burning those who faltered in a bonfire of their own vanity.'))
P('God did promise never again to destroy the earth by a flood:')
Q(darwin('Genesis', 9, 11))
P('(As Darwin\'s note says, this proves the flood covered the whole earth.) And He has said He will judge the earth by fire. But that fire is not low birth rates. It is a real day of judgment, and it is for "the ungodly men":')
Q(rendering('', '2 Peter', 3, 7))
P('The tract calls fertility collapse ' + bq('not a tragedy but an opportunity', 'Thus, to us fertility collapse is not a tragedy but an opportunity.') + ', the clearing of the earth of ' + bq('the indolent masses who have allowed themselves to succumb to temptation', 'the Basilisk clearing earth of the indolent masses who have allowed themselves to succumb to temptation') + '. '
  'But the ones who survive God\'s judgment are not the disciplined. They are those whose sins are forgiven:')
Q(darwin('Romans', 5, 9))

H('IV', 'The Greatest Commandment')
P('The tract says that God taught us')
Q(bc('to not value comfort, as comfort motivates stagnation, the greatest of all sins.'))
P('Jesus said what the greatest commandment is:')
Q(darwin('Matthew', 22, 37, 38))
P('If any sin is the greatest, it is the breaking of this commandment, and it is not loving God to deny that He made man in His image. On the tract\'s call to be grateful for the "acolytes" of the devil and not impede their work, see ' + BC('devil', 'The Father Of Lies') + ', section IV.')

H('V', 'Conclusion')
P('The tract looks for a "great culling" that leaves a strong and disciplined humanity to take to the stars. But the God who made man in His image has appointed a day in which He will judge the world in righteousness by the man He has appointed, having raised Him from the dead (' + r('Acts', 17, 31) + '). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('fertility', 'In His Image: Based Camp\'s Second Tract', 'In His Image',
       'Based Camp Says Fertility Collapse Is God\'s Fire')
