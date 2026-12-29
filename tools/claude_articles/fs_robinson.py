# Builds docs/claude/fallenstate/calvin-robinson/index.html, answering The Fallen State episode
# "Father Calvin Robinson Joins Jesse Lee Peterson! (#418)" (2025-08-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('418')

Q(darwin('John', 10, 30, 33))

P('In August 2025 Jesse Lee Peterson had <a href="https://www.calvinrobinson.com/">Calvin Robinson</a>,' + site('https://www.calvinrobinson.com/', 'The website bears his name and presents itself as the publication of Fr Calvin Robinson, titled "Common Sense Crusade."') + ' an Anglo-Catholic priest, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 418</a>). '
  'Most of the hour is about Britain, Islam and politics. When Peterson says Jesus never called Himself God, Robinson rightly points him to John 1:1 and to "before Abraham was, I am." But he explains it by the creed of three persons in one God, supposes that in a way Jesus is His own father, rests it all on what "the church has taught" for 2,000 years, and says that baptism makes us God\'s children and that Mary undid what Eve did. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Three Persons In One God"')
P('Robinson says Jesus is')
Q(fs('of the Trinity of the Godhead, the God the Father, God the Son and God the Holy Spirit, the three in one, one God but three persons in one God', 'Calvin Robinson'))
P('and, ' + fq('So even though they are one substance, they are three persons, that\'s that that\'s where it becomes difficult.') + ' and, ' + fq('The Trinity is like the hardest thing to comprehend, three persons in one God.') + ' The error is not in speaking of more than one person. The Father and the Son are two (' + r('John', 8, 17) + '-18), and a person who is God is a God. The error is the creed\'s, which forbids saying so: "they are not three Gods, but one God." The Scripture never says that, and it never says "one substance." It says, "He is holy Gods" (' + r('Joshua', 24, 19) + '), and it shows God forsaking God on the cross: "My God, my God, why did you forsake me?" (' + r('Matthew', 27, 46) + '). It is hard to understand because it is not what the Scripture says. See <a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>.')

H('II', '"In A Way, I Suppose He Is"')
P('Peterson asks, ' + fq('Don\'t you believe that Jesus is his own father?', words='Do you believe that Jesus is his own father?') + ' Robinson answers,')
Q(fs('I\'ve never heard it put like that, but in a way, I suppose he is. Although I\'d say God the Father is still the Father.', 'Calvin Robinson'))
P('The Scripture does not say that the son is His own father, and it does not say that He is not. It is a mysterious thing, and "The secret things are Yehvah our Gods\'" (' + r('Deuteronomy', 29, 29) + '). What the Scripture does say is this. The son is Yehvah (' + r('John', 8, 58) + '; ' + r('Jeremiah', 23, 6) + '), and His father is Yehvah. The son is even named "Father of Eternity" (' + r('Isaiah', 9, 6) + '). Yet they are two (' + r('John', 8, 17) + '-18), and the son has a God: "I ascend to my father and your father, and my God and your God" (' + r('John', 20, 17) + '). The men who heard Jesus say "I and the father are one" took up stones "because you, being a man, make yourself God" (quoted at the top). Robinson does not answer from any of this. He supposes, and where the Scripture has not spoken a man should not suppose (' + r('Proverbs', 30, 6) + '). See <a href="../../atc/lordisaman/#iii-distinctions-between-the-father-and-the-son">The Lord Is A Man of War, section III</a>.')

H('III', '"The Church Has Taught This For 2,000 Years"')
P('Asked when he first heard that Jesus was God, Robinson says, ' + fq('I can\'t tell you. I really can\'t tell you.') + ' He did not expect to be asked, he says, because he thought that all Christians understood it. Just before that he had said,')
Q(fs('And the church has taught this for 2,000 years. This is not new teaching.', 'Calvin Robinson'))
P('He also says his brotherhood holds to ' + fq('what the Christian Church has always taught for 2000 years') + ' and that he prays for ' + fq('one church again') + ', with Rome. But what a church has taught is not the test of truth. Most of what calls itself the church leads to hell (' + r('Matthew', 7, 13, 'Matthew 7:13-14') + '), and Jesus said of men who held to their traditions,')
Q(darwin('Matthew', 15, 9))
P('Jesus is God because the Scripture says so, not because a church says so. And where the creed goes beyond the Scripture, the Scripture says, "Do not add upon his words, lest he reprove you, and you be found a liar" (' + r('Proverbs', 30, 6) + '). See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '.')

H('IV', '"In Our Baptism"')
P('Robinson says,')
Q(fs('In our baptism, in our members, becoming members of his church, we become his adopted children.', 'Calvin Robinson'))
P('But the Scripture says, "For you are all sons of God through the faith in Christ Joshua" (' + r('Galatians', 3, 26) + '), and those who receive Him are "born not of blood, nor of the will of the flesh, nor of the will of man, but of God" (' + r('John', 1, 13) + '). Water and church membership do not make a man a child of God. Yet one who is saved should desire to be baptized, as "an inquiry of a good conscience unto God" (' + r('1 Peter', 3, 21) + '; ' + r('Acts', 8, 36) + '), and to be with fellow believers, as those who gladly received the word at Pentecost "were immersed" and "were continuing in the doctrine of the apostles and in the fellowship" (' + r('Acts', 2, 41) + '-42; ' + r('Hebrews', 10, 25) + '). See <a href="../../atc/whatmustido/#i-true-faith">What Must I Do To Be Saved?, section I, "True Faith"</a>.')

H('V', '"It Did Happen With Mother Mary"')
P('Peterson says the woman must stop listening to the devil. Robinson answers that it has been done:')
Q(fs('You know, Jesus\' mother, Mary, did not listen to the devil. And she, in her fiat, she said yes to God and submitted to God and broke that shame.', 'Calvin Robinson'))
P('This is the old teaching of Mary as a second Eve, whose "yes" undid the first woman\'s sin. Mary did say, ' + sq('May it be done to me according to your word', 'Luke', 1, 38) + '. But she broke nothing. She called God ' + sq('my Savior', 'Luke', 1, 46, 48, ref='Luke 1:47') + ', as one who needed saving. The one who undid the fall is named:')
Q(S('Romans', 5, 19))
P('One man, not a man and his mother. When a woman cried out that Mary was blessed for bearing Him, Jesus said, ' + sq('Yet indeed, blessed are those who hear the word of God and keep it!', 'Luke', 11, 27, 28, ref='Luke 11:28') + '. See ' + FS('jay-dyer', 'One Mediator, And Many More') + '.')

H('VI', 'Conclusion')
P('Robinson says rightly that Jesus is God, but he defends it with what the Scripture does not say. Jesus is God, and He has a God. He is not "one substance" with His Father in a God who may not be called Gods, what He is to His Father is for the Scripture to say and not for a man to suppose, and He is not God because a church has said so for two thousand years. "Let the God be true and every man a liar" (' + r('Romans', 3, 4) + ').')

finish('calvin-robinson', 'Thus Says The Church: Father Calvin Robinson On The Fallen State', 'Thus Says The Church',
       'The False Teaching Of Calvin Robinson')
