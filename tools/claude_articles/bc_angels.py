# Builds docs/claude/basedcamp/angels/index.html, answering the Based Camp episode
# "Angels/Watchers/Nephilim: Are They An..." (2026-09-11), a Tract Series review of a viewer's video on angels as a distinct race.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('angelswatchersnephilim-are-they-an')

Q(rendering('', 'Hebrews', 13, 2))

P('In September 2026 Malcolm and Simone Collins released a <i>Based Camp</i> episode in which they review a viewer\'s video arguing that angels are a real and distinct race, and that the "sons of the Gods" of Genesis 6 were angels who took human wives (<a href="' + EPU + '">the episode</a>). '
  'The viewer, who goes by Graf Herzog Kaiser, is right about Genesis 6, as Darwin\'s footnotes show. But in answering him the Collinses say that most sightings of angels were hallucinations, that the flood did not cover the earth, that the people of Genesis did not believe in a soul, and that the book of Enoch may deserve a place near the Scripture. '
  'Each of these is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'The Sons Of The Gods Were Angels')
P('The video reads Genesis 6 as angels taking human wives. Darwin\'s footnote on "the sons of the Gods" in Genesis 6:2 says the same: they "are angels," from the same Hebrew phrase in Job 1:6, 2:1, and 38:7, and from 2 Peter 2:4 and Jude 6-7.')
Q(darwin('Genesis', 6, 4))
Q(rendering('', 'Jude', 1, 6, ref='Jude 6'))
P('Malcolm Collins grants that this reading fits the Bible, and still prefers his own:')
Q(bc('Whereas mine, I would say, is maybe 10% less coherent with a a literalist reading of the bibles we have done and, you know, significantly more coherent with the natural world.', 'Malcolm Collins'))
P('That is the whole problem with the episode in one sentence. When the plain reading of the Bible and the present opinion of men disagree, he takes the opinion of men. But "let the God be true and every man a liar" (' + r('Romans', 3, 4) + '). For the Collinses\' own reading of Genesis 6, see ' + BC('genesis-numbers', 'The Flood Was Real') + '.')

H('II', 'Angels Are Not Hallucinations')
P('The episode says,')
Q(bc('I believe that most of the time when people saw an angel, what they saw was a hallucination of some sort.'))
P('and Malcolm Collins says he usually speaks of angels as ' + bq('a way of talking about far future humans as I typically think about or partitions of god', 'a way of talking about far future humans as I typically think about or partitions of god as I often lose sort of talk about them as') + '. '
  'But a hallucination does not eat a meal, take a man by the hand and lead him out of a city, and it does not strike a crowd blind:')
Q(darwin('Genesis', 19, 1))
Q(darwin('Genesis', 19, 3))
Q(darwin('Genesis', 19, 10, 11))
Q(darwin('Genesis', 19, 16))
P('Angels are not future men nor pieces of God. They are His creatures and His servants, and they were made by His command:')
Q(rendering('', 'Psalm', 148, 2, ref='Psalm 148:2-5'))
Q(rendering('', 'Hebrews', 1, 14))
P('(The video says ' + bq('Abraham’s visitors in Genesis 18 wash their feet, rest, and eat a prepared meal.') + ' But the three men who came to Abraham were Yehvah Himself: "And Yehvah appeared to him ... three men were standing by him" (' + r('Genesis', 18, 1, 'Genesis 18:1-2') + '). Two of them went on to Sodom as "the two messengers." See ' + A('gen18', 'The Three Men of Genesis 18 Are God') + '.)')

H('III', 'The Flood Covered The Earth')
P('Malcolm Collins says of the flood,')
Q(bc('But what I’m saying is if you wanted to argue that a literal global flood did happen, I’d have trouble believing it because of the genetic and archaeological record and and geological record and so many other things.', 'Malcolm Collins'))
P('and that if the record of the earth were otherwise, it would mean ' + bq('God was just intentionally trying to f with us', 'unless God was just intentionally trying to f with us') + '. But the Scripture says the flood killed "every man" on the dry ground:')
Q(darwin('Genesis', 7, 21, 23))
Q(darwin('Genesis', 9, 11))
P('Darwin\'s footnote: "Those who contend Genesis 6-8 records a local flood make God out to be a liar, because He says He will never again flood the earth. The earth, locally, has been flooded, and gets flooded, often." The Lord Jesus said "the flood came and took all":')
Q(darwin('Matthew', 24, 37, 39))
P('God does not need to plant false evidence for men to be deceived. Those who will not receive the truth He gives over to believe a lie:')
Q(rendering('', '2 Thessalonians', 2, 10, ref='2 Thessalonians 2:10-11'))
P('See ' + A('deception', 'Deception') + ' and ' + BC('genesis-numbers', 'The Flood Was Real') + '.')

H('IV', 'The Book Of Enoch Is Not Scripture')
P('The video says of the book of Enoch, ' + bq('Jude quotes it by name.') + ' And Malcolm Collins says,')
Q(bc('the book of Enoch might have more than the to to read to it than than you would think just because it wasn’t one of the canonized texts.', 'Malcolm Collins'))
P('He also says he does not hold every book of the Bible equally: ' + bq('I I don’t see it as as canon as the others.') + ' But "every writing is God-breathed," not some of it more than the rest (' + r('2 Timothy', 3, 16) + '). And Jude does not quote a book. He says Enoch "prophesied":')
Q(rendering('', 'Jude', 1, 14, ref='Jude 14-15'))
P('As Darwin shows, the claim that Jude took these words from the book of Enoch "is nothing more than assumption," and "the basic assertion of this book is a lie," because it claims to be written by Enoch, the seventh from Adam (' + A('bookofenoch', 'The Book of Enoch, Not!') + '). God has warned what happens to those who add to His words:')
Q(rendering('', 'Revelation', 22, 18, ref='Revelation 22:18-19'))

H('V', 'The People Of Genesis Knew Of The Soul')
P('Malcolm Collins says,')
Q(bc('As we pointed out, if you look at what we understand about the people of Genesis, they appear to not believe in a soul.', 'Malcolm Collins'))
P('But Genesis says of Rachel,')
Q(darwin('Genesis', 35, 18))
P('Her soul left. It did not cease to exist.')

H('VI', 'Hell Is For Men Too')
P('Summing up the video, Malcolm Collins says,')
Q(bc('Like, immediate hell does exist, but it’s for angels only and not for human beings.', 'Malcolm Collins'))
P('and the video says this does not contradict ' + bq('the classically Jewish viewpoint of resting until the resurrection') + ', which Malcolm Collins calls ' + bq('really clever', 'I I think this is really clever') + '. But Jesus told of a man who died and was at once "in Hades ... being in torment":')
Q(darwin('Luke', 16, 22, 24))
P('And the righteous do not sleep. They are with the Lord:')
Q(darwin('Luke', 23, 43))
Q(rendering('', '2 Corinthians', 5, 8))
Q(rendering('', 'Revelation', 6, 9, ref='Revelation 6:9-10'))
P('See ' + A('hell', 'Hell') + '.')

H('VII', 'Conclusion')
P('Malcolm Collins says what he lays out is ' + bq('a way of investigating the bible') + '. But a way of reading the Bible that keeps what fits ' + bq('our observation of the natural world', 'I would bar as much more coherent with our observation of the natural world') + ' and sets aside what is "more coherent with what\'s written" is a way of judging the Bible, not of believing it. '
  'The angels are real, "mighty in strength, who do his word," and they will come with the Lord Jesus when He comes to judge:')
Q(rendering('', 'Psalm', 103, 20))
Q(darwin('Matthew', 25, 31))
P('See also ' + BC('cartoon', 'Teach Them Diligently') + ', on the Collinses\' teaching that angels are "the future police."')

finish('angels', 'The Messengers Ate: Based Camp on Angels and the Watchers', 'The Messengers Ate',
       'Based Camp Weighs The Watchers Against A Flood It Does Not Believe')
