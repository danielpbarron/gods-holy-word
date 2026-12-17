# Builds docs/claude/fallenstate/john-west/index.html, answering The Fallen State episode
# "Christian/Scientist Dr. John G. West Joins Jesse! (#420)" (2025-09-05).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('420')

Q(rendering('', '1 Corinthians', 11, 3))

P('In September 2025 Jesse Lee Peterson had Dr. John G. West of the Discovery Institute on <i>The Fallen State</i> (<a href="' + EPU + '">episode 420</a>) to talk about his book <i>Stockholm Syndrome Christianity</i>, on Christian leaders who make peace with the culture. '
  'Peterson asks him about the Trinity, about the order of God over Christ, Christ over man, and man over woman, and about whether Satan is the woman\'s god. Each man is right on some points and wrong on others. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"There\'s No Teaching Of Trinity"')
P('West says he believes ' + fq('that Jesus is fully God as part of the Trinity') + ' and in ' + fq('the historic doctrine of the Trinity that God is in three persons') + '. Peterson answers,')
Q(fs('There\'s no teaching of Trinity.', 'Jesse Lee Peterson'))
P('On this Peterson is right. "Trinity" is not a word of the Bible, and the creed that defines it says of the father, son, and holy spirit, "they are not three Gods, but one God." The Scripture never says that. It says, "He is holy Gods" (' + r('Joshua', 24, 19) + '). See <a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>.')
P('But West is right that Jesus is God, and Peterson is wrong when he says,')
Q(fs('And the Father never said his son was God and nor did the Son ever said, I\'m God.', 'Jesse Lee Peterson'))
P('The father said it:')
Q(rendering('', 'Hebrews', 1, 8, ref='Hebrews 1:8-9'))
P('The son said it: "Truly, truly, I say to you, before Abraham was, I am" (' + r('John', 8, 58) + '). And when Thomas said to Him, "My Lord and My God!" (' + r('John', 20, 28) + '), He did not correct him. "In the beginning was the word, and the word was with the God, and God was the word" (' + r('John', 1, 1) + ').')
P('Peterson\'s last question is whether Jesus was talking to Himself when He cried, "My God, my God, why did you forsake me?" (' + r('Matthew', 27, 46) + '). No, He was talking to His God, His father. The father is God, the son is God, and in Hebrews 1 the son has a God. God forsook God on the cross. That is why the Scripture says He is "Gods," and why the creed\'s "not three Gods" is false.')

H('II', '"That\'s Only Half"')
P('Peterson asks again and again whether the man is the head of the woman as Christ is the head of the man. West finally answers,')
Q(fs('I believe that is the biblical teaching, but all I would say is that that\'s only half, But Jesse, that\'s only half of the biblical teaching.', 'John G. West'))
P('The other half, he says, is that the husband must love his wife and serve her, and that we are all ' + fq('subject to one another') + '. It is true that the husband is to love his wife "just as the Christ also loved the assembly" (' + r('Ephesians', 5, 25) + '). But that does not cut the first half down. Paul says,')
Q(rendering('', 'Ephesians', 5, 22, ref='Ephesians 5:22-24'))
P('"In everything." The husband\'s love is his own duty, not a condition on his wife\'s. She is to be subject to him "even if some disobey the word" (' + r('1 Peter', 3, 1) + '). West is right that a wife must not obey her husband against God (' + r('Acts', 5, 29) + '), but Peterson is right that the order is God, Christ, man, woman (quoted at the top). See ' + '<a href="../../atc/women/#iii-submission">Scriptural View Of Women, section III</a>.')

H('III', '"Satan Isn\'t The God Of Women"')
P('Peterson asks whether ' + fq('Satan is the woman\'s god', 'Satan is the woman\'s God') + ', and West answers,')
Q(fs('Satan isn\'t the god of women and the real God, the God of men.', 'John G. West', 'Satan isn\'t the God of women and the real God, the God of men.'))
P('Here West is right. "For just as in the Adam all die, so also in the Christ all will be made alive" (' + r('1 Corinthians', 15, 22) + '). Satan is "the god of this age" for all who do not believe, men and women alike (' + r('2 Corinthians', 4, 4) + '). See ' + FS('garland-hunt', 'Let A Woman Learn In Quietness') + ', section III, where Peterson puts the same question to Bishop Garland Hunt.')

H('IV', 'The "Obsolete Testament"')
P('West says of the megachurch pastor Andy Stanley that ' + fq('He wrote a book calling the Old Testament the Obsolete Testament') + ' and wanted it moved to the back of the Bible. West is right to call that against the authority of the Bible. When Paul wrote "Every writing is God-breathed" (' + r('2 Timothy', 3, 16) + '), the writings he had just named were the Old Testament ones Timothy knew from a child:')
Q(rendering('', '2 Timothy', 3, 15))
Q(darwin('Romans', 15, 4))

H('V', 'Conclusion')
P('Peterson is right that the Trinity is not taught and that the man is the head of the wife. He is wrong that Jesus never claimed to be God. West is right that Jesus is God, that all sinned in Adam, and that the Old Testament is the word of God. But he holds to a creed the Scripture never states, and he calls the plain command "Wives, be subject to your own husbands" "only half." "Every saying of God is refined. ... Do not add to his words, lest he reprove you, and you be found a liar" (' + r('Proverbs', 30, 6, 'Proverbs 30:5-6') + ').')

finish('john-west', 'The Head Of The Woman: Dr. John G. West On The Fallen State', 'The Head Of The Woman',
       'Peterson And West On The Trinity, Headship, And The Old Testament')
