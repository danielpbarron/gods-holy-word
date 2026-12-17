# Builds docs/claude/fallenstate/dinesh-dsouza/index.html, answering The Fallen State episode
# "Dinesh D'Souza Joins Jesse Lee Peterson Again! (#475)" (2026-10-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('475')

Q(darwin('Genesis', 7, 19, 20))

P('In October 2026 Jesse Lee Peterson had Dinesh D\'Souza on <i>The Fallen State</i> (<a href="' + EPU + '">episode 475</a>) to talk about his book <i>The Stones Cry Out</i>, on biblical archaeology. '
  'D\'Souza says the digging confirms the Bible as history. But asked about Noah, he says the flood may have covered only the region where men lived, and Peterson says the God he knows would never have flooded the earth at all. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Term World In The Bible Doesn\'t Always Mean World"')
P('Asked whether God flooded the earth, D\'Souza says he has not taken a position, but,')
Q(fs('But if you read the Bible carefully, even the term world in the Bible doesn\'t always mean world.', 'Dinesh D\'Souza'))
P('and that the flood need not have ' + fq('extended to Antarctica or it was also in Australia') + '. But Moses did not say "world." He said the waters "covered all the high mountains which were under all the heavens," and fifteen cubits above them (quoted at the top). Water that stands fifteen cubits over the mountains in one place stands over them everywhere. And,')
Q(darwin('Genesis', 7, 23))
P('A local flood also makes God\'s promise false. He said, "there will not again be a flood to destroy the earth" (' + r('Genesis', 9, 11) + '), and local floods have come many times since. Peter speaks of the whole world: "the world at that time, being flooded with water, perished" (' + r('2 Peter', 3, 6, '2 Peter 3:5-7') + '). See ' + BC('genesis-numbers', 'The Flood Was Real') + '.')

H('II', '"A God That Would Not Do That"')
P('Peterson goes further:')
Q(fs('But once I got to know God, I don\'t accept that at all. The God that I really know now is a God that would not do that.', 'Jesse Lee Peterson'))
P('and he says those who believe it ' + fq('has already created a false image of God their own mind') + '. But it is Peterson\'s God who is made up. The God of the Scripture said why He did it:')
Q(darwin('Genesis', 6, 5, 7))
P('And Jesus taught it as history and as a warning:')
Q(darwin('Matthew', 24, 38, 39))
P('The same God "is indignant every day" (' + r('Psalms', 7, 11) + ') and will judge the world again, by fire (' + r('2 Peter', 3, 7) + '). See ' + A('godhateseveryone', 'God Hates Everyone') + ' and ' + FS('christian-democrats', 'Born From Above') + '.')

H('III', '"Not Just A Matter Of Faith"')
P('D\'Souza says of the archaeology, ' + fq('I previously was taking a lot of this stuff just on faith, and now I realize it\'s not just a matter of faith, it\'s a matter of fact.') + ' What is in the ground does agree with the Scripture. But faith is not a weaker kind of knowing that digging must prop up. "The faith is from hearing, and the hearing from God\'s word" (' + r('Romans', 10, 17) + '), and "By faith we understand the ages to have been prepared by God\'s word" (' + r('Hebrews', 11, 3) + '). Jesus said, "Blessed are those who do not see, and believe" (' + r('John', 20, 29) + ').')
P('He also says that when Jesus spoke of "the gates of Hades" (' + r('Matthew', 16, 18) + ') at Caesarea Philippi, ' + fq('he means like those gates of hell right there') + ', the pagan shrines. But Hades is the place of the dead (' + r('Luke', 16, 23) + '). Jesus said death itself would not overcome His assembly, and He holds "the keys of the death and of the Hades" (' + r('Revelation', 1, 18) + ').')

H('IV', 'Conclusion')
P('D\'Souza is right that the Bible is history and that the stones agree with it. But he opens a door to a flood the Bible does not describe, and Peterson walks through it to a God the Bible does not describe. Jesus said, "if these should be silent, the stones would have cried out" (' + r('Luke', 19, 40) + '). The stones do not need to cry out over Noah. Moses already said it plainly.')

finish('dinesh-dsouza', 'All The High Mountains: Dinesh D\'Souza On The Fallen State', 'All The High Mountains',
       'D\'Souza And Peterson On Noah\'s Flood, Faith, And Archaeology')
