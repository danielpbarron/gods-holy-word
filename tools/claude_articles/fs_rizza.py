# Builds docs/claude/fallenstate/rizza-islam/index.html, answering The Fallen State episode
# "Rizza Islam Joins Jesse! (#375)" (2024-09-27).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('375')

Q(darwin('John', 3, 16))

P('In September 2024 Jesse Lee Peterson had Rizza Islam, an activist and member of the Nation of Islam, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 375</a>). '
  'Rizza says Islam and Christianity complement each other, that Jesus was a prophet, and that He is a son of God but "not the only son." The two men also argue over anger: Peterson says anyone who is angry is a murderer, and Rizza answers that then God is a murderer. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Not The Only Son"')
P('Peterson asks again and again whether Jesus is the Son of God. Rizza answers,')
Q(fs('In Islam, Jesus is known as a prophet of God. But not the Son of God? Not the Son. Well, not even in Christianity is Jesus the son. All throughout the Bible, there are people who are referred to as different sons.', 'Rizza Islam'))
P('and finally, ' + fq('Not the only son.') + ' It is true that Adam is called "of God" in Luke\'s genealogy (' + r('Luke', 3, 38) + '), and that believers receive "a spirit of adoption" (' + r('Romans', 8, 15) + '). But the Bible calls Jesus the Son in a way it calls no one else. He is "the only begotten son" (quoted at the top), "the only begotten son, who is in the bosom of the Father" (' + r('John', 1, 18) + '). When Peter confessed Him,')
Q(darwin('Matthew', 16, 16, 17))
P('The Father Himself said from heaven, "This is my beloved son, in whom I am well pleased" (' + r('Matthew', 3, 17) + '). And the Jews knew what His calling God "his own father" meant: "making himself equal with God" (' + r('John', 5, 18) + '). No prophet was ever called that. "Everyone who denies the son does not have the father either" (' + r('1 John', 2, 23) + '). See ' + FS('theo-kousouli', 'Before Abraham Was, I Am') + '.')

H('II', '"Christ Specifically Means One Given Power By God To Crush The Wicked"')
P('Rizza says, ' + fq('The word Christian or Christ specifically means one given power by God to crush the wicked') + '. It does not. John tells us what it means: "We have found the Messiah (which is translated, Christ)" (' + r('John', 1, 41) + '). Messiah and Christ both mean "anointed." The apostles prayed about "your holy servant Joshua, whom you anointed" (' + r('Acts', 4, 27) + '), and the Psalm speaks of the rulers who take counsel "against Yehvah and against his anointed" (' + r('Psalms', 2, 2) + '). Jesus is the one Christ, the Anointed of God.')

H('III', '"So God\'s A Murderer"')
P('Peterson says,')
Q(fs('God said that anyone that has anger is a murderer and that you should never trust an angry person.', 'Jesse Lee Peterson'))
P('Rizza asks for the verse and answers,')
Q(fs('And then also one look at all the scriptures where God became angry and executed his judgment based off his anger He did murder God has murdered multiple times, right?', 'Rizza Islam'))
P('Both are wrong. There is no verse that says anyone who has anger is a murderer. John says, "Everyone who hates his brother is a murderer" (' + r('1 John', 3, 15) + '). God is angry: He is "a God who is indignant every day" (' + r('Psalms', 7, 11) + '), and Jesus looked around at the Pharisees "with anger, being grieved by the hardness of their hearts" (' + r('Mark', 3, 5) + '). Rizza is right that God\'s anger brings judgment. But when God kills, it is not murder. Life is His to give and take:')
Q(darwin('Deuteronomy', 32, 39))

H('IV', 'Conclusion')
P('Rizza wants Islam and the Bible to agree, but they cannot agree about who Jesus is. The Bible says He is the only begotten Son of God, and that "the God has sent his only begotten son into the world, so that we might live through him" (' + r('1 John', 4, 9) + '). A prophet who was only "a son" could not do that.')

finish('rizza-islam', 'The Only Begotten Son: Rizza Islam On The Fallen State', 'The Only Begotten Son',
       'A Nation Of Islam Activist On Whether Jesus Is The Son Of God')
