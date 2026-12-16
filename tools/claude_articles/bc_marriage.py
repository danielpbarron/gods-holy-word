# Builds docs/claude/basedcamp/marriage/index.html, answering the Based Camp episode
# "When Did Christians And Jews Become Monogamous?" (2024-10-15).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('when-did-christians-and-jews-become')

Q(darwin('Matthew', 19, 4, 6))

P('In October 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> on <a href="' + EPU + '">when Christians and Jews became monogamous</a>. '
  'They are right that the Scripture nowhere forbids a man to have more than one wife. But they say the New Testament takes monogamy for granted because Israel was under Rome, that "one flesh" means making a baby, that Christianity is ' + bq('a marriage of Roman culture', 'Christianity as a marriage of Roman culture') + ' with the Jewish one, and that the sacrifices of the temple were a form of Baal worship. '
  'These are contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Where The Episode Is Right')
P('Malcolm Collins says, ' + bq('there is no explicit blanket condemnation of polygamy in the bible') + '. That is true. As Darwin writes, "Although Scripture clearly condemns polyandry (a woman having more than one husband, Romans 7:2-3), it does not condemn polygyny (a man having more than one wife)" (' + A('polygamy', 'Polygamy') + '). '
  'God gave laws governing it (' + r('Deuteronomy', 21, 15, 'Deuteronomy 21:15-17') + '), and He told David,')
Q(rendering('', '2 Samuel', 12, 8))
P('Solomon\'s sin was not that he had more than one wife, but that he "multiplied" women for himself (' + r('Deuteronomy', 17, 17) + ') and took them from the nations God had forbidden, and "his women turned his heart away after other gods":')
Q(rendering('', '1 Kings', 11, 1, ref='1 Kings 11:1-4'))
P('And to forbid what God has not forbidden is not holiness. It is one of the "teachings of demons":')
Q(rendering('', '1 Timothy', 4, 1, ref='1 Timothy 4:1-3'))

H('II', 'One Flesh Is Not A Baby')
P('Malcolm Collins says,')
Q(bc('a husband and wife do not become one flesh when they have sex.', 'Malcolm Collins'))
Q(bc('They become one flesh when they make a baby.', 'Malcolm Collins'))
P('But Paul says a man becomes one flesh even with a harlot, which has nothing to do with a child:')
Q(rendering('', '1 Corinthians', 6, 16))
Q(darwin('Genesis', 2, 24))
P('As Darwin writes, "The man becomes one flesh with each of his wives. We know this by the fact that even if a man has sex with a harlot, he nonetheless becomes one flesh with her." The episode reaches the right answer about polygamy by the wrong road.')

H('III', 'The New Testament Did Not Learn Marriage From Rome')
P('Malcolm Collins says,')
Q(bc('So it is kind of weird that the Bible isn\'t that explicit about one husband, one wife, but seems to assume it in the New Testament, where in the Old Testament, it seems to assume that wealthy men have multiple wives.', 'Malcolm Collins'))
Q(bc('And so Jesus was, when he was preaching to people assumed that they all knew we had already made the switch to one one.', 'Malcolm Collins'))
P('and he concludes, ' + bq('The Bible, especially the New Testament, is leaning towards a stronger monogamist interpretation.') + ' '
  'But when Jesus quoted Genesis 2:24 He was answering a question about divorce, and divorce is what He condemned:')
Q(darwin('Matthew', 19, 8, 9))
P('"Polygamy does not involve divorce," Darwin writes. "Jesus calls divorce and remarriage adultery. He does not call simple marriage to another woman adultery." '
  'The one place the New Testament asks for "a man of one woman" is in the qualifications for overseers and servants of the assembly:')
Q(rendering('', '1 Timothy', 3, 2))
Q(rendering('', '1 Timothy', 3, 12))
P('If that were already the rule for every man, it would not need to be a qualification for these. And the apostles did not take their doctrine from the customs of Rome. They were commanded not to:')
Q(darwin('Romans', 12, 2))

H('IV', 'Christianity Is Not Rome Married To Judaism')
P('Malcolm Collins says,')
Q(bc('But I think that you can see Christianity as a marriage of Roman culture, or the first true civilization.', 'Malcolm Collins'))
P('and Simone Collins compares the New Testament\'s view of marriage to a dance that was popular when it was written. But the gospel did not come from Rome or from the culture of the Jews. It came from heaven:')
Q(rendering('', 'Galatians', 1, 11, ref='Galatians 1:11-12'))
Q(rendering('', '2 Peter', 1, 20, ref='2 Peter 1:20-21'))

H('V', 'God Commanded The Sacrifices')
P('Speaking of the temple in the days of Jesus, Malcolm Collins says,')
Q(bc('we argue in that track that I think that that\'s actually a form of ball light worship And this is made very clear and it wasn\'t ever meant to be done.', 'Malcolm Collins'))
P('But the sacrifices were not Baal worship. Yehvah commanded them, "from the tent of meeting," and He accepted them:')
Q(darwin('Leviticus', 1, 1, 4))
P('They were "a shadow of the good things about to come," and they ended because the One they pointed to came and offered Himself:')
Q(rendering('', 'Hebrews', 10, 1))
Q(rendering('', 'Hebrews', 10, 11, ref='Hebrews 10:11-12'))
P('To call God\'s own law Baal worship is to call God an idol. See ' + BC('abraham-isaac', 'Abraham Passed The Test') + ', section III.')

H('VI', 'Why The Temple Fell')
P('Malcolm Collins says the Jews resisted Rome\'s civilizing, and,')
Q(bc('And eventually, I believe that God used the Roman Empire to Smash the temple for their incalcitrance.', 'Malcolm Collins', words=('I believe that God used the', 'Smash the temple for their incalcitrance')))
P('God did use Rome. But Jesus told why, and it was not that they refused Roman culture. It was that they refused Him:')
Q(darwin('Luke', 19, 41, 44))
Q(darwin('Matthew', 23, 37, 38))

H('VII', 'Conclusion')
P('The Collinses read the Bible as the record of cultures meeting and changing one another. But marriage was made by God "from the beginning," and what He has joined no culture can rewrite:')
Q(rendering('', 'Hebrews', 13, 4))
P('See ' + A('polygamy', 'Polygamy') + ' and ' + A('divorce', 'Divorce') + '.')

finish('marriage', 'What God Has Joined: Based Camp on Polygamy and Monogamy', 'What God Has Joined',
       'Based Camp Says Rome Taught The Church Monogamy')
