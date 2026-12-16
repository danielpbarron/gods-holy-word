# Builds docs/claude/basedcamp/genesis-numbers/index.html, answering the Based Camp episode
# "Genesis' 'Random' Numbers Map Directly to 10,000 Years (Unique Discovery)" (2026-08-12).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('genesis-random-numbers-map-directly')

Q(darwin('Genesis', 9, 11))

P('In August 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> called "<a href="' + EPU + '">Genesis\' "Random" Numbers Map Directly to 10,000 Years (Unique Discovery)</a>." '
  'Malcolm Collins calls his method "deep literalism." But what he does is take the men named in Genesis 5 and 11 and turn them into ancient cultures and dynasties, turn the flood into a figure of speech, and turn the account of Babel into a human story. '
  'That is not reading the Bible literally. It is not believing it. All quotations of the episode below are from its own transcript, and each one links to the place it is found there.')

H('I', 'Adam, Seth, And Enoch Were Men')
P('Malcolm Collins says the long lists of names and ages in Genesis 5 are not a list of men:')
Q(bc('So I thought, okay, what if it’s talking about cultural groups, right? Like, what if it’s talking about civilizations?', 'Malcolm Collins'))
P('He maps Adam onto an ancient town (' + bq('So if you, if you map Adam onto the Çatalhöyük East mound') + '), and Enoch onto a time ' + bq('when you have a bunch of settlements just disperse and then reform later', 'But Enoch, whose end matches this cold period when you have a bunch of settlements just disperse and then reform later') + '. '
  'But the Scripture says Adam had a son "in his own likeness, as his own image":')
Q(darwin('Genesis', 5, 3))
Q(darwin('Genesis', 5, 24))
P('A town does not beget a son in its own image. And the New Testament speaks of Enoch as a man who believed God and did not die:')
Q(rendering('', 'Hebrews', 11, 5))
Q(rendering('', 'Jude', 1, 14, ref='Jude 14'))
P('Luke lists these same men as the ancestors of the Lord Jesus, one father after another, all the way back to Adam:')
Q(darwin('Luke', 3, 36, 38))
P('If Adam, Seth, and Enoch are cultures, then the genealogy of Christ ends in a list of pottery styles. '
  'Malcolm Collins says the same thing about Cain\'s line: ' + bq('the story tells us that we are not talking about a literal chain of descendants here', 'Second the story tells us that we are not talking about a literal chain of descendants here') + ', because Tubal-Cain worked bronze and iron too early to fit his timeline (' + r('Genesis', 4, 22) + '). '
  'When the Bible does not fit the timeline, he changes the Bible, not the timeline.')

H('II', 'The Flood Was Real, And It Covered The Earth')
P('Malcolm Collins says the flood in Genesis is a writing convention that marks the end of an era:')
Q(bc('It can almost be thought of as a thematic element. It, it, it wasn’t meant to be read as a real thing.', 'Malcolm Collins', ('It can almost be thought of as a thematic element', 'wasn’t meant to be read as a real thing')))
P('And of the death of every land animal outside the ark,')
Q(bc('Now, note the story does say it wiped out all animals. There’s just no way that’s possible.', 'Malcolm Collins', ('Now, note the story does say it wiped out all animals', 'There’s just no way that’s possible')))
P('But the Scripture says the waters covered "all the high mountains which were under all the heavens," and that everything on dry land died:')
Q(darwin('Genesis', 7, 19, 20))
Q(darwin('Genesis', 7, 23))
P('The Lord Jesus spoke of the flood as something that really happened, to real people, who were really taken away:')
Q(darwin('Matthew', 24, 37, 39))
Q(rendering('', '1 Peter', 3, 20))
Q(rendering('', '2 Peter', 3, 5, ref='2 Peter 3:5-7'))
P('And God\'s promise after the flood only makes sense if the flood covered the whole earth. Darwin\'s footnote on this verse says it plainly: "Those who contend Genesis 6-8 records a local flood make God out to be a liar, because He says He will never again flood the earth. The earth, locally, has been flooded, and gets flooded, often."')
Q(darwin('Genesis', 9, 11))
P('Malcolm Collins also says the end-time fire is not literal: ' + bq('the fires at the end of time are what we’re fighting right now, which is the bonfire of people’s own vanity', 'But I think that the, the fires at the end of time are what we’re fighting right now, which is the bonfire of people’s own vanity') + '. '
  'But Peter says the heavens and the earth "have been stored up, being kept for fire unto a day of judgment and destruction of the ungodly men" (' + r('2 Peter', 3, 7) + '). The water was real, and the fire will be real.')

H('III', 'God Confused The Languages At Babel')
P('Of the tower of Babel, Malcolm Collins says,')
Q(bc('This to me seems more like a human description of what happened than God’s true intent.', 'Malcolm Collins'))
P('But Moses did not write that the people quarreled. He wrote what Yehvah said and did:')
Q(darwin('Genesis', 11, 6, 9))
P('To call God\'s own words "a human description" is to say God did not say them.')

H('IV', 'Genesis Is Not Borrowed Myth')
P('Malcolm Collins says the flood account and even the making of Eve from Adam\'s rib were taken from Sumerian stories:')
Q(bc('I think that this happens commonly throughout the Bible.', 'Malcolm Collins'))
P('But Scripture does not come from men collecting the oldest stories they could find. It comes from God:')
Q(rendering('', '2 Peter', 1, 20, ref='2 Peter 1:20-21'))
Q(rendering('', '2 Peter', 1, 16))
Q(darwin('John', 5, 46, 47))
P('The Lord Jesus said Moses wrote of Him, and that those who do not believe Moses\' writings will not believe His words either.')

H('V', 'The Sons Of God And The Nephilim')
P('Malcolm Collins rejects the reading that the "sons of the Gods" in Genesis 6 are angels, because he finds it ' + bq('a grosser thing to say was happening', 'my heart feels like a grosser thing to say was happening') + '. He says they were a better kind of men, and that the Nephilim were ' + bq('describing the NPCs that we talked about in the last Tract episode', 'Or it’s describing the NPCs that we talked about in the last Tract episode') + '.')
Q(darwin('Genesis', 6, 2, 4))
P('Darwin\'s footnote on "the sons of the Gods" shows from the same Hebrew phrase in Job 1:6, 2:1, and 38:7, and from 2 Peter 2:4 and Jude 6-7, that they "are angels." Peter and Jude both speak of angels who sinned and left their own dwelling:')
Q(rendering('', '2 Peter', 2, 4, ref='2 Peter 2:4-5'))
Q(rendering('', 'Jude', 1, 6, ref='Jude 6'))
P('And there are no "NPCs" in Genesis 6. There is only "the Adam" whose every thought "was only bad all the day" (' + r('Genesis', 6, 5) + '), and all of them perished but eight. For the Collinses\' "NPC" teaching, see ' + BC('pre-adamites', 'One Blood') + '.')

H('VI', 'Conclusion')
P('Malcolm Collins says this reading is a "checksum" that proves the Bible is divinely inspired. But a "divine" book whose men are towns, whose flood did not happen, whose Babel is a human story, and whose pages were borrowed from Sumer is not the Bible. '
  'The Bible proves itself the same way it always has: by being true when it says what it says. Those who will not believe it are "willingly" ignorant, as Peter said (' + r('2 Peter', 3, 5) + ').')
Q(rendering('', 'Hebrews', 11, 7))
P('See also ' + A('kenham', 'Ken Ham is Full of Hog') + ', on unbelief of Genesis, and ' + BC('abraham-isaac', 'Abraham Passed The Test') + '.')

finish('genesis-numbers', 'The Flood Was Real: Based Camp on Genesis 5-11', 'The Flood Was Real',
       'Based Camp Turns The Men Of Genesis Into Cultures And The Flood Into A Figure Of Speech')
