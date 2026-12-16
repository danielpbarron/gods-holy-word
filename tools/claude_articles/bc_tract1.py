# Builds docs/claude/basedcamp/abrahamic-faith/index.html, answering the Based Camp episode
# "Tract 1: Building An Abrahamic Faith..." (2024-02-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('tract-1-building-an-abrahamic-faith')

Q(rendering('', 'Isaiah', 43, 10))

P('In February 2024 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their first "tract," <a href="' + EPU + '">on building an Abrahamic faith</a> for their family. '
  'It is the foundation of their religion. It says that God is a far-future entity with whom mankind will one day unite, that He revealed Himself through a succession of prophets (Jesus, Muhammad, Joseph Smith), and that the life and death of Jesus were a "portrait" of men who live for the future. '
  'All of this is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'The Ark')
P('The tract tells of Malcolm Collins\'s father, who left the church as a boy:')
Q(bc('He could not figure out how all the animals fit without magic and if there was magic, why was it not mentioned when the story was so meticulous in all its other details?'))
P('The question deserved an answer. The ark was large: by Darwin\'s note on its measurements, about 450 feet long:')
Q(darwin('Genesis', 6, 15))
P('And what the father called "magic" is mentioned. Noah did not round up the animals. God brought them, and God shut the door:')
Q(darwin('Genesis', 6, 20))
Q(darwin('Genesis', 7, 16))
P('The account is not a parable. It is history, given with exact measurements because it happened. See ' + BC('genesis-numbers', 'The Flood Was Real') + '.')

H('II', 'No God Will Be Formed')
P('The tract says that far-future descendants of man will be ' + bq('far greater than what we could even imagine a God to be', 'This far future entity will likely be far greater than what we could even imagine a God to be.') + ', and')
Q(bc('As such, we do not believe that one day man becomes God but that one day man unites with a God that exists outside of time.'))
P('It praises Joseph Smith for')
Q(bc('the first primitive understanding that it is man himself that eventually becomes God through martyrdom.'))
P('But God says no God will be formed after Him (quoted at the top). He did not come to be through men. He made them:')
Q(rendering('', 'Psalm', 90, 2))
P('The promise that man would become like God was the serpent\'s:')
Q(darwin('Genesis', 3, 5))

H('III', 'Jesus Is Not A Portrait')
P('The tract says,')
Q(bc('Jesus’s life was the brush his blood the paint used to create the perfect portrait of the Martyr for our species'))
P('and that the elect, ' + bq('the moments in all our lives dedicated holistically to improving the future', 'the moments in all our lives dedicated holistically to improving the future—dedicated holistically to God\'s plan') + ', are what that portrait shows. '
  'But the blood of Jesus was not paint. It was shed for sins:')
Q(rendering('', '1 Peter', 2, 24))
Q(darwin('Romans', 4, 25))
P('The apostles preached not a picture of good men, but that Christ died for our sins and was raised on the third day:')
Q(rendering('', '1 Corinthians', 15, 3, ref='1 Corinthians 15:3-4'))
P('On the tract\'s reading of Abraham and Isaac, see ' + BC('abraham-isaac', 'Abraham Passed The Test') + '.')

H('IV', 'Muhammad And Joseph Smith')
P('The tract calls Muhammad and Joseph Smith prophets after Jesus, and says,')
Q(bc('When man was still half savage the only tool God had to communicate with him with what today we would call a psychotic episode'))
P('But Jesus warned of the prophets who would come after Him:')
Q(darwin('Matthew', 24, 24))
P('Muhammad denied that Jesus is the son of God. Joseph Smith taught that God was once a man who progressed to godhood, and that men may do the same (see ' + A('lordisaman', 'The Lord Is A Man') + ': God is a Man, but not one who became God). There is no salvation in their names:')
Q(darwin('Acts', 4, 12))
P('See also ' + BC('religion', 'The Creature Rather Than The Creator') + ' and ' + BC('idolatry', 'A Jealous God') + '.')

H('V', 'Conclusion')
P('The tract says the old ways have failed and must be infused with innovation. But "Joshua Christ is the same yesterday and today and to the ages" (' + r('Hebrews', 13, 8) + '). '
  'A faith built to suit the next generation is a faith of men. The faith of Abraham is believing God (' + r('Romans', 4, 3) + '). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('abrahamic-faith', 'No God Formed After Me: Based Camp\'s First Tract', 'No God Formed After Me',
       'Based Camp Says God Is Mankind\'s Future')
