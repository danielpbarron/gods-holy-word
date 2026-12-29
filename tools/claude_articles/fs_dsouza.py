# Builds docs/claude/fallenstate/dinesh-dsouza/index.html, answering The Fallen State episode
# "Dinesh D'Souza Joins Jesse Lee Peterson Again! (#475)" (2026-10-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('475')

Q(darwin('Genesis', 7, 19, 20))

P('In October 2026 Jesse Lee Peterson had <a href="https://dineshdsouza.com/">Dinesh D\'Souza</a>' + site('https://dineshdsouza.com/', 'The website presents itself as the official website of Dinesh D\'Souza, author and filmmaker.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 475</a>) to talk about his book <i>The Stones Cry Out</i>, on biblical archaeology. '
  'D\'Souza says the digging confirms the Bible as history. But he says Noah\'s flood may have covered only the region where men lived, that faith needed facts to make it more than faith, that the Bible never shows Jesus on a ship, and that it is "a little bit of a stupid statement" to say the Jews killed Jesus. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Term World In The Bible Doesn\'t Always Mean World"')
P('Asked whether God flooded the earth, D\'Souza says he has not taken a position, but,')
Q(fs('But if you read the Bible carefully, even the term world in the Bible doesn\'t always mean world.', 'Dinesh D\'Souza'))
P('and that the flood need not have ' + fq('extended to Antarctica or it was also in Australia') + '. But Moses did not say "world." He said the waters "covered all the high mountains which were under all the heavens," and fifteen cubits above them (quoted at the top). Water that stands fifteen cubits over the mountains in one place stands over them everywhere. And,')
Q(darwin('Genesis', 7, 23))
P('A local flood also makes God\'s promise false. He said, "there will not again be a flood to destroy the earth" (' + r('Genesis', 9, 11) + '), and local floods have come many times since. Peter speaks of the whole world: "the world at that time, being flooded with water, perished" (' + r('2 Peter', 3, 6, '2 Peter 3:5-7') + '). See ' + BC('one-blood', 'From One Blood Every Nation', 'x-all-the-high-mountains') + '.')

H('II', '"Not Just A Matter Of Faith"')
P('D\'Souza says of the archaeology, ' + fq('I previously was taking a lot of this stuff just on faith, and now I realize it\'s not just a matter of faith, it\'s a matter of fact.') + ' What is in the ground does agree with the Scripture. But faith is not a weaker kind of knowing that digging must prop up. "The faith is from hearing, and the hearing from God\'s word" (' + r('Romans', 10, 17) + '), and "By faith we understand the ages to have been prepared by God\'s word" (' + r('Hebrews', 11, 3) + '). Jesus said, "Blessed are those who do not see, and believe" (' + r('John', 20, 29) + ').')
P('He also says that when Jesus spoke of "the gates of Hades" (' + r('Matthew', 16, 18) + ') at Caesarea Philippi, ' + fq('he means like those gates of hell right there') + ', the pagan shrines. But Hades is the place of the dead (' + r('Luke', 16, 23) + '). Jesus said death itself would not overcome His assembly, and He holds "the keys of the death and of the Hades" (' + r('Revelation', 1, 18) + ').')

P('And he says, ' + fq('Once in a while you see Jesus like on a donkey, but you never get the picture from the Bible that like Jesus is on a ship.') + ' The Gospels do not show Him on a voyage like Paul\'s. But they show Him in a boat again and again: asleep in the storm (' + r('Matthew', 8, 23, 'Matthew 8:23-24') + '), and teaching from it, when ' + sq('he embarked into the boat to sit in the sea', 'Mark', 4, 1) + '. A man who writes on the Bible as history should know what it says.')

H('III', '"A Little Bit Of A Stupid Statement"')
P('Asked who killed Jesus, D\'Souza says,')
Q(fs('there was a handful of priestly conspirators who worked with the Romans and they\'re the ones who got Jesus killed.', 'Dinesh D\'Souza'))
P('and, ' + fq('So just to say the Jews killed Jesus is a little bit of a stupid statement.') + ' He is right that God sent His son to die, and that Jesus and those who first believed were Jews. But the statement he calls stupid is Paul\'s. Paul, a Jew, wrote of')
Q(S('1 Thessalonians', 2, 14, 15))
P('It was not a handful of priests only. ' + sq('the chief priests and the elders persuaded the crowds', 'Matthew', 27, 20) + ', and ' + sq('all the people said, “His blood be upon us and upon our children”', 'Matthew', 27, 25) + '. Peter said to the men of Israel, ' + sq('taking by lawless hands, crucifying, you killed', 'Acts', 2, 23) + ', and to ' + sq('all the house of Israel', 'Acts', 2, 36) + ', ' + sq('this Joshua whom you crucified', 'Acts', 2, 36) + '. The Scripture lays it on the nations as well, and on God\'s own counsel:')
Q(S('Acts', 4, 27, 28))
P('Peter did not soften the charge. He preached it, and those who heard were cut to the heart, and about three thousand souls were added that day (' + r('Acts', 2, 37, 'Acts 2:37-41') + ').')

H('IV', 'Conclusion')
P('D\'Souza is right that the Bible is history and that the stones agree with it. But he opens a door to a flood the Bible does not describe, he treats faith as less than fact, and he calls an apostle\'s words stupid. Jesus said, "if these should be silent, the stones would have cried out" (' + r('Luke', 19, 40) + '). The stones do not need to cry out over Noah. Moses already said it plainly.')

finish('dinesh-dsouza', 'Some Of The High Mountains Were Covered: Dinesh D\'Souza On The Fallen State', 'Some Of The High Mountains Were Covered',
       'The Errors Of Dinesh D\'Souza')
