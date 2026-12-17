# Builds docs/claude/fallenstate/calvin-robinson/index.html, answering The Fallen State episode
# "Father Calvin Robinson Joins Jesse Lee Peterson! (#418)" (2025-08-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('418')

Q(darwin('John', 10, 30, 33))

P('In August 2025 Jesse Lee Peterson had Calvin Robinson, an Anglo-Catholic priest, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 418</a>). '
  'Most of the hour is about Britain, Islam and politics, but Peterson asks Robinson whether Jesus is God or the Son of God. Robinson answers with the creed of the Trinity and, asked where he learned it, says, "the church has taught this for 2,000 years." Peterson says Jesus never called Himself God. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Nowhere In The Bible He Called Himself God"')
P('Peterson says,')
Q(fs('If he was God, why is there nowhere in the Bible where he says he\'s God?', 'Jesse Lee Peterson'))
P('Robinson rightly points him to John 1:1, "God was the word," and to "before Abraham was, I am" (' + r('John', 8, 58) + '). The men who heard Jesus say that understood Him well enough: "they picked up stones to throw at him" (' + r('John', 8, 59) + '). And when He said "I and the father are one," they said why they were stoning Him (quoted at the top): "because you, being a man, make yourself God." Jesus did not tell them they had misunderstood. And the father said to the son, "Your throne, the God, is forever and ever" (' + r('Hebrews', 1, 8) + ').')
P('Peterson also asks why Jesus spoke of His father if He was God. But Jesus is not the father, as Robinson says. The son is God, and He has a God: "I ascend to my father and your father, and my God and your God" (' + r('John', 20, 17) + '). See ' + FS('john-west', 'The Head Of The Woman') + ', section I.')

H('II', '"Three Persons In One God"')
P('Robinson says Jesus is')
Q(fs('of the Trinity of the Godhead, the God the Father, God the Son and God the Holy Spirit, the three in one, one God but three persons in one God', 'Calvin Robinson'))
P('and, ' + fq('The Trinity is like the hardest thing to comprehend, three persons in one God.') + ' The Scripture never says "three persons in one God," and it never says, as the creed does, that "they are not three Gods, but one God." It says, "He is holy Gods" (' + r('Joshua', 24, 19) + '), and it shows God forsaking God on the cross: "My God, my God, why did you forsake me?" (' + r('Matthew', 27, 46) + '). It is hard to understand because it is not what the Scripture says. See <a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>, and ' + A('athanasian.creed', 'Athanasian Creed') + '.')

H('III', '"The Church Has Taught This For 2,000 Years"')
P('Asked when he first heard that Jesus was God, Robinson says, ' + fq('I can\'t tell you. I really can\'t tell you.') + ' and')
Q(fs('And the church has taught this for 2,000 years. This is not new teaching.', 'Calvin Robinson'))
P('He also says his brotherhood holds to ' + fq('what the Christian Church has always taught for 2000 years') + ' and that he prays for ' + fq('one church again') + ', with Rome. But what a church has taught is not the test of truth. Most of what calls itself the church leads to hell (' + r('Matthew', 7, 13, 'Matthew 7:13-14') + '), and Jesus said of men who held to their traditions,')
Q(darwin('Matthew', 15, 9))
P('Jesus is God because the Scripture says so, not because a church says so. And where the creed goes beyond the Scripture, the Scripture says, "Do not add to his words, lest he reprove you, and you be found a liar" (' + r('Proverbs', 30, 6) + '). See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '.')

H('IV', '"In Our Baptism"')
P('Robinson says,')
Q(fs('In our baptism, in our members, becoming members of his church, we become his adopted children.', 'Calvin Robinson'))
P('But the Scripture says, "For you are all sons of God through the faith in Christ Joshua" (' + r('Galatians', 3, 26) + '), and those who receive Him are "born not of blood, nor of the will of the flesh, nor of the will of man, but of God" (' + r('John', 1, 13) + '). Water and church membership do not make a man a child of God. See ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

H('V', 'Conclusion')
P('Peterson denies what the Scripture says about the son, and Robinson defends it with what the Scripture does not say. Jesus is God, and He has a God. He is not one of "three persons in one God," and He is not God because a church has said so for two thousand years. "Let the God be true and every man a liar" (' + r('Romans', 3, 4) + ').')

finish('calvin-robinson', 'Make Yourself God: Father Calvin Robinson On The Fallen State', 'Make Yourself God',
       'Peterson And Robinson On Whether Jesus Is God, The Trinity, And The Church')
