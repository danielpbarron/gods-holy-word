# Builds docs/claude/basedcamp/more-sins/index.html, answering the Based Camp episode
# "We Need More Sins..." (2026-06-10), which says biblical morality must be updated.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('we-need-more-sins-sins-rules-that')

Q(rendering('', 'Jude', 1, 3))

P('In June 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> proposing <a href="' + EPU + '">new sins</a> for the modern world (pointless busywork, virtue signaling, "moral absolutism," "corrupted mercy"). '
  'Some of what they warn against the Scripture does warn against, as they admit: Jesus did condemn giving to be seen by men (' + r('Matthew', 6, 1, 'Matthew 6:1-4') + '), and pride is sin. '
  'But the reason they give for needing new sins is that God\'s morality changes over time, that the New Testament softened the Old to hide its "brutality," and that "the Bible needs to be updated." That is contrary to the Scripture. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', '"The Bible Needs To Be Updated"')
P('Malcolm Collins says that if God gave His laws because they were ' + bq('iteratively better than the way things used to be done', 'if you take the stance that God said all of this because it was iteratively better than the way things used to be done before he laid those things out') + ', then')
Q(bc('More is expected of us or a more advanced understanding of morality is expected from us than what- Yeah ... was laid out in the New Testament', 'Malcolm Collins'))
P('and later, ' + bq('I’m just gonna say the Bible needs to be updated on this point', 'We’re gonna be talking about the Bible in a place where I’m just gonna say the Bible needs to be updated on this point.') + '. '
  'But the faith was "once for all delivered to the saints" (quoted at the top). It does not wait for an update. Whoever adds to it is under God\'s curse:')
Q(rendering('', 'Revelation', 22, 18, ref='Revelation 22:18-19'))
Q(rendering('', 'Galatians', 1, 8, ref='Galatians 1:8-9'))
P('The Scripture is not a draft that needs improving. It is perfect:')
Q(rendering('', 'Psalm', 19, 7, start='The law'))
Q(rendering('', '2 Timothy', 3, 16, ref='2 Timothy 3:16-17'))
P('"Complete, thoroughly equipped for every good work." There is no good work left that a man needs a new list of sins to find.')

H('II', 'The New Testament Did Not Hide The Old')
P('Simone Collins says, of Malcolm\'s view,')
Q(bc('you argue that the New Testament was made for a point- At which human civilization had become much more globalized already, and you had different cultures interacting more, and you needed to begin to mask the brutality of Christianity to appear to be symbiotic', 'Simone Collins'))
P('and Malcolm Collins answers, "Exactly." But God does not change:')
Q(rendering('', 'Malachi', 3, 6))
Q(rendering('', 'Hebrews', 13, 8))
P('Jesus did not come to soften the law, but said,')
Q(darwin('Matthew', 5, 17, 18))
P('And the New Testament hides nothing of God\'s wrath. It tells of the Lord Jesus revealed from heaven "in fire of flame, giving vengeance" (' + r('2 Thessalonians', 1, 7, '2 Thessalonians 1:7-9') + '), and of the winepress of "the fury of the anger of the God the Almighty" (' + r('Revelation', 19, 15) + '). '
  'Malcolm Collins says, of the answer that God commanded infants to be killed because those nations practiced child sacrifice, ' + bq('That’s not a very moral answer', '“That’s not a very moral answer.”') + '. But it is not for man to judge God:')
Q(darwin('Romans', 9, 20))
P('See ' + BC('amalek', 'Mercy And The Sword') + ' and ' + A('lordkills', 'The Lord Kills') + '.')

H('III', 'God\'s Goal Is His Own Glory')
P('Malcolm Collins says,')
Q(bc('Anything you don’t do for God or anything you cannot say to be doing for God is a sin, and if God’s goal is the long-term flourishing of humanity, anything that’s not contributing to that is sinful.', 'Malcolm Collins'))
P('But God\'s goal is not the long-term flourishing of humanity. He made all things for Himself:')
Q(rendering('', 'Proverbs', 16, 4))
Q(darwin('Romans', 11, 36))
P('A man may labor all his life for humanity\'s flourishing and still be lost, because "everything which is not from faith is sin" (' + r('Romans', 14, 23) + '). See ' + BC('sins', 'The Greater Sin') + '.')

H('IV', 'Charity')
P('Malcolm Collins says,')
Q(bc('We just need to accept that in the time of Jesus and in the time of the Old Testaments, there was not enough charity in the world to the extent that people were suffering, and so the Bible had to signal boost charity.', 'Malcolm Collins'))
P('But the Bible does not command charity because charity was scarce. It commands it because God is kind to the unthankful and evil (' + r('Luke', 6, 35) + '). And the Bible already has the limits the Collinses think must be added. It says,')
Q(rendering('', '2 Thessalonians', 3, 10))
P('It tells the church to honor only widows who are "truly widows," and to let families care for their own first (' + r('1 Timothy', 5, 3, '1 Timothy 5:3-16') + '), and it says,')
Q(rendering('', '1 Timothy', 5, 8))
P('The Bible needs no update to tell a man not to feed the idle. It already says so.')

H('V', 'Conclusion')
P('The Collinses say God\'s laws were steps toward a morality that men must now finish for themselves. But "the word of Lord remains unto the age" (' + r('1 Peter', 1, 25) + '). '
  'What men need is not more sins on the list. It is forgiveness for the sins already on it. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('more-sins', 'Once For All Delivered: Based Camp on New Sins', 'Once For All Delivered',
       'Based Camp Says The Bible Needs To Be Updated')
