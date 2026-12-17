# Builds docs/claude/fallenstate/ray-comfort/index.html, answering The Fallen State episode
# "Ray Comfort of Living Waters Ministry Talks Christianity, Sin, Racism, Trump & Politics! (#144)" (2019-09-27).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('144')

Q(rendering('', '1 Thessalonians', 2, 13))

P('In September 2019 Jesse Lee Peterson had Ray Comfort of Living Waters on <i>The Fallen State</i> (<a href="' + EPU + '">episode 144</a>). '
  'Comfort preaches in the open air at Huntington Beach and takes people through the Ten Commandments. Peterson presses him on many things, but one question goes to the root: is the Bible the word of God, or only a word from God? '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Paper Bible Is Just A Roadmap"')
P('Peterson asks, ' + fq('Is the Bible the word from God or is the Bible the word of God?') + ' Comfort answers, ' + fq('Both.') + ' Peterson then gives his own view:')
Q(fs('The Bible is just a book of letters that some men who are inspired by God wrote about their testimonies and they put it in the form of a book so that they can point the way back for us to find the Word of God within us.', 'Jesse Lee Peterson'))
P('and')
Q(fs('But I\'ve noticed that most people have taken the book, the Bible, and made it the Word of God and they don\'t realize that the Word of God is written in our hearts. It\'s been made flesh. And the Bible, the paper Bible is just a roadmap back to that.', 'Jesse Lee Peterson'))
P('The apostles did not write their testimonies for men to look past them to a word inside. Paul thanked God that the Thessalonians received his message "not as a word of men, but, just as it truly is, God\'s word" (quoted at the top). Peter says the writings did not come from the men who wrote them:')
Q(rendering('', '2 Peter', 1, 20, ref='2 Peter 1:20-21'))
P('"Every writing is God-breathed" (' + r('2 Timothy', 3, 16) + '). Jesus Himself called the written law "the word of God." He quoted Moses, "Honor your father and your mother," and told the Pharisees they were "nullifying the word of God with your tradition" (' + r('Mark', 7, 10, 'Mark 7:10-13') + '). He said of it, "the writing is not able to be destroyed" (' + r('John', 10, 35) + '), and He answered Satan three times with "It is written":')
Q(darwin('Matthew', 4, 4))

H('II', '"The Word Of God Is Written In Our Hearts"')
P('Of the word of God in our hearts, Peterson says, ' + fq('It\'s been made flesh') + '. But "the word became flesh" is said of One alone, Jesus Christ (' + r('John', 1, 14) + '), and He pointed men to the writings, not away from them: "You search the writings, because you think in them you have eternal life, and these are they which testify concerning me" (' + r('John', 5, 39) + '). God does write His law on the hearts of His people (' + r('Hebrews', 8, 10) + '), but what He writes there is what He wrote in His book. A word in the heart that is not tested by the writings is only a man\'s thoughts, and "every saying of God is refined" (' + r('Proverbs', 30, 5) + '). Comfort answers rightly: ' + fq('I check up on it in Scripture if I say something make sure it\'s in the Bible') + '. That is what the Bereans did, "daily examining the writings, if they have these things so" (' + r('Acts', 17, 11) + ').')

H('III', 'Conclusion')
P('Peterson treats the Bible as men\'s testimonies, and so he can set aside any part of it that does not agree with the word he finds within. Jesus prayed for His disciples, "Sanctify them in your truth. Your word is truth" (' + r('John', 17, 17) + '). See also ' + FS('garland-hunt', 'Let A Woman Learn In Quietness') + ', where Peterson says, "everything in the Bible is not true."')

finish('ray-comfort', 'Not As A Word Of Men: Ray Comfort On The Fallen State', 'Not As A Word Of Men',
       'Ray Comfort And Jesse Lee Peterson On Whether The Bible Is The Word Of God')
