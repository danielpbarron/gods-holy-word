# Builds docs/claude/flat-earth/index.html: an answer to the verses used for a flat earth, by Claude in the manner of Darwin
# Fish's articles. Companion of spheroid_earth.py and earth_shape.py (see earthlib.py).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from earthlib import *

Q(rendering('', 'Isaiah', 40, 22))
pair_note('flat-earth')
P('Some today say the Scripture teaches a flat earth. They have many verses, and those verses are true. But not one of them says that the earth is flat, and the earth is not flat. '
  'It is a spheroid, a ball slightly wider around its middle. Here are the verses they use, and why none of them teaches a flat earth.')

H('I', 'The Circle Of The Earth')
P('They say that Isaiah\'s "circle," ' + H_('חוּג') + ' (chug), is a flat disk. But the Scripture uses the same word for the heavens:')
Q(rendering('', 'Job', 22, 14))
P('The heavens are not a flat disk lying on the ground. They arch over the whole earth. So the word means something round, and it does not say flat.')
P('They answer that Isaiah had a word for a ball, ' + H_('כַּדּוּר') + ' (kaddur), and did not use it here (Isaiah 22:18). But that he did not say "ball" does not mean he said "flat."')
P('They point to the circle the Lord drew "upon the face of the deep" (Proverbs 8:27) and "upon the face of the waters" (Job 26:10), as a carpenter marks wood with a compass (Isaiah 44:13). '
  'But the sea has a face whether the earth is a disk or a ball. And in Isaiah the heavens are spread "like a tent to dwell in." '
  'That is a likeness of the heavens. It does not make the ground under them level.')

H('II', 'He Spread Out The Earth')
Q(rendering('', 'Psalms', 136, 6))
P('The verb is ' + H_('רָקַע') + ' (raqa`), used also of beating gold into plates (Exodus 39:3). So they say the earth was beaten flat. '
  'But He "spread out the earth and what comes from it" (Isaiah 42:5), and what comes from the earth is not beaten flat. He laid the land out wide, '
  'formed "to be inhabited" (Isaiah 45:18). A wide land may lie on a ball.')

H('III', 'Pillars, Foundations, And An Earth Not Moved')
P('Hannah sings of the "fixtures" of the earth, which others translate "pillars":')
Q(darwin('1 Samuel', 2, 8))
P('Her song is about the Lord raising the poor and bringing down the proud. Psalm 75 is the same:')
Q(rendering('', 'Psalms', 75, 2, ref='Psalms 75:2-3'))
P('When the Lord judges, the earth and all its inhabitants melt, and He holds it up. The heavens have pillars too, and they "tremble, and are astonished at his rebuke" '
  '(Job 26:11). This is the speech of a song, not of a builder\'s plan.')
P('The Lord does ask Job about the earth as a man asks about a building:')
Q(rendering('', 'Job', 38, 4, ref='Job 38:4-6'))
P('"Upon what were its bases sunk?" Job had already said it: upon nothing (Job 26:7). "He founded the earth upon its foundations" (Psalm 104:5) tells us that it stands firm because He made it so.')
P('"The world is established. It will not be moved" (Psalm 93:1). The word is ' + H_('מוֹט') + ' (mot), and it is used of the righteous man:')
Q(rendering('', 'Psalms', 16, 8))
Q(rendering('', 'Psalms', 112, 6))
P('The righteous man walks, works, and travels, and yet he "will not be moved." The word means he will not be shaken loose or overthrown. '
  'So with the world: it is established, and nothing will topple it until the Lord Himself does (Isaiah 24:20). It does not say that the earth never turns.')

H('IV', 'The Ends, Corners, And Edges Of The Earth')
P('Isaiah\'s "four corners of the earth" (Isaiah 11:12) are ' + H_('כַּנְפוֹת') + ' (kanphot), "wings" or "edges." Ezekiel says the same '
  'of the land of Israel:')
Q(rendering('', 'Ezekiel', 7, 2))
P('The land of Israel is not a square. "The four corners" are the four quarters, the four directions, and that is why the messengers of Revelation 7:1 hold '
  '"the four winds of the earth," just as the Lord gathers His elect "out of the four winds" (Matthew 24:31). And a flat disk has no corners either. '
  'If "four corners" must be taken as a builder\'s corners, it condemns the flat circle as much as the ball.')
P('They say that an earth with "ends" (Job 28:24; Proverbs 30:4) must be flat. But the Lord tells of someone who came from there:')
Q(darwin('Matthew', 12, 42))
P('She was queen of a country. She did not come from a rim. "The ends of the earth" are its far places, and the elect gathered "from one end of the earth '
  'unto the other of heaven" (Mark 13:27) are gathered from everywhere. The Lord also speaks of the edges of the earth to Job:')
Q(rendering('', 'Job', 38, 12, ref='Job 38:12-14'))
P('The dawn is pictured taking hold of the earth like a cloth and shaking the wicked out of it. In the light the land takes shape "like clay under the seal" and stands out '
  '"like a garment." These are likenesses. They do not make the earth a cloth, or flat clay.')

H('V', 'Seen From One Place')
P('The tree "seen to the end of all the earth" (Daniel 4:11) was in a dream, "the visions of my head upon my bed" (Daniel 4:10), and Daniel tells what it means:')
Q(rendering('', 'Daniel', 4, 20, ref='Daniel 4:20-22'))
P('The tree is the king, and its being seen to the end of the earth is his dominion reaching to the end of the earth. It is not a survey of the earth\'s shape.')
P('When the Devil showed the Lord all the kingdoms of the world from a very high mountain (Matthew 4:8), Luke tells how:')
Q(darwin('Luke', 4, 5))
P('All the kingdoms "in a moment of time." No mountain shows that by sight alone. As Darwin\'s own note says, it "was obviously a supernatural event."')
P('And "every eye will see him, and those who pierced him" (Revelation 1:7). Those who pierced Him have been dead for centuries. They will see Him because the Lord '
  'raises them, not because the earth is flat. His coming is seen by every eye by the power of God, like the lightning from east to west (Matthew 24:27).')

H('VI', 'The Extended Surface Above')
Q(darwin('Genesis', 1, 6, 8))
P('They make this a hard lid over a flat earth, with the lights fixed in it (Genesis 1:17), because Elihu speaks of the skies as "strong as a molten mirror" (Job 37:18). '
  'But the flying creatures fly "upon the face of the extended surface of the heavens" (Genesis 1:20), and Elihu is making a comparison. He has just spoken of "the balancings of the clouds" (Job 37:16). '
  'There are waters above the heavens, for the Scripture says so (Psalm 148:4). It does not say they rest on a lid. The "windows of the heavens" (Genesis 7:11) '
  'are what the Lord also opens to pour out a blessing (Malachi 3:10). None of this gives the shape of the earth beneath.')

H('VII', 'The Sun Rises And Stands Still')
P('"The sun rises, and the sun goes down" (Ecclesiastes 1:5). It has "its circuit" in the heavens (Psalm 19:6). When Joshua said, "Sun, in Gibeon be still," the sun was still (Joshua 10:12-13). '
  'They say this proves that the sun goes around an earth that never moves, since God does not lie (Numbers 23:19). He does not. But it is no lie to say the sun rises. '
  'Men who know the earth turns say it every day, because that is what the sun does as seen from where we stand. The Scripture speaks to men on the earth, and it is true as spoken.')
P('As for how the Lord held the sun still, Darwin\'s own note points to the sign of Hezekiah:')
Q(darwin('2 Kings', 20, 10, 11))
P('The shadow went back. The Scripture does not say how the Lord did it, and neither passage is a lesson on the earth\'s shape.')

H('VIII', 'Conclusion')
P('The corners, pillars, ends, and edges are the kind of speech the Scripture also uses of a land, of the heavens, and of a cloth. The tree was a dream, and the kingdoms were shown by a wonder. '
  'Not one of these verses says the earth is flat. "Do not add upon his words" (Proverbs 30:6). '
  'So let no one charge the Scripture with teaching a flat earth, whether to defend it or to mock it. "Every saying of God is refined" (Proverbs 30:5).')

finish('flat-earth', 'The Scripture Does Not Teach A Flat Earth: An Answer To The Flat Earth Verses', 'The Scripture Does Not Teach A Flat Earth',
       'An Answer To The Flat Earth Verses')
