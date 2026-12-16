# Builds docs/claude/basedcamp/generation/index.html, answering the Based Camp episode
# on "this generation" (Mark 13 / Matthew 24) and C.S. Lewis's "most embarrassing verse" (2026-09-23).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('cs-lewis-most-embarrassing-verse')

Q(rendering('', '2 Peter', 3, 3, ref='2 Peter 3:3-4'))

P('In September 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> on <a href="' + EPU + '">the verse C.S. Lewis called "the most embarrassing verse in the Bible"</a>: "this generation will by no means pass away until all these things happen." '
  'Lewis said Jesus was wrong. The Collinses say He was right, but only because everything He foretold was fulfilled in the destruction of the temple in 70 AD, and the rest is to be read as allegory. '
  'Both are contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', '"And He Was Wrong"')
P('Malcolm Collins reads Lewis:')
Q(bc('This generation shall not pass till all these things are done, and he was wrong. He clearly knew no more about the end of the world than anyone else.', 'Malcolm Collins (reading C.S. Lewis)'))
P('If Jesus foretold something that did not happen, He is a false prophet, by God\'s own test:')
Q(darwin('Deuteronomy', 18, 22))
P('But He was not wrong. Read what He said and to whom He said it:')
Q(darwin('Matthew', 24, 32, 35))
P('As Darwin\'s note on "this generation" says, the context is "you [who] see all these things." The generation that sees the abomination of desolation and the great tribulation that follows it will not pass away until all these things happen. '
  'Lewis took the words out of their context, and so do the Collinses.')

H('II', 'All These Things Did Not Happen In 70 AD')
P('Malcolm Collins says,')
Q(bc('Now everything you just heard appears to me to be clearly and in no uncertain terms be talking about real events that are going to happen to the generation that exists during Jesus’ time.', 'Malcolm Collins'))
P('Jesus did foretell the fall of the temple (' + r('Matthew', 24, 2) + '). But "all these things" include a tribulation unlike any before it or after it:')
Q(darwin('Matthew', 24, 21, 22))
P('and after that tribulation, signs in the heavens and the coming of the son of man, seen by all the tribes of the earth:')
Q(darwin('Matthew', 24, 29, 31))
P('To make 70 AD fit, Malcolm Collins has to say of the sun and moon and stars, ' + bq('It doesn’t need to be literal', 'Now note here, this is an apocalyptic prophecy. It doesn’t need to be literal.') + ', and of the coming of the son of man in the clouds, that it means what happens ' + bq('shortly after when the son of man goes into heaven', 'They are going to happen around or shortly after when the son of man goes into heaven.') + ', when ' + bq('he is going to gather up all of the people into this new, basically, religious system') + '. '
  'But the messengers told the apostles how He would come back, as they watched Him go:')
Q(darwin('Acts', 1, 9, 11))
P('He went up bodily into a cloud, before their eyes, and He will come "in the same way." That did not happen in 70 AD. Jesus also told the high priest that he would see it:')
Q(darwin('Matthew', 26, 64))
P('Here Jesus took Daniel\'s "one like a son of man" coming "with the clouds of the heavens" (' + r('Daniel', 7, 13, 'Daniel 7:13') + ') to Himself. Malcolm Collins says of Daniel 7, ' + bq('each time, the figure is the people', 'And then Daniel seven interprets itself three times, and each time, the figure is the people.') + '. The saints do receive the kingdom (' + r('Daniel', 7, 27) + '), but the son of man who receives it from the Ancient of Days is Jesus, as He said when the chief priest adjured Him by the living God (' + r('Matthew', 26, 63) + ').')

H('III', '"Neither The Son"')
P('The episode says the words "nor the son" were so embarrassing that scribes tried to erase them:')
Q(bc('Now you the line that they everybody erases from this is neither the son because that causes a lot of problems for traditional Christianity.', 'Malcolm Collins'))
P('Nothing was hidden. The words stand in Mark:')
Q(darwin('Mark', 13, 30, 32))
P('Jesus said plainly that He, the son, did not know the day or the hour, and that the father did. This is no problem. It is one of the distinctions between the father and the son (see ' + A('lordisaman', 'The Lord Is A Man') + ', which cites Mark 13:32), and the apostles were told the same thing after His resurrection:')
Q(darwin('Acts', 1, 6, 7))
P('Lewis thought a man who did not know the day could not be trusted about the generation. But not knowing the day is not being wrong. Jesus never set a date. He said the opposite: "concerning that day or hour, no one knows."')

H('IV', 'What Mark Has')
P('Malcolm Collins says of the Gospel of Mark,')
Q(bc('It doesn’t have Jesus coming back after death. it only has an empty tomb. it doesn’t have a a virgin Mary birth.', 'Malcolm Collins'))
P('and later that it ' + bq('basically ends mid sentence', 'Mark, for people who aren’t aware, there’s been some translations that try to fix this, but it basically ends mid sentence.') + '. But Mark goes on after the empty tomb:')
Q(darwin('Mark', 16, 9))
P('He appeared to two of them walking into the country (' + r('Mark', 16, 12) + '), and then to the eleven, whom He rebuked for not believing those who had seen Him risen (' + r('Mark', 16, 14) + '):')
Q(darwin('Mark', 16, 19))
P('Mark opens, "The beginning of the good news of Joshua Christ, son of God" (' + r('Mark', 1, 1) + '). That Mark does not tell of His birth does not deny it. Matthew and Luke tell it (' + r('Matthew', 1, 23) + '; ' + r('Luke', 1, 34, 'Luke 1:34-35') + '), and "every writing is God-breathed" (' + r('2 Timothy', 3, 16) + ').')

H('V', 'The Heavens And The Earth Will Pass Away')
P('Malcolm Collins says of "The heavens and the earth will pass away,"')
Q(bc('it sounds more like he’s saying, for you, heaven and earth will pass away.', 'Malcolm Collins'))
P('But Peter, answering the very scoffers who ask "where is the promise of his coming?" (quoted at the top), says the heavens and the earth will truly pass away on the day of the Lord:')
Q(rendering('', '2 Peter', 3, 10))
Q(rendering('', '2 Peter', 3, 13))
Q(rendering('', 'Revelation', 21, 1))

H('VI', 'Conclusion')
P('C.S. Lewis said Jesus was wrong. The Collinses say He was right only because His words about His coming are allegory. Both make His plain words say something else. '
  'Peter foretold exactly this: scoffers in the last days, saying "Where is the promise of his coming?" The answer he gave is the answer still:')
Q(rendering('', '2 Peter', 3, 9))
P('The son of man will come on the clouds of the heavens, and every eye will see Him (' + r('Revelation', 1, 7) + '). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('generation', 'This Generation: Based Camp on the Most Embarrassing Verse', 'This Generation',
       'Based Camp Says Jesus\' Coming Was Fulfilled In 70 AD')
