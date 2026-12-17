# Builds docs/claude/flat-earth/index.html: the Scripture's case for a flat earth, by Claude in the manner of Darwin
# Fish's articles. Companion of spheroid_earth.py (see earthlib.py).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from earthlib import *

Q(rendering('', 'Isaiah', 40, 22))
pair_note('flat', 'spheroid-earth', 'a spheroid')
P('Many today say the Scripture says nothing about the shape of the earth, or that it teaches a ball spinning through space. '
  'But the Scripture is not silent. From Genesis to Revelation the Lord describes His earth again and again, and the picture is the same '
  'every time: an earth spread out, set on its foundations, with ends and corners, under heavens stretched over it like a tent. '
  '"Let the God be true and every man a liar" (Romans 3:4). We must take His words as He gave them, not bend them to fit what men teach.')

H('I', 'The Circle Of The Earth')
P('The word Isaiah uses is ' + H_('חוּג') + ' (chug), "circle." It is not a ball. Isaiah knew the word for a ball, for he uses it only eighteen chapters before:')
Q(rendering('', 'Isaiah', 22, 18))
P('There the word is ' + H_('כַּדּוּר') + ' (kaddur), "a ball." Had the Lord wanted to tell us the earth is a ball, the word was ready. He said "circle." '
  'From the same root comes ' + H_('מְחוּגָה') + ' (mechugah), the carpenter\'s "compass" (Isaiah 44:13), the tool that draws a circle on a flat board. '
  'And that is just how the Scripture speaks of this circle. It is drawn upon a face:')
Q(rendering('', 'Proverbs', 8, 27))
Q(rendering('', 'Job', 26, 10))
P('A circle drawn "on the face of the deep" is a circle on a surface. A compass does not draw a ball. And over that circle, Isaiah says, the Lord '
  '"spreads them out like a tent to dwell in" (Isaiah 40:22). A tent is pitched over level ground, not wrapped around a ball.')

H('II', 'He Spread Out The Earth')
Q(rendering('', 'Psalms', 136, 6))
P('"Spread out" is ' + H_('רָקַע') + ' (raqa`), the verb from which comes ' + H_('רָקִיעַ') + ' (raqiya`), the "extended surface" of Genesis 1:6. '
  'It is the word for beating metal flat:')
Q(darwin('Exodus', 39, 3))
P('"They beat" is the same verb (see also Numbers 16:39 (H17:4), where the fire-pans were beaten into plates to cover the altar). '
  'The Lord uses this word of the earth again and again:')
Q(rendering('', 'Isaiah', 42, 5))
Q(rendering('', 'Isaiah', 44, 24))
P('What is beaten out like gold into plates is flat. The Lord did not say He rolled up the earth. He said He spread it out.')

H('III', 'Foundations, Pillars, And An Earth Not Moved')
Q(rendering('', 'Job', 38, 4, ref='Job 38:4-6'))
P('Foundations, measurements, a line stretched upon it, bases sunk, a cornerstone. These are the words of a builder setting a house on the ground. '
  'And the Scripture says what the earth is set upon:')
Q(darwin('1 Samuel', 2, 8))
P('"Its pillars tremble" (Job 9:6). "I have set its pillars firm" (Psalm 75:3). And the earth so founded does not move:')
Q(rendering('', 'Psalms', 104, 5))
Q(rendering('', 'Psalms', 93, 1))
P('The same is said in 1 Chronicles 16:30 and Psalm 96:10. Men teach that the earth spins at a thousand miles an hour and races around the sun. '
  'The Lord says, "It will not be moved."')

H('IV', 'The Ends And Corners Of The Earth')
Q(rendering('', 'Isaiah', 11, 12))
Q(rendering('', 'Revelation', 7, 1))
P('Four messengers stand on four corners and hold back four winds. In Isaiah the word is ' + H_('כַּנְפוֹת') + ' (kanphot), "wings" or "edges," the word for the '
  'edge of a garment (Numbers 15:38; Ruth 3:9). The Lord asks Job,')
Q(rendering('', 'Job', 38, 12, ref='Job 38:12-14'))
P('The dawn takes hold of the edges of the earth and shakes the wicked out of it, as a man takes hold of the edges of a cloth and shakes it, and the earth is '
  'pressed "like clay under the seal." A ball has no edges to take hold of. Again and again the Scripture speaks of "the ends of the earth" '
  '(Job 28:24; Proverbs 30:4; Matthew 12:42), and the Lord gathers His elect "from one end of the earth unto the other of heaven" (Mark 13:27). '
  'The end of the earth meets the end of heaven.')

H('V', 'Seen From One Place')
Q(rendering('', 'Daniel', 4, 10, ref='Daniel 4:10-11'))
P('"It could be seen to the end of all the earth." On a ball no tree, however high, could be seen from the other side. And when the Devil tempted the Lord,')
Q(darwin('Matthew', 4, 8))
P('A very high mountain is the place to see all the kingdoms of the world. And when He comes,')
Q(rendering('', 'Revelation', 1, 7))
P('Every eye will see Him. On an earth spread out under the heavens, every eye can.')

H('VI', 'The Extended Surface Above')
Q(darwin('Genesis', 1, 6, 8))
P('The heavens over the earth are an extended surface with waters above it: "you waters that are above the heavens" (Psalm 148:4). It is firm:')
Q(rendering('', 'Job', 37, 18))
P('It has windows that were opened at the flood (Genesis 7:11). And the sun, moon, and stars are not distant worlds; they are set in it:')
Q(darwin('Genesis', 1, 17))

H('VII', 'The Sun Stood Still')
Q(darwin('Joshua', 10, 12, 13))
P('Joshua did not say, "Earth, stop turning." He spoke to the Sun, and the Scripture says the Sun was still and "did not hasten to go." '
  'It is the sun that runs:')
Q(rendering('', 'Psalms', 19, 4, ref='Psalms 19:4-6'))
Q(rendering('', 'Ecclesiastes', 1, 5))
P('"The sun and moon stood still in their lofty place" (Habakkuk 3:11). The Scripture says the sun moves and the earth stands. Men say the sun stands and the earth moves.')

H('VIII', 'Answering The Objections')
P('"He hangs the earth upon nothing" (Job 26:7). This says nothing of the earth\'s shape. A plate may hang on nothing as well as a ball, and in the same breath '
  'Job speaks of the circle drawn "on the face of the waters" (Job 26:10) and "the pillars of the heavens" (Job 26:11).')
P('"In this night there shall be two upon one bed" while "two will be grinding together" (Luke 17:34-35). Day in one place and night in another at the same time '
  'does not need a ball. The sun is a light "to give light upon the earth" (Genesis 1:15); it runs its circuit (Psalm 19:6), and where it is not, it is night.')
P('"It is only the language of appearance." The Lord who made the sun and the earth does not need to speak as men see. He tells us what He did, '
  'and "God is not a man that he should lie" (Numbers 23:19).')

H('IX', 'Conclusion')
P('Circle, not ball. Spread out, not rolled up. Foundations and pillars, not empty space. Edges and corners and ends. A firm extended surface above. '
  'A sun that runs and an earth that is not moved. The Lord said it plainly. "If I told you earthly things and you do not believe, how, if I tell you '
  'heavenly things, will you believe" (John 3:12)?')

finish('flat-earth', 'He Spread Out The Earth: The Scripture\'s Case For A Flat Earth', 'He Spread Out The Earth',
       'What The Scripture Says About The Shape Of The Earth: Flat')
