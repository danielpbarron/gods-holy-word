# Builds docs/claude/basedcamp/prophets/index.html, answering the Based Camp episode
# "Avoiding Hippy Nonsense When Searching..." (2023-12-29): the "tesseract" model of God and future prophets.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('avoiding-hippy-nonsense-when-searching')

Q(darwin('John', 14, 6))

P('In December 2023 Malcolm and Simone Collins released an episode of <i>Based Camp</i> on <a href="' + EPU + '">avoiding "hippy nonsense"</a> in religion. In it they describe God as a "tesseract," a four-dimensional shape that each religion sees only as a shadow from its own side. '
  'They say God gave a different revelation to each people, that Muhammad and Joseph Smith were probably real prophets, that the Scripture promises more prophets after Christ, and that Christ Himself was a prophet. '
  'Each of these is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Not Many Shadows, One Way')
P('Malcolm Collins explains the "tesseract God":')
Q(bc('So what we\'re saying here when we talk about this, this Tesseract God or whatever, right, is while we believe that different revelations of God have been given to different people for their people for their time period, people of that time period and of that cultural tradition.', 'Malcolm Collins'))
P('and he reads the Quran as saying ' + bq('you get rewarded if you are a Christian for following the Christian scriptures, if you are a Jew for following the Jewish scriptures, and if you are a Muslim for following the Muslim scriptures', 'So, again, this is saying that you get rewarded if you are a Christian for following the Christian scriptures, if you are a Jew for following the Jewish scriptures, and if you are a Muslim for following the Muslim scriptures') + '. '
  'But God has given one name, not many:')
Q(darwin('Acts', 4, 12))
Q(rendering('', '1 John', 5, 11, ref='1 John 5:11-12'))
P('"No one comes to the father except through me." A religion that denies the Son, as Islam does, is not another angle on the same God. It is "the antichrist" (' + r('1 John', 2, 22, '1 John 2:22-23') + '). See ' + BC('cartoon', 'Teach Them Diligently') + ', sections I and VII.')

H('II', 'Is God "Capricious"?')
P('Malcolm Collins gives this reason for believing God sent other prophets to other peoples:')
Q(bc('It would seem very capricious for God to give a message that you needed to know to be saved to people in Ancient Israel and then not have that message spread to people in the Americas for, like, a thousand years.', 'Malcolm Collins'))
P('But that is exactly what God did, and the Scripture says so without apology:')
Q(rendering('', 'Psalm', 147, 19, ref='Psalm 147:19-20'))
Q(darwin('Acts', 14, 16))
Q(darwin('Acts', 17, 30, 31, fix=[('ofthe', 'of the'), ('inrighteousness', 'in righteousness'), ('himfrom', 'him from')]))
P('God is not unjust to show mercy to some and not to others. "I will have mercy on whom I have mercy":')
Q(darwin('Romans', 9, 15, 16))
P('And the way the message reaches the nations is not a new prophet for each people. It is the preaching of the same gospel:')
Q(darwin('Romans', 10, 13, 15))

H('III', 'The Prophets Jesus Sent')
P('Malcolm Collins says the Bible promises prophets after Christ, and he begins with Matthew 23:34, ' + bq('Jesus says, quote, Therefore I am sending you prophets and sages and teachers.') + ' But read the verses that follow. Jesus was speaking of the men Jerusalem would kill in that generation:')
Q(darwin('Matthew', 23, 34, 36))
P('Those were the apostles and prophets of the first century, on whom the church is built (' + r('Ephesians', 2, 20) + '). God "spoke to us in a son" in "the last of these days," and the faith was "once for all delivered to the saints" (' + r('Jude', 1, 3, 'Jude 3') + '):')
Q(rendering('', 'Hebrews', 1, 1, ref='Hebrews 1:1-2'))
P('What Jesus did promise after Him was false prophets:')
Q(darwin('Matthew', 24, 24))
Q(rendering('', '1 John', 4, 1, ref='1 John 4:1-3'))
P('The episode names its prophets:')
Q(bc('So, for example, christ was almost certainly a real prophet. The Jews follow real prophets. Probably Mohammed was a real prophet. Maybe, , the Mormons follow real prophets.'))
P('and it adds that ' + bq('obviously we think that Wyn would read with a real prophet or the most recent real prophet', 'obviously we think that Wyn would read with a real prophet or the most recent real prophet') + ' (Winwood Reade). Muhammad denied that Jesus is the Son of God. Joseph Smith preached "another gospel." And Reade, as the episode quotes him, taught that ' + bq('the supreme power is not a mind, not a force, not a being') + '. '
  'Each one fails the test of 1 John 4, and of Galatians 1:')
Q(rendering('', 'Galatians', 1, 8, ref='Galatians 1:8-9'))
P('See ' + BC('cartoon', 'Teach Them Diligently') + ', section VIII, on Reade.')

H('IV', 'Christ Is More Than A Prophet')
P('"Christ was almost certainly a real prophet," the episode says, as if this were praise. Jesus asked His disciples who He was, and He blessed the answer:')
Q(darwin('Matthew', 16, 16, 17))
P('Flesh and blood did not reveal it to Peter. The Father did. Jesus is the Christ, the Son of the living God, and God blessed unto the ages (' + r('Romans', 9, 5) + ').')

H('V', '"Descendant Worship"')
P('In the middle of the episode Simone Collins says of the Collinses\' distant descendants,')
Q(bc('Totally agreed, and that\'s why we practice descendant worship.', 'Simone Collins'))
P('Whatever she meant by it, God has said who alone is to be worshiped:')
Q(darwin('Exodus', 20, 3, 5))
Q(darwin('Matthew', 4, 10))

H('VI', 'Conclusion')
P('The Collinses say a person comes nearest to God by keeping the conservative form of whatever religion he was born into. But Jesus did not tell the Jews, the most conservative religion of His day, to keep their tradition. He told them, "if you do not believe that I am, you will die in your sins" (' + r('John', 8, 24) + '). '
  'There is one God, one Mediator, and one gospel. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('prophets', 'One Way: Based Camp on the Tesseract God', 'One Way',
       'Based Camp Says Every Religion Is A Shadow Of God')
