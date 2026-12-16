# Builds docs/claude/basedcamp/evolution/index.html, answering the Based Camp episode
# "How Evolution Proves The Bible" (2026-05-26).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('how-evolution-proves-the-bible')

Q(darwin('Exodus', 20, 11))

P('In May 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> arguing that <a href="' + EPU + '">evolution proves the Bible</a>. Malcolm Collins says, ' + bq('evolution makes me believe Genesis more', 'at least my readings of Genesis, evolution makes me believe Genesis more') + '. '
  'To make Genesis fit billions of years, the episode turns the days of creation into eras, turns "formed" into "planned," and turns the plants of the third day into microbes. '
  'This is not believing Genesis. It is rewriting it. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'The Days Were Days')
P('Malcolm Collins says of the Hebrew word for "day," <i>yom</i>,')
Q(bc('It literally in other places of the Bible is translated to mean era.', 'Malcolm Collins'))
P('and he cites "the day of the Lord," Hosea 6:2, and ' + bq('the a day is like a thousand years principle', 'Using the a day is like a thousand years principle from Psalms 94 and Peter 3:8') + '. '
  'A word can mean more than one thing. But the question is what it means here, and God answers it Himself. Each day of Genesis 1 is numbered and has "evening" and "morning":')
Q(darwin('Genesis', 1, 5))
P('Darwin\'s footnote: "For those who argue against these days being literal 24 hour days, note they have an evening and a morning, and Exodus 20:11 clearly states the heavens and the earth were created in six days; and the context of \'days\' in Exodus 20:11 is 24 hour days." '
  'God commanded Israel to work six days and rest the seventh "for" He made all things in six days (' + r('Exodus', 20, 11) + ', quoted at the top). If the days of Genesis were ages, the Sabbath command would make no sense. '
  'And Peter did not write "one day with lord is as a thousand years" to stretch the creation week. He said it to warn the scoffers who deny the flood that the Lord is not slow to judge:')
Q(rendering('', '2 Peter', 3, 5, ref='2 Peter 3:5-9'))
P('Jesus also put man at the start of creation, not at the end of billions of years:')
Q(rendering('', 'Mark', 10, 6))

H('II', '"Formed" Means Formed')
P('The episode says the word for "formed" in Genesis 2 ' + bq('could equally be used to say', 'but it could equally be used to say') + ' that God "planned the dirt to become human." But Moses did not stop at "formed." He wrote what God formed the man from and what God did next:')
Q(darwin('Genesis', 2, 7))
P('Darwin\'s footnote on "formed" shows this word is "used of a potter who forms (e.g. Isaiah 29:16)." A potter does not "plan" the clay into a pot over millions of years. He forms it with his hands, and so God formed Adam, "dust from the ground," and breathed into his nostrils. The man is "living dust," and to dust he returns (' + r('Genesis', 3, 19) + ').')

H('III', 'Plants Before The Sun')
P('The episode admits that the third day is ' + bq('one of the most out of line with our actual understanding of geological history', 'this is one of the most out of line with our actual understanding of geological history') + ', because ' + bq('Seed-bearing plants are a fairly modern evolutionary adaptation') + '. So it suggests the plants could be microbes, ' + bq('if we take plants to mean, like, early microbial life', 'if we take plants to mean, like, early microbial life') + ', and the seed ' + bq('could be describing the evolution of sexuality', 'That could be describing the evolution of sexuality') + '. '
  'But the text says grass, herbs bearing seed, and fruit trees, on the third day, before the sun on the fourth:')
Q(darwin('Genesis', 1, 11, 12))
Q(darwin('Genesis', 1, 14, 16))
P('No fruit tree grew before the sun on any evolutionary timeline. When the text and the theory disagree, the episode changes the text.')

H('IV', 'No Death Before Sin')
P('Evolution needs billions of years of death before man. But God called His finished creation "very good," and He gave every beast green plants for food:')
Q(darwin('Genesis', 1, 30, 31))
P('Darwin\'s footnote: "Before the flood, vegetarianism was in order." Death came into the world through Adam\'s sin, not before it:')
Q(darwin('Romans', 5, 12))
P('See ' + BC('adam-eve', 'What The Garden Says') + ', section III.')

H('V', '"Then I Just Wouldn\'t Believe The Bible"')
P('Malcolm Collins says,')
Q(bc('literally ignoring what, what the Bible says in favor of what your Sunday school teacher said.', 'Malcolm Collins'))
P('of young earth creationists, and he says what he would do if someone showed him the Bible really meant six days:')
Q(bc('But then I just wouldn’t believe the Bible because this is, like, easily observably wrong', 'Malcolm Collins'))
P('This is the truth of the matter. The episode is not led by the text. It is led by what Malcolm Collins already believes, and the Bible is kept only so long as it can be made to agree. But faith takes God at His word about what no man saw:')
Q(rendering('', 'Hebrews', 11, 3))
Q(darwin('Romans', 3, 4))
Q(rendering('', 'Job', 38, 4))
P('See ' + A('kenham', 'Ken Ham is Full of Hog') + ', ' + BC('genesis-numbers', 'The Flood Was Real') + ', and ' + BC('cartoon', 'Teach Them Diligently') + ', section V.')

finish('evolution', 'Six Days: Based Camp on Evolution and Genesis', 'Six Days',
       'Based Camp Says Evolution Proves Genesis')
