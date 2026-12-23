# Builds docs/claude/spheroid-earth/index.html: the passages that agree with a spheroid earth, by Claude in the manner of
# Darwin Fish's articles. Companion of flat_earth.py and earth_shape.py (see earthlib.py).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from earthlib import *

Q(rendering('', 'Job', 26, 7))
pair_note('spheroid-earth')
P('The earth is a spheroid, a ball slightly wider around its middle. The Scripture does not set out to teach that, but it agrees with it. '
  'These are the passages that agree with it best. The verses men use for a flat earth are answered in '
  '<a href="../flat-earth/">The Scripture Does Not Teach A Flat Earth</a>.')

H('I', 'He Hangs The Earth Upon Nothing')
P('Job does not say the earth stands on pillars that stand on something else. He says the Lord "hangs the earth upon nothing." There is nothing under it. '
  'So when the Scripture speaks of the earth\'s pillars and foundations, it does not mean posts sunk in some deeper ground. '
  'The earth hangs in the heavens as the Lord set it, held by nothing but His word, "carrying all things by the word of his power" (Hebrews 1:3). '
  'The verse does not name the earth\'s shape, but it describes the earth as it is.')

H('II', 'The Circle Of The Earth')
Q(rendering('', 'Isaiah', 40, 22))
P('The word is ' + H_('חוּג') + ' (chug). Some say it can only mean a flat circle like a coin. But the Scripture uses the same word for the heavens:')
Q(rendering('', 'Job', 22, 14))
P('The heavens are not a flat coin lying on the ground. They arch over the whole earth. So ' + H_('חוּג') + ' (chug) is a round sweep, a circuit, '
  'whatever its depth. And notice where the Lord is: He "sits upon" the circle of the earth. A round world is a circle from every side it is seen. '
  'The word fits a ball, though it does not prove one.')
P('Job speaks of a circle too:')
Q(rendering('', 'Job', 26, 10))
P('On a round world, the line between the half in day and the half in night is a circle. Job\'s words agree with that, though he may be speaking of the horizon, where the light meets the sea.')

H('III', 'Day And Night At The Same Moment')
P('The Lord says of the day He comes,')
Q(darwin('Luke', 17, 30, 31))
P('And in the very same coming,')
Q(darwin('Luke', 17, 34, 35))
P('The same coming is "that day" for the man on the housetop and the one in the field, and "this night" for the two upon one bed. '
  'And it is not slow: "just as the lightening comes out from the east and shines unto the west, so shall the coming of the son of the man be" (Matthew 24:27). '
  'Day for some and night for others at the same moment is how it is on a round world turning under the sun. '
  'The Lord was not teaching the shape of the earth here, but what He said agrees with it.')

H('IV', 'The Dawn Upon The Earth')
Q(rendering('', 'Job', 38, 12, ref='Job 38:12-14'))
P('The dawn takes hold of the earth, and the land takes shape in its light "like clay under the seal." On the round earth the dawn is always moving over some land, and this happens there anew. '
  'But some press the seal further, and say it was a cylinder rolled upon the clay, so that the verse shows the earth turning. The verse does not say that. '
  'It is a likeness of what the light does, and it should not be used to prove the shape of the earth.')

H('V', 'Conclusion')
P('The Lord "hangs the earth upon nothing," and His coming finds some in the day and some in the night. That agrees with the round earth He made. '
  'None of these passages was given to teach the shape of the earth, and we should not say that they prove it. But nothing in the Scripture is against what the Lord has made, '
  'for He made the one and spoke the other, and "every saying of God is refined" (Proverbs 30:5).')

finish('spheroid-earth', 'He Hangs The Earth Upon Nothing: The Earth Is A Spheroid, And The Scripture Agrees', 'He Hangs The Earth Upon Nothing',
       'The Earth Is A Spheroid, And The Scripture Agrees')
