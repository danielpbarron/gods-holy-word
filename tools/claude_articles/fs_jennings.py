# Builds docs/claude/fallenstate/gino-jennings/index.html, answering The Fallen State episode
# "Pastor Gino Jennings Joins Jesse! (#208)" (2021-02-26).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('208')
BLOOD = '<a href="../../atc/lordisaman/#vii-god-s-soul-god-s-blood">The LORD Is A Man, section VII, "God\'s Soul, God\'s Blood"</a>'
FLESH = '<a href="../../atc/lordisaman/#viii-the-word-became-flesh-john-1-14">section VIII, "The Word Became Flesh"</a>'
FULL = '<a href="../../atc/heisholygods/#vi-all-the-fullness">He Is Holy Gods, section VI, "All The Fullness"</a>'

Q(darwin('Luke', 24, 39))

P('In February 2021 Jesse Lee Peterson had Pastor Gino Jennings, founder of the <a href="https://truthofgod.com/">First Church of Our Lord Jesus Christ</a>' + site('https://truthofgod.com/', 'The website is that of the First Church of Our Lord Jesus Christ and names Gino Jennings as its pastor.') + ' in Philadelphia, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 208</a>). '
  'Jennings agrees with Peterson on the order of God and against women preachers, and he rebukes Peterson for calling Donald Trump\'s life a demonstration of God\'s love. But when Peterson asks him whether Jesus is God, he divides Jesus in two, and he makes the new birth a matter of water baptism in a certain form of words. Darwin Fish has an article on him, ' + A('ginojennings', 'Gino Jennings, Deceiver and Antichrist') + '. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Flesh Was Not God"')
P('Asked who Jesus is, Jennings says,')
Q(fs('Jesus was the manifestation of God in flesh. He was the Son of God, meaning the servant of God or the sacrifice that was offered for the sins of humanity. The flesh was not God, but the spirit that was in him, that was God.', 'Gino Jennings', words='Jesus was the manifestation of God in flesh. He was the Son of God, meaning the servant of God or the sacrifice that was offered for the sins of humanity. Is he God? The flesh was not God, but the spirit that was in him, that was God.'))
P('and later,')
Q(fs('Like I said, the flesh and blood that was the Jew, that was not God. What was in Jesus, that was God.', 'Gino Jennings'))
P('But Scripture never says the flesh was one thing and God another. Paul told the elders of Ephesus to shepherd')
Q(darwin('Acts', 20, 28))
P('God\'s own blood. And after He rose, Jesus showed His disciples that He was no spirit at all: "Handle me and see, for a spirit does not have flesh and bones, just as you see I have" (quoted at the top). He told Thomas, "Bring your finger here and see my hands, and bring your hand and throw into my side" (' + r('John', 20, 27) + '), and Thomas, shown that flesh, answered,')
Q(darwin('John', 20, 28))
P('Jesus did not tell him, "the flesh is not God, only the spirit in it." "In him dwells all the fullness of the Godhead bodily" (' + r('Colossians', 2, 9) + '), and He is a Man still: "one mediator of God and men, a man, Christ Joshua" (' + r('1 Timothy', 2, 5) + '). God Himself is a Man: "Yehvah is a man of war" (' + r('Exodus', 15, 3) + '). See ' + BLOOD + ', and ' + FULL + '.')

H('II', '"God Don\'t Have No Mother"')
P('Jennings gives his reason:')
Q(fs('And if the flesh was God, then that would make the Catholics religious propaganda correct that Mary was the mother of God and God don\'t have no mother because God have no beginning and God have no ending.', 'Gino Jennings'))
P('Catholics are wrong about Mary. They pray to her and call her sinless, and the Mary they worship is not the Mary of the Bible. See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '. But Jennings throws out what is true with what is false. Mary is the mother of God. Darwin Fish writes,')
Q('<blockquote class="tp"><p>Nevertheless, Mary is indeed the mother of God. Even though the Son of God is "without mother" (' + r('Hebrews', 7, 3) + '), He nonetheless has a mother (' + r('Matthew', 2, 11) + '; ' + r('Acts', 1, 14) + ') and is indeed God (' + r('John', 8, 58) + '). The "mother of Jesus" = the "mother of God." (<a href="../../atc/chicktracts/#n-2">Darwin Fish, Chick Tracts, footnote ii</a>)</p></blockquote>')
P('Elizabeth said to her, ' + sq('the mother of my Lord', 'Luke', 1, 43) + ', and the child she bore is called ' + sq('The God is with us', 'Matthew', 1, 23) + '. It is true that God has no beginning, and the One Mary bore did not begin in her. "The second man is the lord out of heaven" (' + r('1 Corinthians', 15, 47) + '), and of the ruler born in Bethlehem the prophet says, "whose goings forth are from of old, from the days of eternity" (' + r('Micah', 5, 2) + '). But "the word became flesh and dwelt among us" (' + r('John', 1, 14) + '); the Word was God (' + r('John', 1, 1) + '), and the Word is the one who became flesh, and a woman bore Him. So God has a mother. See The LORD Is A Man, ' + FLESH + '.')

H('III', '"Meaning The Servant Of God"')
P('Jennings says "Son of God" means ' + fq('the servant of God or the sacrifice') + '. The men who heard Jesus did not take it that way. They sought to kill Him "because not only was he breaking the Sabbath, but he also was saying God was his own father making himself equal with God" (' + r('John', 5, 18) + '). John gives the test of every spirit: "every spirit which confesses Joshua Christ having come in flesh is of the God" (' + r('1 John', 4, 2) + '). Not a spirit visiting flesh, but Christ come in flesh.')

H('IV', '"Born Of The Water"')
P('Asked how a man is born again, Jennings says,')
Q(fs('And when one is born of the water, they will obey ' + r('Acts', 2, 38, 'Acts 2.38') + ', repenting of their sins and being baptized in the water in the name of Jesus Christ. And then they have to, of course, wait on the Lord to fill them with the Spirit.', 'Gino Jennings', 'And when one is born of the water, they will obey Acts 2.38, repenting of their sins and being baptized in the water in the name of Jesus Christ. And then they have to, of course, wait on the law to fill them with the Spirit.'))
P('So a man must first be immersed with the right words said over him, and then wait for the Spirit. But in the house of Cornelius the Spirit came first, while Peter was still speaking, before any water:')
Q(S('Acts', 10, 44, 48))
P('They received the Spirit by hearing and believing, and were immersed afterward. So Paul asks the Galatians, ' + sq('did you receive the spirit out of works of law, or out of hearing of faith?', 'Galatians', 3, 2) + '. And ' + sq('having believed, you were sealed with the holy spirit of the promise', 'Ephesians', 1, 13) + '. Jennings teaches elsewhere that one who is baptized "using the words Father, Son &amp; Holy Ghost" is damned, and that one who never spoke in tongues never received the Spirit (quoted in Darwin\'s article, sections III and IV). But the words he forbids are Christ\'s own (' + r('Matthew', 28, 19) + ').')

H('V', 'Conclusion')
P('Jennings stands against much that Peterson stands against. But he will not say that the Jesus who was born, bled and rose is God, and he adds his own requirements to the good news. Thomas said it to the One who showed him His hands and His side: "My Lord and My God!"')

finish('gino-jennings', 'The Flesh Was Not The Word: Pastor Gino Jennings On The Fallen State', 'The Flesh Was Not The Word',
       'The False Teaching Of Gino Jennings')
