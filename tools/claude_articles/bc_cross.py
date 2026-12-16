# Builds docs/claude/basedcamp/cross/index.html, answering the Based Camp episode
# "How Did A Torture Device Become The..." (2026-11-17), on the history of crucifixion imagery.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('how-did-a-torture-device-become-the')

Q(rendering('', '1 Corinthians', 1, 18))

P('In November 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> on <a href="' + EPU + '">how the cross became the symbol of Christianity</a>. Much of it is history of art: the mocking Alexamenos graffito, the late appearance of the crucifix, the trade in relics. '
  'They are right that images of Jesus and the bowing to relics are idolatry, as God forbade any carved image or likeness to bow down to (' + r('Exodus', 20, 4, 'Exodus 20:4-5') + '). '
  'But along the way they call the crucifixion the "low point" of Jesus\' life, they say the point of His coming was a reform of the Sabbath, and they say sin is only harm a man does to himself. '
  'These are contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'The Cross Is Not The Low Point')
P('Simone Collins says,')
Q(bc('Like, whenever I see a cross around someone’s neck, I’m like, why are we reliving the low point in this amazing, you know, life.', 'Simone Collins'))
P('and Malcolm Collins says of the crucifixion, ' + bq('it’s, like, sad that it happened', 'I mean, I understand that he did that, but, like, it’s, like, sad that it happened') + '. '
  'It is right not to wear the cross as an ornament or bow to it. But the death of Christ is not a low point to be passed over. It is the thing the apostles preached:')
Q(rendering('', '1 Corinthians', 1, 23, ref='1 Corinthians 1:23-24'))
Q(rendering('', '1 Corinthians', 2, 2))
Q(rendering('', 'Galatians', 6, 14))
P('Nor was it an accident God regretted. It was His plan from the beginning:')
Q(darwin('Acts', 2, 23))
Q(darwin('Acts', 4, 27, 28))
P('And it was a triumph, "having nailed it to the cross":')
Q(rendering('', 'Colossians', 2, 14, ref='Colossians 2:14-15'))

H('II', 'Jesus Came To Save Sinners')
P('Malcolm Collins says that the key point ' + bq('of the entire Jesus story', 'Is, like, the key point before we get further in this of the entire Jesus story') + ' is one line:')
Q(bc('the line, I think, that encapsulates the the purpose of Jesus in reforming Judaism is the Sabbath was made for man, not man for the Sabbath.', 'Malcolm Collins'))
P('But the angel named the purpose of Jesus before He was born:')
Q(darwin('Matthew', 1, 21))
Q(rendering('', '1 Timothy', 1, 15))
P('Jesus Himself, after He rose, explained that the Scripture said "the Christ" had "to suffer and enter into his glory":')
Q(darwin('Luke', 24, 25, 27))
P('He did not come mainly to reform the Sabbath. He came to die for sinners:')
Q(darwin('Romans', 5, 8, 9))
P('See ' + BC('abraham-isaac', 'Abraham Passed The Test') + ', section III.')

H('III', 'Sin Is Against God')
P('The episode says,')
Q(bc('All of the the core sins that are discussed in the bible, are there because they are bad things to do. They are sins against yourself. They are things that make your own life worse, and they are God just giving you advice.'))
P('Sin does harm the sinner. But that is not what makes it sin. Joseph refused Potiphar\'s wife because it was sin "against Gods":')
Q(darwin('Genesis', 39, 9))
P('And David, after his adultery and murder, said to God, "Against you, you only, I have sinned" (' + r('Psalm', 51, 4) + '). God does not give "advice." He gives commandments, and the wages of breaking them is death (' + r('Romans', 6, 23) + '). That is why the cross was necessary.')

H('IV', 'Conclusion')
P('The Collinses are uncomfortable with the cross, and they are right to be uncomfortable with crucifixes and relics. But "the word of the cross is foolishness to those who are perishing" (quoted at the top). '
  'To those who are saved it is the power of God. (On the beard, which the episode at first denied and then conceded, the prophet foretold, "my cheeks to those who plucked out the beard," ' + r('Isaiah', 50, 6) + '.) See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('cross', 'The Word Of The Cross: Based Camp on the Crucifixion', 'The Word Of The Cross',
       'Based Camp Calls The Cross The Low Point')
