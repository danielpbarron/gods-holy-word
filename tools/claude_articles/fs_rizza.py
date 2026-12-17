# Builds docs/claude/fallenstate/rizza-islam/index.html, answering The Fallen State episode
# "Rizza Islam Joins Jesse! (#375)" (2024-09-27).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('375')

Q(darwin('John', 3, 16))

P('In September 2024 Jesse Lee Peterson had Rizza Islam, an activist and member of the Nation of Islam, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 375</a>). '
  'Rizza says Islam and Christianity complement each other, that Jesus was a prophet, and that He is a son of God but "not the only son." He says a good Christian is a good Muslim, that there is no best religion, that the Bible was changed by white Christians, that God has murdered, and that there were men before Adam. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Not The Only Son"')
P('Peterson asks again and again whether Jesus is the Son of God. Rizza answers,')
Q(fs('In Islam, Jesus is known as a prophet of God. But not the Son of God? Not the Son. Well, not even in Christianity is Jesus the son. All throughout the Bible, there are people who are referred to as different sons.', 'Rizza Islam'))
P('and finally, ' + fq('Not the only son.') + ' It is true that Adam is called "of God" in Luke\'s genealogy (' + r('Luke', 3, 38) + '), and that believers receive "a spirit of adoption" (' + r('Romans', 8, 15) + '). But the Bible calls Jesus the Son in a way it calls no one else. He is "the only begotten son" (quoted at the top), "the only begotten son, who is in the bosom of the Father" (' + r('John', 1, 18) + '). When Peter confessed Him,')
Q(darwin('Matthew', 16, 16, 17))
P('The Father Himself said from heaven, "This is my beloved son, in whom I am well pleased" (' + r('Matthew', 3, 17) + '). And the Jews knew what His calling God "his own father" meant: "making himself equal with God" (' + r('John', 5, 18) + '). No prophet was ever called that. "Everyone who denies the son does not have the father either" (' + r('1 John', 2, 23) + '). See ' + FS('theo-kousouli', 'Before Abraham Was, I Am') + '.')

H('II', '"Christ Specifically Means One Given Power By God To Crush The Wicked"')
P('Rizza says, ' + fq('The word Christian or Christ specifically means one given power by God to crush the wicked') + '. It does not. John tells us what it means: "We have found the Messiah (which is translated, Christ)" (' + r('John', 1, 41) + '). Messiah and Christ both mean "anointed." The apostles prayed about "your holy servant Joshua, whom you anointed" (' + r('Acts', 4, 27) + '), and the Psalm speaks of the rulers who take counsel "against Yehvah and against his anointed" (' + r('Psalms', 2, 2) + '). Jesus is the one Christ, the Anointed of God.')

H('III', '"A Good Christian Is A Good Muslim"')
P('Rizza says,')
Q(fs('I\'ve always been Muslim, but a good Christian is a good Muslim, good Muslim is a good Christian.', 'Rizza Islam'))
P('and, ' + fq('as far as the principles that Christians believe, so do Muslims believe') + '. Asked whether Christianity is the best religion, he says, ' + fq('There is no such thing as a best religion') + ', and quotes Elijah Muhammad that doing good to others is the best religion. At the end he says, ' + fq('Whatever religion you want to call it, adopt righteous principles and be fair with each other') + '. But the Christian and the Muslim do not believe the same thing, as section I shows, and the difference is life and death: ' + sq('He who has the son has the life; he who does not have the son of the God does not have the life', '1 John', 5, 12) + '. There is one way, whatever a man wants to call it: ' + sq('No one comes to the father except through me', 'John', 14, 6) + '. Righteous principles do not save. See ' + A('notbyworks', 'Salvation Is Not By Works') + '.')

H('IV', '"White Christians Who Changed The Reality Of The Bible"')
P('Rizza says the true understanding of Jesus is not ' + fq('the way that we were taught by white Christians who changed the reality of the Bible into a white supremacist form of behavior and thinking') + ', and of the King James Bible,')
Q(fs('If that\'s the one, there\'s a whole lot of backward things in that Bible.', 'Rizza Islam'))
P('A translation can be faulted, the King James among them (see ' + A('kjv', 'The KJV Controversy') + '). But the word God spoke has not been changed by any race of men. ' + sq('The words of Yehvah are pure words, silver refined in a furnace on the earth, purified seven times', 'Psalms', 12, 6) + '. ' + sq('the word of our Gods will stand forever', 'Isaiah', 40, 8) + '. And it is that word, in Hebrew and Greek, that calls Jesus the only begotten Son. Rizza sets beside it ' + fq('the Bible Holy Quran etc.') + ' as books God brought. The second denies what the first says.')

H('V', '"God Has Murdered Multiple Times"')
P('When Peterson says that anger makes a man a murderer, Rizza answers,')
Q(fs('And then also one look at all the scriptures where God became angry and executed his judgment based off his anger He did murder God has murdered multiple times, right?', 'Rizza Islam'))
P('Rizza is right that God is angry and that His anger brings judgment. He is ' + sq('a God who is indignant every day', 'Psalms', 7, 11) + '. But when God kills, it is not murder. Murder is the unlawful taking of a life that is not one\'s own, and every life is His to give and take:')
Q(darwin('Deuteronomy', 32, 39))
P('See ' + A('lordkills', 'The Lord Kills') + '.')

H('VI', '"Those Who Came Before Adam And Eve"')
P('Asked about the fall, Rizza says,')
Q(fs('Because you have to look at something called the pre Adamites. Because so there\'s a difference there when it comes to those who came before Adam and Eve.', 'Rizza Islam'))
P('No one came before them. Adam is ' + sq('The first man Adam', '1 Corinthians', 15, 45) + ', Eve is ' + sq('the mother of all living', 'Genesis', 3, 20) + ', and God ' + sq('made from one blood every nation of men', 'Acts', 17, 26) + '. See ' + BC('pre-adamites', 'One Blood') + '.')

H('VII', 'Conclusion')
P('Rizza wants Islam and the Bible to agree, but they cannot agree about who Jesus is. The Bible says He is the only begotten Son of God, and that "the God has sent his only begotten son into the world, so that we might live through him" (' + r('1 John', 4, 9) + '). A prophet who was only "a son" could not do that.')

finish('rizza-islam', 'The Only Begotten Son: Rizza Islam On The Fallen State', 'The Only Begotten Son',
       'The False Teaching Of Rizza Islam')
