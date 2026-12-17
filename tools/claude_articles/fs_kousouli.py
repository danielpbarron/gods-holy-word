# Builds docs/claude/fallenstate/theo-kousouli/index.html, answering The Fallen State episode
# "Greek-Orthodox Hypnotherapist Dr. Theo Kousouli Joins Jesse! (#345)" (2024-02-02).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('345')
CREED = '<a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>'
DIST = '<a href="../../atc/lordisaman/#iii-distinctions-between-the-father-and-the-son">The LORD Is A Man, section III</a>'

Q(darwin('John', 8, 58))

P('In February 2024 Jesse Lee Peterson had Dr. Theo Kousouli, a Greek Orthodox hypnotherapist and chiropractor, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 345</a>). '
  'Kousouli says he believes Jesus is God, but cannot show where Jesus said so. Peterson presses him: if Jesus was God, why did He pray to His Father, and why did He say we would do greater works than He? '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Did Jesus Ever Say That He Was God?"')
P('Peterson asks, ' + fq('Did Jesus ever say that he was God?') + ' Kousouli answers ' + fq('I believe so, yes.') + ' But when asked where, he says,')
Q(fs('Now I\'m not going to argue you in any kind of biblical scriptures because I\'m not a theologian. But from what I understand in my faith, yes.', 'Theo Kousouli'))
P('and later, ' + fq('We cannot say that he did or did not say it') + '. Peterson takes this as a point for his own view, ' + fq('especially as he never said he was God') + '. But Jesus did say it, and the men who heard Him knew it. He said "before Abraham was, I am" (quoted at the top), and they took up stones. He said, "I and the father are one" (' + r('John', 10, 30) + '), and they took up stones again:')
Q(darwin('John', 10, 33))
P('Earlier they had sought to kill Him because "he also was saying God was his own father making himself equal with God" (' + r('John', 5, 18) + '). And when Thomas saw Him risen and said to Him, "My Lord and My God!" (' + r('John', 20, 28) + '), Jesus did not correct him. John says it plainly from his first line: "God was the word" (' + r('John', 1, 1) + ').')

H('II', '"If He Was God, Why Did He Have To Go Up To See His Own Will?"')
P('Peterson asks why Jesus prayed in the garden for His Father\'s will. Kousouli answers, ' + fq('what you\'re talking about is the human form of God') + ', and elsewhere that he believes Jesus is God ' + fq('In the Trinity') + '. Neither is how the Scripture answers. Jesus is God, and He also has a God. On the day He rose He said,')
Q(darwin('John', 20, 17))
P('and the Father says to the Son, "Your throne, the God, is forever and ever ... the God, your God, anointed you" (' + r('Hebrews', 1, 8, 'Hebrews 1:8-9') + '). The Son is God, and the Father is God, and the Son prays to the Father: "not as I will, but as you" (' + r('Matthew', 26, 39) + '). Peterson assumes that if the Son prays to God He cannot be God. Scripture says both. See ' + DIST + ', and on the creed that tries to explain it, ' + CREED + '.')

H('III', '"Why Would He Say We Would Do Greater Work Than Him?"')
P('Peterson asks, ' + fq('If he was God, why would he say we would do greater work than Him?') + ' But read what He said:')
Q(darwin('John', 14, 12))
P('"Greater than these," the works His disciples saw in those days, "because I go to my father." The greater works came after He went: the gospel preached to the nations and thousands saved in a day (' + r('Acts', 2, 41) + '). They were His works through them, not works greater than God\'s. "apart from me, you are not able to do anything" (' + r('John', 15, 5) + ').')

H('IV', '"The Church Predates The Bible"')
P('Kousouli says the Orthodox faith goes back to the apostles, and')
Q(fs('So whatever\'s written there, We even predate the Bible. The church predates the Bible.', 'Theo Kousouli'))
P('But the first believers were built "upon the foundation of the apostles and prophets, Joshua Christ himself being the chief cornerstone" (' + r('Ephesians', 2, 20) + '). The prophets wrote long before any church, and the apostles preached from their writings. The Bereans did not trust even Paul without them: they were "daily examining the writings, if they have these things so" (' + r('Acts', 17, 11) + '). A church that sets its own age above the Scripture has it backward.')

H('V', 'Conclusion')
P('Peterson is wrong that Jesus never said He was God; His hearers picked up stones because He did. Kousouli believes Jesus is God but rests it on what his church taught him rather than on what Jesus said. The answer to both men is in the Scripture: "before Abraham was, I am."')

finish('theo-kousouli', 'Before Abraham Was, I Am: Dr. Theo Kousouli On The Fallen State', 'Before Abraham Was, I Am',
       'A Greek Orthodox Hypnotherapist On Whether Jesus Said He Was God')
