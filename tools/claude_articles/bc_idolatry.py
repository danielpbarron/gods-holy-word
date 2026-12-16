# Builds docs/claude/basedcamp/idolatry/index.html, answering the Based Camp episode
# "Tract 4: Idolatry Is Worse Than Murder" (2024-03-08).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('tract-4-idolatry-is-worse-than-murder')

Q(darwin('Exodus', 34, 14))

P('In March 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their fourth "tract," <a href="' + EPU + '">"Idolatry Is Worse Than Murder."</a> '
  'They are right that God hates idolatry, that bowing to images of Jesus is idolatry, and that men who sell access to God for gold serve themselves and not Him. '
  'But they say God is not capable of jealousy, that He spoke through Zoroaster and Muhammad, and that man cannot have a relationship with God and must pray instead to his own distant descendants. That last is idolatry itself. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Where The Episode Is Right')
P('The tract says of the Second Council of Nicaea, which approved the veneration of images,')
Q(bc('Images of Jesus were popular amongst the laity and many argued, having images of Jesus was just affirming your love for him. If God did not want us doing that he would have explicitly told us something like, “thou shalt not make unto thee any graven image”.'))
P('That is right. God said,')
Q(darwin('Exodus', 20, 4, 6))
P('Israel at Sinai also claimed to be worshiping the God who brought them out of Egypt when they bowed to the calf (' + r('Exodus', 32, 4, 'Exodus 32:4-5') + '). God called it a great sin (' + r('Exodus', 32, 31) + '). '
  'The tract is also right that men who make godliness a means of gain are not servants of God:')
Q(rendering('', '1 Timothy', 6, 5, ref='1 Timothy 6:5-6'))

H('II', 'God Is Jealous')
P('But the tract says,')
Q(bc('God is not the type of petty entity capable of offense or jealousy—if he has given us a commandment he has given it to us for our own benefit—and only for our own benefit.'))
P('God says the opposite in the very commandment the tract quotes: "I am Yehvah your Gods, a jealous God." His name is "Jealous" (quoted at the top). As Darwin\'s note on Exodus 20:5 says, "God owns everything," "When His jealousy is provoked, it results in wrath." '
  'His jealousy is not petty. It is right, because all things are His and were made for Him (' + r('Romans', 11, 36) + '). Idolatry is not first a harm a man does to himself. It is robbing God of the glory that belongs to Him alone:')
Q(rendering('', 'Isaiah', 42, 8))

H('III', '"Zohar, Moses, Jesus, Or Mohamad"')
P('The tract says that God has revealed a succession of prophets,')
Q(bc('whether it was Zohar, Moses, Jesus, or Mohamad'))
P('and that ' + bq('man\'s capacity for understanding him increases over time', 'God delivers his revelation through a succession of prophets because man\'s capacity for understanding him increases over time.') + '. '
  'But Jesus is not one prophet in a series, to be followed by a better one. He is the son, through whom God has spoken last:')
Q(rendering('', 'Hebrews', 1, 1, ref='Hebrews 1:1-2'))
P('Muhammad denied that Jesus is the son of God and that He died on the cross. Whoever preaches another gospel than the one the apostles preached is accursed (' + r('Galatians', 1, 8, 'Galatians 1:8-9') + '). See ' + BC('religion', 'The Creature Rather Than The Creator') + ', section III.')

H('IV', 'God Is A Man')
P('The tract says,')
Q(bc('Bronze Age pastoralists did not have the capacity to spread the message of anything other than an anthropomorphised God combined with mystical hudu.'))
P('But God did not describe Himself as a man because shepherds could not understand anything else. He is a Man:')
Q(darwin('Exodus', 15, 3))
P('See ' + A('lordisaman', 'The Lord Is A Man') + '. God made man in His own image and likeness (' + r('Genesis', 1, 26) + '). And the son, who is in the bosom of the father, has made Him known:')
Q(darwin('John', 1, 18))
Q(darwin('John', 14, 9))

H('V', 'Praying To Descendants Is Idolatry')
P('The tract says,')
Q(bc('Man as he exists now can not have a relationship with God.'))
P('and')
Q(bc('This is why when we tell our children to pray to supernatural agents we tell them to pray to their distant descendants.'))
P('The tract defines idolatry as making something that is not God and drawing near to it in His place. That is exactly what praying to one\'s descendants is. Jesus taught His disciples to pray to the father:')
Q(darwin('Matthew', 6, 9))
P('and He said,')
Q(darwin('Matthew', 4, 10))
P('A man cannot know God by imagining Him. That much the tract has right. But God has not left man to imagine. He has made Himself known in His son, and eternal life is to know Him:')
Q(darwin('John', 17, 3))
P('See also ' + BC('prophets', 'One Way') + ', section V.')

H('VI', 'Conclusion')
P('The tract ends, "What is commanded of us is industry, fecundity, and austerity." But what God commands is this: "that we should believe in the name of his son Joshua Christ, and love one another" (' + r('1 John', 3, 23) + '). '
  'Idolatry is worse than murder, and so is every sin, in that the wages of each is death (' + r('Romans', 6, 23) + '). The only escape is the one God gave. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('idolatry', 'A Jealous God: Based Camp on Idolatry', 'A Jealous God',
       'Based Camp Says God Is Not Capable Of Jealousy')
