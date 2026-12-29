# Builds docs/claude/fallenstate/theo-kousouli/index.html, answering The Fallen State episode
# "Greek-Orthodox Hypnotherapist Dr. Theo Kousouli Joins Jesse! (#345)" (2024-02-02).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('345')
CREED = '<a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>'
DIST = '<a href="../../atc/lordisaman/#iii-distinctions-between-the-father-and-the-son">The LORD Is A Man, section III</a>'

Q(darwin('John', 8, 58))

P('In February 2024 Jesse Lee Peterson had <a href="https://www.drkousouli.com/">Dr. Theo Kousouli</a>,' + site('https://www.drkousouli.com/', 'The website presents itself as the site of Dr. Theo Kousouli, a chiropractor and hypnotist in Mount Kisco, New York.') + ' a ' + C('greek-orthodoxy', 'Greek Orthodox') + ' hypnotherapist and chiropractor, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 345</a>). '
  'Kousouli says he believes Jesus is God, but he rests it on his church and cannot say whether Jesus said so. He says the Father, Son and Holy Spirit are like ice, water and vapor, that the church predates the Bible, that the Godhead is inside all of us and all are children of God, that the law of attraction is the Bible, that people under hypnosis see God, and that there was a woman among the apostles. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"We Cannot Say That He Did Or Did Not Say It"')
P('Peterson asks, ' + fq('Did Jesus ever say that he was God?') + ' Kousouli answers ' + fq('I believe so, yes.') + ' But when asked where, he says,')
Q(fs('Now I\'m not going to argue you in any kind of biblical scriptures because I\'m not a theologian. But from what I understand in my faith, yes.', 'Theo Kousouli'))
P('and later,')
Q(fs('We cannot say that he did or did not say it, but the scriptures, the scriptures, the way that we understand them in the Greek Orthodox faith, and in the way that it was basically taught to me, I believe it that way.', 'Theo Kousouli', words='We cannot say that he did or did not say it, but the scriptures, the scriptures, the way that we understand them in the Greek Orthodox faith, and the way that it was basically taught to me, I believe it that way.'))
P('He excuses himself by the centuries: ' + fq('Different translations in different Bibles are different.') + ' But we can say. Jesus said "before Abraham was, I am" (quoted at the top), and the men who heard Him took up stones. He said, "I and the father are one" (' + r('John', 10, 30) + '), and they took up stones again:')
Q(darwin('John', 10, 33))
P('When Thomas said to Him, ' + sq('My Lord and My God!', 'John', 20, 28) + ', Jesus did not correct him. A man who believes the right thing only because his church taught it has not believed God. He has believed his church, and a church can teach ' + sq('commandments of men', 'Matthew', 15, 9) + '. And the words have not been lost in the centuries: ' + sq('my words will by no means pass away', 'Matthew', 24, 35) + '.')

H('II', '"Ice, Water, Vapor"')
P('Asked whether Jesus is God or the Son of God, Kousouli says,')
Q(fs('Father, Son, and Holy Spirit, one. Ice, water, vapor, one. Three states.', 'Theo Kousouli'))
P('and of Jesus praying in the garden, ' + fq('what you\'re talking about is the human form of God') + '. But the Father and the Son are not one thing in different states, as water is sometimes ice. Ice does not pray to vapor. The Son prays to the Father, ' + sq('not as I will, but as you', 'Matthew', 26, 39) + ', and on the day He rose He said,')
Q(darwin('John', 20, 17))
P('The Son is God, and the Father is God, and the Son has a God: "the God, your God, anointed you" (' + r('Hebrews', 1, 8, 'Hebrews 1:8-9') + '). See ' + DIST + ', and on the creed that tries to explain it, ' + CREED + '.')

H('III', '"The Church Predates The Bible"')
P('Kousouli says, ' + fq('I believe in the Eastern Orthodoxy religion that was the first Catholic and Apostolic religion of the apostles', words='I believe in the Eastern Ortholaxi religion that was the first Catholic and Apostolic religion of the apostles') + ', and')
Q(fs('So whatever\'s written there, We even predate the Bible. The church predates the Bible.', 'Theo Kousouli'))
P('But the first believers were built "upon the foundation of the apostles and prophets, Joshua Christ himself being the chief cornerstone" (' + r('Ephesians', 2, 20) + '). The prophets wrote long before the church Kousouli speaks of, and the apostles preached from their writings. The Bereans did not trust even Paul without them: they were ' + sq('daily examining the writings, if they have these things so', 'Acts', 17, 11) + '. A church that sets its own age above the Scripture has it backward. See ' + FS('jay-dyer', 'One Mediator, And Many More') + '.')

H('IV', '"The Godhead Inside Of Us"')
P('Kousouli says,')
Q(fs('We\'re in a fallen state, but we have a God, the Godhead inside of us. We are part of children of God, all of us.', 'Theo Kousouli'))
P('He says, ' + fq('I like to see the God in all people as much as I can.') + ' and ' + fq('if people understood that they were children of God, they wouldn\'t be doing the things that they\'re doing') + '. But God is not in all people. ' + sq('if someone does not have Christ\'s spirit, this one is not of him', 'Romans', 8, 9) + '. And men are not children of God who need only to understand it. They must be made so: ' + sq('as many as received him, to them he gave the right to become children of God', 'John', 1, 12) + '. Kousouli also says a man can leave the fallen state ' + fq('at any point') + ', and that God gave us free will. But ' + sq('it is not of the one who wills, nor of the one who runs, but of God who has mercy', 'Romans', 9, 16) + '.')

H('V', '"The Law Of Attraction Is Basically The Bible"')
P('Kousouli says,')
Q(fs('The law of attraction is basically the Bible, but you water it down.', 'Theo Kousouli'))
P('The "law of attraction" says a man draws to himself what he thinks on. The Bible says the opposite: ' + sq('The heart of man plans his way, but Yehvah establishes his steps', 'Proverbs', 16, 9) + '. A man is to say, ' + sq('If the lord wills, we may both live and do this or that', 'James', 4, 15) + '. Kousouli reasons, ' + fq("If I'm made in the image and likeness of my creator, then he has deemed me a creator.", 'If I made an image and likeness of my creator, then he has deemed me a creator.') + ' But the image is not the maker. ' + sq('the way of man is not in himself', 'Jeremiah', 10, 23) + '.')

H('VI', '"I\'m With God. I See Jesus"')
P('Of his patients under hypnosis Kousouli says,')
Q(fs('Some people say, hey, I\'m with God. I see Jesus, I see this, I see that.', 'Theo Kousouli'))
P('and that out of these sessions he sees a pattern: no one says God received him for being Baptist or Orthodox. So he takes his doctrine of who is accepted by God from what people say in a trance. But what a man sees in a trance is not to be believed for the seeing. ' + sq('do not believe every spirit, but test the spirits, whether they are of the God', '1 John', 4, 1) + ', for ' + sq('the Satan himself transforms himself into a messenger of light', '2 Corinthians', 11, 14) + '. The test is the word God has spoken (' + r('Isaiah', 8, 20) + ').')

H('VII', '"I Do Believe There Was A Female In There"')
P('Kousouli says,')
Q(fs('when Jesus Christ told all his apostles, and I do believe there was a female in there, love each other as I have loved you', 'Theo Kousouli'))
P('There was not. The twelve are named, and they are twelve men (' + r('Matthew', 10, 2, 'Matthew 10:2-4') + '). When one was to be replaced, Peter said it must be one ' + sq('of those who came with us of the men', 'Acts', 1, 21) + '.')

H('VIII', 'Conclusion')
P('Kousouli believes Jesus is God, but he rests it on what his church taught him, and from the same church, his practice, and his patients he has taken much that the Scripture does not say. The answer is in the Scripture, where he would not go: "before Abraham was, I am."')

finish('theo-kousouli', 'Before Abraham Was, Perhaps I Am: Dr. Theo Kousouli On The Fallen State', 'Before Abraham Was, Perhaps I Am',
       'The Errors Of Theo Kousouli')
