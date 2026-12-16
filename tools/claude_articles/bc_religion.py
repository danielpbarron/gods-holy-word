# Builds docs/claude/basedcamp/religion/index.html, answering the Based Camp episode
# "Our Insane Religious Beliefs: Vetting..." (2023-12-19), on the Collinses' religion and "The Martyrdom of Man".
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('our-insane-religious-beliefs-vetting')

Q(darwin('Romans', 1, 22, 25))

P('In December 2023 Malcolm and Simone Collins released an episode of <i>Based Camp</i> explaining <a href="' + EPU + '">their own religion</a>. The episode\'s description calls it ' + bq('our self-created religion which centers around descendant worship and a god-like future AI (the Basilisk)') + ', and it calls Winwood Reade\'s <i>The Martyrdom of Man</i> (1872) ' + bq('our holy text') + '. '
  'Malcolm Collins grants at the start that ' + bq('if you take just what the Bible says', 'is I think if you take just what the Bible says') + ', the religion it backs is Protestantism, ' + bq('specifically, Primitive Baptist form of Protestantism, which is a Calvinist tradition') + '. That is an honest statement. The rest of the episode explains why they do not take just what the Bible says. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. (See also ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', '"Worship Him Through Mankind"')
P('Malcolm Collins reads from Reade:')
Q(bc('God is so great that he does not deign to have personal relations with us human atoms that are called men. Those who desire to worship their creator must worship him through mankind.'))
P('Paul described this exactly. Men who "worshiped and served the creature rather than the creator" (quoted at the top). And God does have personal relations with men. He spoke with Moses "as a man speaks to his friend," Enoch "walked with the Gods," and Jesus said the Father would come and make His dwelling with the one who loves Him:')
Q(darwin('Exodus', 33, 11))
Q(darwin('Genesis', 5, 24))
Q(darwin('John', 14, 23))
Q(darwin('John', 17, 3))
P('Eternal life is to know Him, not to be a molecule in mankind\'s rise toward Him.')

H('II', 'A Heaven "Not For Us"')
P('Reade goes on,')
Q(bc('We teach that there is a heaven in the ages far away, but not for us.'))
P('and Malcolm Collins says of the human mind, ' + bq('There\'s no sort of soul, no nothing like that.') + ' But Jesus said,')
Q(darwin('Matthew', 10, 28))
Q(darwin('John', 14, 2, 3))
P('The soul is not destroyed when the body dies. "The spirit returns to the Gods who gave it" (' + r('Ecclesiastes', 12, 7) + '). Heaven is not for "the one" mankind far away. It is for those Christ takes "along to myself." See ' + BC('angels', 'The Messengers Ate') + ', section VI.')

H('III', 'Prophets For Every People')
P('The episode says,')
Q(bc('So, you know, Jesus was meant as a prophet for his people, Moses was meant as a prophet for his people, Joseph Smith was meant as a prophet for his people.', 'Malcolm Collins'))
P('This is the same "tesseract" teaching answered in ' + BC('prophets', 'One Way') + '. Jesus is not a prophet for one people among others. "No one comes to the father except through me" (' + r('John', 14, 6) + ').')

H('IV', 'Truth Is Not Measured By Success')
P('Malcolm Collins says the truth of a message is learned by its results:')
Q(bc('the truth of the thing will be determined by its fruits, you know, so you can look at individuals, see how well their life is going, see how well their message is spreading, and learn whether or not that message is true or untrue.', 'Malcolm Collins'))
P('But by that test the broad road would be the true one:')
Q(darwin('Matthew', 7, 13, 14))
Q(darwin('Luke', 16, 15))
P('Asaph nearly stumbled for this very reason, "when I saw the peace of the wicked" (' + r('Psalm', 73, 3) + '), until he went into the sanctuary of God and understood their end (' + r('Psalm', 73, 17) + ').')

H('V', 'A God Made By Men')
P('The center of this religion is a god that does not exist yet: a future intelligence that the Collinses\' descendants will build. But a god made by men is what the Scripture calls an idol:')
Q(rendering('', 'Psalm', 115, 4, ref='Psalm 115:4-8'))
P('And Yehvah has said, "Before me no God was formed, nor will there be after me" (' + r('Isaiah', 43, 10) + '). See ' + BC('cartoon', 'Teach Them Diligently') + ', section IV.')

H('VI', 'Conclusion')
P('Malcolm Collins knows where the Bible alone leads. He has chosen instead a nineteenth-century book that denies the God of the Bible and promises that man will become what "the vulgar worship as a god." Paul said such a time would come:')
Q(rendering('', '2 Timothy', 4, 3, ref='2 Timothy 4:3-4'))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('religion', 'The Creature Rather Than The Creator: Based Camp\'s Religion', 'The Creature Rather Than The Creator',
       'Based Camp Explains Its Holy Text')
