# Builds docs/claude/basedcamp/slavery/index.html, answering the Based Camp episode
# "Ancient vs Biblical Slave Laws: Which..." (2024-10-24).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('ancient-vs-biblical-slave-laws-which')

Q(darwin('Deuteronomy', 4, 8))

P('In October 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> <a href="' + EPU + '">comparing the slave laws of the Bible</a> with those of Sumer, Babylon, Assyria, and Rome. '
  'Much of it is a fair reading. They are right that the Scripture accepts the owning of slaves, and that its laws protected slaves more than the laws of the nations around Israel. As Darwin writes, "Scripture indeed accepts the practice of slavery" (' + A('slavery', 'Slavery') + '). '
  'But the episode grades God\'s law as if it were one human code among others, it calls the Levitical priesthood "not a good system," it says Jesus had ' + bq('a little spasm moment', 'He had a little spasm moment') + ' in the temple, and it says the Bible promoted the same kind of slavery practiced in America. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'God\'s Law Is Not One Code Among Many')
P('Malcolm Collins sets out to learn whether the law of Moses is ' + bq('More moral? Dramatically more moral? Or less moral than its neighboring systems?') + ' and, at the end, says of Roman law, ' + bq('it seems about the moral equivalent to biblical law') + '. '
  'But the law of Moses did not come from Moses. It came from Yehvah, and He is the standard of what is moral, not the student of it. Moses asked, "what great nation has statutes and righteous judgments as all this law" (quoted at the top), and David wrote,')
Q(rendering('', 'Psalm', 19, 7, start='The law'))
P('The law can be compared with Hammurabi\'s to show the difference. It cannot be graded by it.')

H('II', 'Man-Stealing Was Death')
P('Malcolm Collins says,')
Q(bc('the conservatives don\'t want to admit that the bible promoted chattel slavery.', 'Malcolm Collins'))
P('and that the slavery the Bible describes is akin to the slavery of the American South. But the law of Moses made one practice a crime worthy of death: the stealing of men to sell them:')
Q(darwin('Exodus', 21, 16))
Q(darwin('Deuteronomy', 24, 7))
Q(rendering('', '1 Timothy', 1, 9, ref='1 Timothy 1:9-10'))
P('As Darwin writes, "a kidnapper could very well be a slave trader, as he steals men and sells them to others. This is indeed condemned before God." Scripture accepts slavery, but it does not accept every way men came to be slaves.')

H('III', 'The Levitical Law Was God\'s')
P('Reading the law of the man who lies with a slave woman betrothed to another, Malcolm Collins objects that the guilt offering goes ' + bq('to God. To the priest.', 'But to God. To the priest.') + ' and says,')
Q(bc('The Levite system was not a good system. I am not a massive fan of pre Second Temple Destruction Judaism.', 'Malcolm Collins'))
P('But this is the law he was reading, and it is Yehvah who speaks it:')
Q(darwin('Leviticus', 19, 20, 22))
P('The offering was brought "to Yehvah," because the sin was "his sin which he sinned" against God (as David said, "Against you, you only, I have sinned," ' + r('Psalm', 51, 4) + '). To say the system was "not a good system" is to find fault with the One who gave it. See ' + BC('marriage', 'What God Has Joined') + ', section V.')

H('IV', 'Jesus Was Not Having "A Spasm"')
P('The episode goes on,')
Q(bc('And I see why Jesus got angry and flipped over a table. He flipped over a table. He did get angry! He had a spasm! Yeah, he did. He had a little spasm moment.'))
P('Jesus did not overturn the tables because He disliked the law of offerings. He overturned them because men had made His Father\'s house a market, and He did it with zeal, not with a "spasm":')
Q(darwin('John', 2, 15, 17))
Q(darwin('Matthew', 21, 12, 13))
P('"The zeal for your house will consume me." He did no sin (' + r('1 Peter', 2, 22) + '), and His anger was holy.')

H('V', 'Conclusion')
P('The Collinses are more honest than many about what the Bible says on slavery. But they read God\'s law as a good human attempt, better than some and about equal to others. The law of Yehvah is perfect, and the masters of the New Testament were told why they must be just: "knowing that you also have a lord in heavens":')
Q(rendering('', 'Colossians', 4, 1))
P('See ' + A('slavery', 'Slavery') + '.')

finish('slavery', 'The Law Of Yehvah Is Perfect: Based Camp on Slave Laws', 'The Law Of Yehvah Is Perfect',
       'Based Camp Grades God\'s Law Against Hammurabi\'s')
