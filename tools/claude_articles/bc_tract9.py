# Builds docs/claude/basedcamp/hell/index.html, answering the Based Camp episode
# "Tract 9: A God Of The Gaps Is A God Of Ignorance" (2025-01-24), on the soul, death, and hell.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('tract-9-a-god-of-the-gaps-is-a-god')

Q(darwin('Matthew', 25, 46))

P('In January 2025 Malcolm and Simone Collins released an episode of <i>Based Camp</i> reading their ninth "tract," <a href="' + EPU + '">"A God Of The Gaps Is A God Of Ignorance,"</a> on what happens after death. '
  'It says that there is no soul apart from the body, that no one goes to heaven or hell at death, that the rich man and Lazarus was a story borrowed from Greek myth, that the wicked are annihilated rather than tormented, and that the resurrection will be into a computer simulation. '
  'All of this is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'The Rich Man And Lazarus')
P('Malcolm Collins says Jesus used the Greek word Hades because the story could not work with the Jewish view of death:')
Q(bc('So he needed to use another culture\'s conception of hell to create this story.', 'Malcolm Collins'))
P('But Jesus did not borrow His teaching from the Greeks. He is the truth (' + r('John', 14, 6) + '), and He told what happens to the wicked when they die:')
Q(darwin('Luke', 16, 22, 24))
P('As Darwin\'s note says, "This is the fate of all the wicked when they die." The rich man is conscious, he sees, he speaks, he remembers his brothers, and he is "tormented in this flame." That is not a body in a grave.')

H('II', 'The Soul')
P('On Matthew 10:28, Malcolm Collins says')
Q(bc('the word translated as soul here is psyche, which like the Hebrew nephesh primarily means life or living being.', 'Malcolm Collins'))
P('But read what Jesus said:')
Q(darwin('Matthew', 10, 28))
P('Men can kill the body but are not able to kill the soul. If the soul were only the life of the body, then killing the body would kill it. Jesus says it does not. '
  'That is why Jesus could tell the thief, "today with me you shall be in the paradise" (' + r('Luke', 23, 43) + '), and why Paul could say,')
Q(rendering('', '2 Corinthians', 5, 8))
Q(rendering('', 'Philippians', 1, 23))

H('III', 'Hell Is Eternal Torment')
P('The tract, reading from a magazine article, says,')
Q(bc('The opposite of life is death, not torture. So the punishment is annihilation.'))
P('and')
Q(bc('But the torments of hell were not preached by either Jesus or his original Jewish followers.'))
P('Jesus said the punishment is as eternal as the life: "the same exact word," as Darwin\'s note says, is used for both (quoted at the top). And He said,')
Q(darwin('Mark', 9, 47, 48))
P('Of this, Malcolm Collins says, ' + bq('But notably does not say they do not die.') + '. But "their worm does not end." As Darwin writes, "He says, \'their worm,\' not \'a worm.\' The people in hell have their own personal worm forever" (' + A('hell', 'Hell') + ', section IV). And John saw it:')
Q(rendering('', 'Revelation', 14, 10, ref='Revelation 14:10-11'))
P('"They have no rest day and night." The annihilated have no need of rest. See also ' + BC('devil', 'The Father Of Lies') + ' on the eternal fire "prepared for the Devil and his messengers" (' + r('Matthew', 25, 41) + ').')

H('IV', 'The Resurrection Is Not A Simulation')
P('Malcolm Collins says,')
Q(bc('You die and then millions of years in the future you are brought back in a simulation but from your perspective no time would have passed', 'Malcolm Collins'))
P('and of Job\'s "in my flesh I will see God," ' + bq('Is this not the closest you could have gotten to a super advanced VR simulation if you\'re explaining it to somebody.') + ' '
  'But the resurrection was shown in Jesus, the firstborn from the dead. He was not a simulation:')
Q(darwin('Luke', 24, 39))
P('He ate before them (' + r('Luke', 24, 43) + '). The God who raised Him needs no computer to raise the dead. "Do not marvel at this: because the hour is coming in which all who are in graves shall hear his voice" (' + r('John', 5, 28, 'John 5:28-29') + ').')

H('V', 'Conclusion')
P('The tract says a God of the gaps is a God of ignorance. But the Collinses have filled the gaps in their own knowledge with simulations and future men. "it is appointed to men once to die, and after this judgment" (' + r('Hebrews', 9, 27) + '). '
  'Hell is real, and it is forever. Flee from the wrath to come. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('hell', 'Their Worm Does Not End: Based Camp on Death and Hell', 'Their Worm Does Not End',
       'Based Camp Says Hell Is Annihilation')
