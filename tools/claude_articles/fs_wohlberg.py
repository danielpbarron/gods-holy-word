# Builds docs/claude/fallenstate/steve-wohlberg/index.html, answering The Fallen State episode
# "Pastor Steve Wohlberg Joins Jesse! (#369)" (2024-08-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('369')

Q(S('Philippians', 1, 23))

P('In August 2024 Jesse Lee Peterson had the Seventh-day Adventist pastor <a href="https://www.whitehorsemedia.com/">Steve Wohlberg</a>' + site('https://www.whitehorsemedia.com/', 'The website is that of White Horse Media, a ministry in Priest River, Idaho, and names Steve Wohlberg as the one who leads it.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 369</a>). '
  'Peterson tells him that the Bible nowhere says Jesus is God and that Jesus has already returned, and Wohlberg answers both rightly, from John 1:1 and Titus 2:13. But Wohlberg is a minister of a church that Darwin Fish answers in ' + A('adventists', 'Seventh-Day Adventists') + ', and he brings its teaching with him: that the dead lie in their graves knowing nothing until the resurrection, and that the Sabbath commandment is what marks the true church. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"In Their Graves Waiting For The Resurrection"')
P('Wohlberg explains his video "Billy Graham Is Not In Heaven":')
Q(fs('And so I don\'t believe that when people die, their souls leave their bodies and float around and eventually go to heaven. I believe they\'re in their graves waiting for the resurrection', 'Steve Wohlberg'))
P('Asked whether his own father is in heaven or hell, he says, ' + fq('No, I don\'t. I believe he\'s in the grave waiting for the resurrection.') + ' This is the Seventh-day Adventist teaching that the dead are unconscious. But Jesus said,')
Q(darwin('Luke', 16, 22, 23))
P('Both had died, and both were awake. To the thief Jesus said, ' + sq('today with me you shall be in the paradise', 'Luke', 23, 43) + '. Paul desired to depart and be with Christ (quoted at the top), which would not be ' + sq('by much rather better', 'Philippians', 1, 23) + ' if it were to know nothing. To be away from the body is ' + sq('to be at home with the lord', '2 Corinthians', 5, 8) + '. And John saw "the souls of those who had been slaughtered," and they cried out to God (' + r('Revelation', 6, 9, 'Revelation 6:9-10') + '). The dead in Christ rise at the resurrection (' + r('1 Thessalonians', 4, 16, '1 Thessalonians 4:16-17') + '), but men who kill the body ' + sq('are not able to kill the soul', 'Matthew', 10, 28) + '. '
  'Billy Graham is not in heaven, but that is because he preached a false gospel, not because the dead are asleep. See <a href="../../atc/adventists/#v-unconscious-dead-lie">Seventh-Day Adventists, section V</a> and ' + A('graham', 'Billy Graham a blind leader and false teacher') + '.')

H('II', '"The Seventh Day Is The Sabbath"')
P('Wohlberg tells how he became an Adventist. He read a book on the Sabbath, and')
Q(fs('And it made sense to me because the Adventists believe in Jesus and they believe in the Ten Commandments. And the Fourth Commandment says, remember the Sabbath day to keep it holy.', 'Steve Wohlberg'))
P('So what set that church apart for him, among the Baptist church and the Calvary Chapel he had visited, was a day. But the Scripture forbids making a day the test:')
Q(S('Colossians', 2, 16, 17))
P(sq('one judges a day above a day, and one judges every day. Let each in his own mind be fully convinced', 'Romans', 14, 5) + '. The church he chose by that mark teaches that keeping Sunday will be the mark of the beast, forbids foods God made to be received, and holds the writings of Ellen White as inspired. See <a href="../../atc/adventists/#viii-false-mark">Seventh-Day Adventists, section VIII, "False Mark"</a>, <a href="../../atc/adventists/#vii-false-prophecy">section VII</a>, and ' + A('sabbath', 'The Sabbath') + '.')

H('III', '"I Accepted Jesus As My Savior"')
P('Wohlberg says, ' + fq('I was in the dormitory and that\'s where I accepted Jesus as my savior') + ', and that he got on his knees and said, ' + fq('Lord, if you\'ll have me') + '. Those who receive Christ are born ' + sq('not of blood, nor of the will of the flesh, nor of the will of man, but of God', 'John', 1, 12, 13) + '. The Father gives men to Him: ' + sq('All that the father gives me will come to me', 'John', 6, 37) + ', and ' + sq('No one is able to come to me unless the father who sent me drags him', 'John', 6, 44) + '. And the gospel he then went to, in the church he chose, is another gospel. See <a href="../../atc/adventists/#i-false-gospel-galatians-1-8-9">Seventh-Day Adventists, section I, "False Gospel"</a>.')

H('IV', 'Conclusion')
P('Wohlberg knows that Jesus is God and that He is coming again, and he says so to a man who denies both. But he denies that the souls of the dead are awake, and he chose his church by a day. Paul did not expect to know nothing. He expected "the departing and being with Christ."')

finish('steve-wohlberg', 'To Depart And Sleep: Pastor Steve Wohlberg On The Fallen State', 'To Depart And Sleep',
       'The False Teaching Of Steve Wohlberg')
