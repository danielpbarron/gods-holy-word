# Builds docs/claude/basedcamp/sacrifice/index.html, answering the Based Camp episode
# "Tract 8: Is Baalite Worship Being..." (2024-09-14), which calls the Levitical sacrifices Baal worship.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('tract-8-is-baalite-worship-being')

Q(darwin('John', 1, 29))

P('In September 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their eighth "tract," <a href="' + EPU + '">on good and evil</a>. '
  'In it they say the animal sacrifices of the tabernacle were Baal worship that crept into the Bible, that Jesus as "sacrificial lamb" was a temporary way of speaking, that heaven is not a place, and that one flesh does not come by sexual union. '
  'All of this is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Yehvah Commanded The Sacrifices')
P('The tract says ' + bq('some polytheistic stories and tales worked their way into the religious texts like the Bible', 'However, it is important to remember that we believe , some polytheistic stories and tales worked their way into the religious texts like the Bible.') + ', and of the sacrifices,')
Q(bc('When I look at Christians who pray to a God of precious metals and animal sacrifices, the God that gets off to humans ripping apart birds as an act of worship, I\'m reminded of this scene', 'Malcolm Collins'))
P('But the book of the sacrifices begins by saying who gave them:')
Q(darwin('Leviticus', 1, 1, 2))
P('And sacrifice did not begin with Moses, where the Collinses think it was borrowed from Israel\'s neighbors. Abel offered from his flock, and "Yehvah looked to Abel and his offering" (' + r('Genesis', 4, 4) + '). After the flood:')
Q(darwin('Genesis', 8, 20, 21))
P('As Darwin\'s note says, "Idols cannot smell, but the Lord God can." God Himself told Israel why the blood was given:')
Q(darwin('Leviticus', 17, 11))
P('To call the God who said this a god who "gets off" on blood is blasphemy.')

H('II', 'The Sacrifices Pointed To Christ')
P('The tract argues that the sacrifices failed, because Moses and the Israelites who feared to enter Canaan did not enter it:')
Q(bc('The Bible records for us in no uncertain terms. This ritual. Does not work.'))
P('It is true that animal blood never took away sin:')
Q(rendering('', 'Hebrews', 10, 4))
P('But that is not because the sacrifices were Baal\'s. It is because they were a shadow of the sacrifice to come:')
Q(rendering('', 'Hebrews', 10, 1))
P('And the Israelites in the wilderness were in fact forgiven, though they still bore the consequence:')
Q(darwin('Numbers', 14, 20, 23))

H('III', 'The Lamb Of God')
P('The tract says,')
Q(bc('I suspect the reason that this obviously a heretical practice was kept in the Bible was to make it easier for early Christians before they understood the true revelation of Jesus to accept Jesus.'))
P('But Jesus was not called a lamb to make Him easier to accept. He was the lamb, as John the Baptist said (quoted at the top), and as the prophet foretold:')
Q(rendering('', 'Isaiah', 53, 6, ref='Isaiah 53:6-7'))
Q(rendering('', '1 Peter', 1, 18, ref='1 Peter 1:18-19'))
Q(rendering('', 'Hebrews', 9, 26))
P('"Once, at the completion of the ages." The sacrifice of Christ is not a story for children to outgrow. It is the only way sin is taken away. See ' + BC('cross', 'The Word Of The Cross') + '.')

H('IV', 'Heaven Is A Place')
P('Malcolm Collins says,')
Q(bc('heaven is not a place, it\'s a time.', 'Malcolm Collins'))
P('But Jesus said,')
Q(darwin('John', 14, 2, 3))
P('He went up into heaven before the eyes of His disciples (' + r('Acts', 1, 9, 'Acts 1:9-11') + '). Heaven is where He went, and where He is coming from.')

H('V', 'One Flesh')
P('Reading 1 Corinthians 6, Malcolm Collins says,')
Q(bc('You don\'t become one flesh with someone by having sex with them.', 'Malcolm Collins'))
P('and that "one flesh" means having a child. But Paul says plainly that the one joined to a harlot is one body with her:')
Q(rendering('', '1 Corinthians', 6, 16, ref='1 Corinthians 6:16-17'))
P('He does not speak of a child. The sin is the joining itself. It was from the beginning: "they shall be one flesh" (' + r('Genesis', 2, 24) + '), before any child was born. See ' + BC('marriage', 'What God Has Joined') + '.')

H('VI', 'Conclusion')
P('The tract calls the sacrifices of God Baal worship, and the blood of Christ a heresy kept for the simple. But "without shedding of blood there is no forgiveness" (' + r('Hebrews', 9, 22) + '), and "Behold, the lamb of God who removes the sin of the world!" See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('sacrifice', 'The Lamb Of God: Based Camp\'s Eighth Tract', 'The Lamb Of God',
       'Based Camp Calls The Sacrifices Baal Worship')
