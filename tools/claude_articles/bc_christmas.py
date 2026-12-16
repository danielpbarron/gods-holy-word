# Builds docs/claude/basedcamp/christmas/index.html, answering the Based Camp episode
# "Christmas Was Not A Pagan Holiday..." (2024-12-11).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('christmas-was-not-a-pagan-holiday')

Q(darwin('John', 4, 23, 24))

P('In December 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> arguing that <a href="' + EPU + '">Christmas was not a pagan holiday</a>: that Christians kept December 25 before any pagan feast of Sol Invictus fell on it, that the Christmas tree came late, and that Santa Claus came from a Christian saint. '
  'Whether or not their history is right, it does not answer the question that matters. The question is not whether Christmas came from pagans, but whether it came from God. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Not Commanded')
P('Malcolm Collins sums up his case:')
Q(bc('So largely what we\'re going to find in this explanation as I go through things is that every one of these practices around Christmas is something that likely developed after the time of Christ, but within Christian communities without much external pagan influence', 'Malcolm Collins'))
P('"After the time of Christ." That is the point. No apostle kept it, and no Scripture commands it. Malcolm Collins even says of the Puritans that when they looked in the Bible, ' + bq('they\'re like this Christmas stuff is not in here', 'And they\'re like this Christmas stuff is not in here') + ', and that ' + bq('they were not crazy', 'What I would say is they were not crazy not to') + '. '
  'They were not. God does not accept worship He did not command, however sincere:')
Q(darwin('Leviticus', 10, 1, 3))
Q(darwin('Deuteronomy', 12, 30, 31, ref='Deuteronomy 12:30-32', fix=[('[32H13:1] ', '')]))
Q(darwin('Matthew', 15, 8, 9))
P('As Darwin writes, "The Lord has not given us the freedom to worship Him any way we choose. Nadab and Abihu learned this the hard way" (' + A('christmas', 'Christmas') + ', section III).')

H('II', '"Do Not Learn The Way Of The Nations"')
P('Malcolm Collins reads Jeremiah 10 and says,')
Q(bc('But if you hear thewhole context, you\'re like, okay, clearly this isn\'t a Christmas tree.', 'Malcolm Collins', words='clearly this isn\'t a Christmas tree.'))
P('because ' + bq('Nobody really assigns powers to a Christmas tree.') + ' It is true that Jeremiah was speaking of idols. But listen to how God describes the custom:')
Q(rendering('', 'Jeremiah', 10, 2, ref='Jeremiah 10:2-4'))
P('"Do not learn the way of the nations." As Darwin asks of these verses, "Do you see any similarity to the idolatry of the past and the idolatry of today?" Idolatry does not need a man to think a tree gives presents. "Most people don\'t realize how subtle and deceptive idolatry can be." The Christ the world celebrates every December, the one the world loves, is not the Christ of the Bible:')
Q(darwin('John', 15, 19))

H('III', 'The Census In Luke')
P('On the trip to Bethlehem, Malcolm Collins says,')
Q(bc('It doesn\'t state that they had to go to their ancestral homes. It states that they had to go to their own town.', 'Malcolm Collins'))
P('But Luke gives the reason Joseph went to Bethlehem, and it was his ancestry:')
Q(darwin('Luke', 2, 1, 5))
P('Joseph lived in Nazareth. He went to "the city of David ... because he was of the house and family of David." And the date of the birth, which Malcolm Collins guesses was January 6, the Scripture does not give, because God did not command it to be kept.')

H('IV', 'Conclusion')
P('Paul wrote to the Galatians, who had turned to observing days and months and seasons,')
Q(rendering('', 'Galatians', 4, 9, ref='Galatians 4:9-11'))
P('The true worshipers worship the Father "in spirit and in truth" (quoted at the top). A feast that men invented, whether pagans or Catholics invented it, is not that. See ' + A('christmas', 'Christmas') + '.')

finish('christmas', 'In Spirit And Truth: Based Camp on Christmas', 'In Spirit And Truth',
       'Based Camp Says Christmas Is Christian, Not Pagan')
