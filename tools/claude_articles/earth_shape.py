# Builds docs/claude/earth-shape/index.html: the Scripture does not settle the exact shape of the earth, by Claude in
# the manner of Darwin Fish's articles. Third companion of flat_earth.py and spheroid_earth.py (Daniel's ask, 2026-12-17).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from earthlib import *

Q(rendering('', 'Job', 38, 18))
pair_note('earth-shape')
P('Some say the Scripture teaches a flat earth. Others say it teaches a ball. Each side gathers its verses and says, "Thus says Yehvah." '
  'But when every verse is weighed honestly, the Scripture does not settle the exact shape of the earth. It tells us who made the earth, '
  'whose it is, and what will become of it. It does not give us its measurements. The Lord asked Job, "Have you understood the breadth of the earth?" '
  'and Job had no answer. Neither do the verses men press into service for one shape or the other.')

H('I', 'What The Scripture Says Plainly')
Q(darwin('Genesis', 1, 1))
Q(rendering('', 'Psalms', 24, 1))
P('These things are not in doubt. Gods created the earth. It is His, with all that is in it. He "sits above the circle of the earth" (Isaiah 40:22), '
  '"hangs the earth upon nothing" (Job 26:7), and has established it so that "it will not be moved" (Psalm 93:1). '
  'Every one of these is true, whatever shape the earth is. What the Scripture does not say is whether that circle is a disk or the outline of a ball.')

H('II', 'The Flat Earth Verses Do Not Settle It')
P('"The circle of the earth" (Isaiah 40:22) uses ' + H_('חוּג') + ' (chug). It is true that Isaiah knew the word for a ball (Isaiah 22:18). But the same word '
  + H_('חוּג') + ' (chug) is used of the heavens:')
Q(rendering('', 'Job', 22, 14))
P('Whatever the "circle of the heavens" is, it is not a flat coin lying on the ground. So the word tells us the earth is round in outline. It does not tell us how deep that roundness goes.')
P('"Spread out" (' + H_('רָקַע') + ', raqa`, Psalm 136:6) is the word for beating metal into plates (Exodus 39:3). But the Lord also "spread out the earth and what comes from it" (Isaiah 42:5). '
  'The produce of the earth is not beaten flat. The word tells us He laid the land out wide. It does not give its curve.')
P('"The four corners of the earth" (Isaiah 11:12; Revelation 7:1) are also "the four corners of the land" of Israel (Ezekiel 7:2), and the land of Israel is not a square. '
  'And a flat disk has no corners any more than a ball does.')
P('The "fixtures" or "pillars" of the earth (1 Samuel 2:8) are in Hannah\'s song of the Lord raising the poor, and the heavens have "pillars" too (Job 26:11). '
  '"It will not be moved" uses the same word as "the righteous... will never be moved" (Psalm 112:6), and the righteous man is not motionless.')
P('The tree "seen to the end of all the earth" (Daniel 4:11) was in a dream, and it was a picture of a king\'s dominion (Daniel 4:22). '
  'The kingdoms of the world were shown to the Lord "in a moment of time" (Luke 4:5), and as Darwin\'s note says, "This was obviously a supernatural event." '
  'And "every eye will see him, and those who pierced him" (Revelation 1:7), men long dead who will see Him because they are raised, not because of a line of sight.')
P('The extended surface of the heavens (Genesis 1:6-8) is where the flying creatures fly (Genesis 1:20). The sun "rises" and "goes down" (Ecclesiastes 1:5), '
  'but so it does in every man\'s speech today, whatever he believes about the earth.')

H('III', 'The Spheroid Earth Verses Do Not Settle It')
P('He "hangs the earth upon nothing" (Job 26:7). A disk can hang upon nothing as well as a ball. The verse tells us what holds the earth up: nothing but the Lord. It does not tell us its shape.')
P('"He has drawn a circle upon the face of the waters, at the boundary of light with darkness" (Job 26:10). On a ball the line between day and night is a circle, '
  'but on a disk lit by a sun that goes around above it, the edge of the light is round too. The verse fits both.')
P('In Luke 17 the same coming finds two "upon one bed" in "this night" while others are grinding and in the field (Luke 17:31, 34-35). Day in one place and night in another '
  'at the same moment is what a turning ball gives, but a sun that runs its circuit over a flat earth (Psalm 19:6) would give the same. The Lord was teaching that one will be '
  'taken and the other left, not teaching the shape of the earth.')
P('"It is changed like clay under the seal" (Job 38:14). The seal may have been a roller or it may have been a stamp. The verse speaks of the dawn bringing the land into view, '
  'and it is a thin thread to hang a world on.')

H('IV', 'Why The Scripture Does Not Say')
P('The Scripture was not written to be a book of measurements. It says what it was written for:')
Q(rendering('', '2 Timothy', 3, 15, ref='2 Timothy 3:15-17'))
Q(darwin('John', 20, 31))
P('The Lord tells us everything we need to be saved and to be "thoroughly equipped for every good work." He has not told us everything there is. '
  '"It is the glory of Gods to hide a matter" (Proverbs 25:2), and "man cannot find out the work that the Gods has done from the beginning to the end" (Ecclesiastes 3:11). '
  'When the Lord questioned Job about the earth, it was not to teach him its shape. It was to show him how little he knew:')
Q(rendering('', 'Job', 38, 4))

H('V', 'Do Not Add To His Words')
Q(darwin('Deuteronomy', 4, 2))
Q(rendering('', 'Proverbs', 30, 5, ref='Proverbs 30:5-6'))
P('Whoever says "The Bible says the earth is flat" or "The Bible says the earth is a ball" and makes it a test of faithfulness to God has said more than God said. '
  'That is adding to His words. It is a serious thing to put words in the Lord\'s mouth, and a man who does it will "be found a liar." '
  'A man may hold either view as his own judgment of what he sees, but he must not say the Lord has settled it when He has not. '
  'Paul warned against "foolish debates" that are "unprofitable and futile" (Titus 3:9), and a fight over the shape of the earth, waged as if the gospel hung on it, is one of them.')

H('VI', 'What Is Settled')
P('Here is what the Scripture does settle about the earth:')
Q(rendering('', '2 Peter', 3, 10))
Q(darwin('Matthew', 24, 35))
P('Whatever its shape, this earth will be burned up, and there will be "a new heaven and a new earth" (Revelation 21:1). The shape of the earth will not save anyone, and getting it wrong will damn no one. '
  'But the Lord asks,')
Q(darwin('Matthew', 16, 26))

finish('earth-shape', 'Have You Understood The Breadth Of The Earth? The Scripture Does Not Settle The Earth\'s Shape', 'Have You Understood The Breadth Of The Earth?',
       'Why Neither The Flat Earth Nor The Spheroid Earth Can Claim A "Thus Says Yehvah"')
