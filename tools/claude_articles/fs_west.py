# Builds docs/claude/fallenstate/john-west/index.html, answering The Fallen State episode
# "Christian/Scientist Dr. John G. West Joins Jesse! (#420)" (2025-09-05).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('420')

Q(rendering('', '1 Corinthians', 11, 3))

P('In September 2025 Jesse Lee Peterson had Dr. John G. West of the <a href="https://www.discovery.org/p/west/">Discovery Institute</a>' + site('https://www.discovery.org/p/west/', 'The link is to John G. West\'s own page on the website of the Discovery Institute, which names him a vice president.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 420</a>) to talk about his book <i>Stockholm Syndrome Christianity</i>, on Christian leaders who make peace with the culture. '
  'West rightly says that Jesus is God, that Satan is not the god of women only, and that the Old Testament is the word of God. But he credits a council for his doctrine of three equal persons, he calls the headship of the man "only half" of the teaching, he will not say whether a woman may preach, and he speaks of salvation as accepting Jesus. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"An Equal Member Of The Trinity"')
P('Peterson asks whether God is over Christ. West answers,')
Q(fs('So I think there is an order that—but, you know, in what you\'re just saying, so in some sense Christ is subjected to God, but I believe that Jesus is fully God as part of the Trinity. So in another sense, they\'re equals, because there it\'s—I believe in, you know, the historic doctrine of the Trinity that God is in three persons.', 'John G. West', words='So I think there is an order that—but, you know, in what you\'re just saying, so in some sense Christ is subjected to God, but I believe that Jesus is fully God as part of the Trinity. So in another sense, there are equals, because there it\'s—I believe in, you know, the historic doctrine of the Trinity that God is in three persons.'))
P('and he says where the doctrine was settled:')
Q(fs('And that that\'s the—you know, this year we celebrate the 1700th anniversary of the Council of Nicaea, that where early Christians came to a better understanding of that, based on what the Bible actually teaches.', 'John G. West'))
P('West is right that Jesus is God. The father says to the son, ' + sq('Your throne, the God, is forever and ever', 'Hebrews', 1, 8) + '. But the Scripture does not need a council three hundred years later to give a better understanding of it, and what the councils and creeds added is not in it. The creed of Nicaea says the son is "of one substance with the Father",' + fn('In Philip Schaff\'s English the creed of 325 reads, "begotten, not made, being of one substance (ὁμοούσιον) with the Father," and the form of 381 has the same words without the Greek (<a href="https://ccel.org/ccel/schaff/creeds1.iv.iii.html"><i>The Creeds of Christendom</i>, vol. 1, pp. 28-29</a>). Neither form has the words "Trinity," "three persons" or "equal."') + ' which are not the words of Scripture. And it does not say "Trinity", or "three persons", or "equal". The Scripture says, "He is holy Gods" (' + r('Joshua', 24, 19) + '). West himself says, ' + fq('I would argue that although the term Trinity is not in the Bible, the teaching of the Trinity, that Jesus is fully God and the Holy Spirit is fully God, is replete throughout the New Testament.', words='I would argue that all of the term, Trinity, is not in the Bible.') + ' That Jesus is God is there, and that the Holy Spirit is God (' + r('Acts', 5, 3, 'Acts 5:3-4') + '). What the creed adds is not there, and neither is "equal member." And even a creed with nothing wrong in it is at best redundant. We have the Scripture, and it is the whole counsel of God. Paul declared ' + sq('all the counsel of the God', 'Acts', 20, 27) + ', and he wrote, ' + sq('Every writing is God-breathed and profitable for teaching, for reproof, for correction, for instruction which is in righteousness, so that the man of the God may be complete, thoroughly equipped for every good work', '2 Timothy', 3, 16, 17) + '.')
P('And the Scripture does not set the son\'s being God against His being under the father, "in one sense" and "in another sense." It says both without embarrassment. The son says, ' + sq('my father is greater than I', 'John', 14, 28) + '. In the same breath in which the father calls the son God, He is the son\'s God: ' + sq('the God, your God, anointed you', 'Hebrews', 1, 8, 9, ref='Hebrews 1:9') + '. And at the end ' + sq('the son himself will also be subjected to the one who subjected all things to him', '1 Corinthians', 15, 28) + '. See <a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>.')

H('II', '"That\'s Only Half"')
P('Peterson asks again and again whether the man is the head of the woman as Christ is the head of the man. West finally answers,')
Q(fs('I believe that is the biblical teaching, but all I would say is that that\'s only half, But Jesse, that\'s only half of the biblical teaching.', 'John G. West'))
P('The other half, he says, is that the husband must love his wife and serve her, and that we are all ' + fq('subject to one another') + '. It is true that the husband is to love his wife "just as the Christ also loved the assembly" (' + r('Ephesians', 5, 25) + '). But that does not cut the first half down. Paul says,')
Q(rendering('', 'Ephesians', 5, 22, ref='Ephesians 5:22-24'))
P('"In everything." The husband\'s love is his own duty, not a condition on his wife\'s. She is to be subject to him "even if some disobey the word" (' + r('1 Peter', 3, 1) + '). West is right that a wife must not obey her husband against God (' + r('Acts', 5, 29) + '), but the order is God, Christ, man, woman (quoted at the top), and the love of the head does not make it half an order. See ' + '<a href="../../atc/women/#iii-submission">Scriptural View Of Women, section III</a>.')

H('III', '"Good Biblical Reasons ... On Both Sides"')
P('Peterson asks whether women should be allowed to be preachers and teachers in the church. West says,')
Q(fs('I\'ve been part of churches that think both things, and I think there\'s scriptural support. So, in the Old Testament, you had female prophetesses, in fact, even in the New Testament, and then you have Paul saying that he doesn\'t allow women to teach over men.', 'John G. West', words='I\'ve been part of churches that think both things, and I think there\'s scriptural support. So, in the Old Testament, you had female prophetesses, in fact, even in the New Testament, and then you have Paul saying that he doesn\'t allow women to teach over man.'))
P('and, ' + fq('there are good biblical reasons why people offer on both sides of that debate') + '. This from a man who has written a book against Christian leaders who make peace with the culture. The Scripture does not have two sides here. There were prophetesses, and there is a commandment for the assemblies, and the one does not undo the other:')
Q(S('1 Corinthians', 14, 33, 35))
P('Paul adds what a man must do with it: ' + sq('let him acknowledge the things which I write to you, that they are the lord\'s commandments', '1 Corinthians', 14, 37, 38) + '. A man who has been ' + fq('part of churches that are on both sides') + ' has been part of churches that disobey it. See ' + FS('garland-hunt', 'Let A Woman Teach') + '.')

H('IV', '"If You Accept Jesus"')
P('West says, ' + fq('So the first time I can remember sort of personally accepting Jesus as my Savior and Lord was when I was in grade school.') + ' and, ' + fq('if you accept Jesus and His saving work, you have peace with God') + '. Peace with God comes by being justified by faith (' + r('Romans', 5, 1) + '). But the Scripture does not speak of a man accepting Jesus, as if the matter were in the man\'s hands. ' + sq('No one is able to come to me unless the father who sent me drags him', 'John', 6, 44) + '.')

H('V', 'Conclusion')
P('West is right that Jesus is God, that all sinned in Adam, and that the Old Testament is the word of God. But he credits a council for his doctrine of three equal persons, he calls the plain command "Wives, be subject to your own husbands" "only half," and on women preaching he finds two sides where the Scripture has one. That is its own peace with the culture. "Every saying of God is refined. ... Do not add upon his words, lest he reprove you, and you be found a liar" (' + r('Proverbs', 30, 6, 'Proverbs 30:5-6') + ').')

finish('john-west', 'Neither Is The Head Of The Other: Dr. John G. West On The Fallen State', 'Neither Is The Head Of The Other',
       'The Errors Of John G. West')
