# Builds docs/claude/basedcamp/amalek/index.html, answering the Based Camp episode
# "Christianity Was Never A Religion..." (2026-05-28), Tract 12: Societal Morality & A Genocidal God.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('christianity-was-never-a-religion')

Q(darwin('Deuteronomy', 32, 39))

P('In May 2026 Malcolm and Simone Collins released a <i>Based Camp</i> episode, "Tract 12: Societal Morality &amp; A Genocidal God" (<a href="' + EPU + '">the episode</a>), on the commands in the Old Testament to destroy whole peoples, infants included. '
  'They are right that God gave those commands and that Saul sinned by sparing Amalek. But they explain God\'s reasons as a calculation of future benefit, they say infants have not sinned, and, worst of all, they say Jesus\' Sermon on the Mount was meant to give the enemies of Christians ' + bq('a false sense of', ('So you’re saying that the New Testament partially exists', 'a false sense of')) + ' security. '
  'All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'Where The Episode Is Right')
P('Malcolm Collins says, ' + bq('The Bible all over the place has God telling people to kill infants.') + ' That is true, and many who call themselves Christians will not say it:')
Q(darwin('1 Samuel', 15, 2, 3))
Q(darwin('1 Samuel', 15, 22, 23))
P('And God does not only command it. He does it. "I kill and I make alive" (quoted at the top). As Darwin writes, "This killing includes even babies, as God says also in Hosea 9:16" (' + A('lordkills', 'THE LORD KILLS') + ').')

H('II', 'God\'s Reasons Are His Own')
P('But the episode explains God\'s commands as a sum of future suffering prevented. Malcolm Collins says, ' + bq('God works in net, right?') + ', and Simone Collins says, ' + bq('the picture that you’re beginning to paint is God was a longtermist', 'Yeah, I mean, the picture that you’re beginning to paint is God was a longtermist') + '. Malcolm Collins even suggests that God was concerned with inherited personality, because ' + bq('huge portions of our personality are inherited') + '. '
  'But God gave His reasons, and they were not these. Amalek was punished for what he did to Israel (1 Samuel 15:2 above). The Canaanites were destroyed for their abominations:')
Q(darwin('Deuteronomy', 20, 16, 18))
Q(darwin('Leviticus', 18, 24, 25))
P('And beneath every reason is God\'s own will, which He owes no man an account of:')
Q(darwin('Romans', 9, 11, 13))
P('See ' + A('godhateseveryone', 'God Hates Everyone') + '.')

H('III', 'Infants Are Not Innocent')
P('Malcolm Collins says,')
Q(bc('Like, if you’re a suckling baby, you have clearly not sinned.', 'Malcolm Collins'))
P('But David said of himself,')
Q(rendering('', 'Psalm', 51, 5, start='Behold'))
Q(rendering('', 'Psalm', 58, 3, start='The wicked'))
P('Every child of Adam is born dead in sin, because "through one man the sin entered into the world, and the death because of the sin" (' + r('Romans', 5, 12) + '). That is why infants die. God does no wrong in taking them. See ' + BC('adam-eve', 'What The Garden Says') + ', section II.')

H('IV', 'Jesus Did Not Deceive')
P('The worst thing in the episode is what it says about the Sermon on the Mount. Malcolm Collins says that if he were God founding a religion, he would have Jesus')
Q(bc('say a bunch of nice stuff that could be interpreted on a surface level reading as being almost comically sycophantic and self-persecutory while making it clear to anyone who’s actually reading with the subtext of what comes immediately after it, “By the way, sometimes you need to on the surface act like this, but behind closed doors or with your ultimate goal being like this other way of acting.”', 'Malcolm Collins', words='say a bunch of nice stuff that could be interpreted on a surface level reading'))
P('Then Simone Collins asks,')
Q(bc('So you’re saying that the New Testament partially exists or that Jesus’ message pars- partially served to give other cultures, antagonistic cultures a false sense of security?', 'Simone Collins', words=('So you’re saying that the New Testament partially exists', 'a false sense of')))
P('and Malcolm Collins answers, "Yes." But Jesus did not preach to deceive the nations. He "opened his mouth and taught" His disciples:')
Q(darwin('Matthew', 5, 1, 2))
Q(darwin('Matthew', 5, 44, 45))
P('And of Him it is written,')
Q(rendering('', '1 Peter', 2, 22, ref='1 Peter 2:22-23'))
P('To say Jesus taught one thing "on the surface" and meant another "behind closed doors" is to call Him a liar, the One who said, "I am the way and the truth and the life" (' + r('John', 14, 6) + ').')

H('V', 'The Sword Belongs To God And The Ruler')
P('Malcolm Collins says that if Christians kept Jesus\' commands, ' + bq('society would just, like, immediately collapse', 'If there was a large community of Christians that, like, absolutely follow these rules exactly as Jesus laid them out, society would just, like, immediately collapse') + '. '
  'But the New Testament itself answers this. The Christian does not avenge himself, because God avenges, and God has given the sword to the ruler:')
Q(darwin('Matthew', 5, 38, 39))
Q(darwin('Romans', 12, 19))
Q(darwin('Romans', 13, 4))
P('There is no secret second teaching. The same God who commanded Israel to destroy Amalek commands the Christian to bless those who curse him, and He keeps vengeance for Himself.')

H('VI', '"Cut It Off"')
P('Malcolm Collins mocks Jesus\' words about the hand and the eye:')
Q(bc('I’ve literally never seen performative morality written more comically than if you accidentally sin, cut your arm off if, if that’s what’s causing you.', 'Malcolm Collins'))
Q(darwin('Matthew', 5, 29, 30))
P('Jesus is not commanding performance. He is saying that hell is so terrible that anything is better than going there, and that no sin is worth keeping at that price. It is not comic. It is the most serious warning a man can hear. See ' + A('hell', 'Hell') + '.')

H('VII', 'Predestination And The Jews')
P('In a note added to the episode, Malcolm Collins says of God\'s knowing Jeremiah before he was formed, ' + bq('If you think that this implies necessary, , predestination, , it doesn’t.') + ' But the Scripture says God foreknew and predestined:')
Q(darwin('Romans', 8, 29, 30))
Q(rendering('', 'Ephesians', 1, 4, ref='Ephesians 1:4-5'))
P('Malcolm Collins also says the Jews are still punished today for not finishing the conquest of Canaan: ' + bq('we do see the Jews still being punished for this by God to this day') + '. But the Scripture says why Israel is hardened, and it is not Canaan. It is Christ:')
Q(darwin('Romans', 11, 7, 8))
Q(rendering('', '1 Thessalonians', 2, 14, ref='1 Thessalonians 2:14-16'))

H('VIII', 'Conclusion')
P('The Collinses are right that God is not the soft god of much modern Christianity. But they have replaced him with another god, a calculating one who speaks in riddles and whose Son said what He did not mean. The true God kills and makes alive, and "so God loved the world" that He gave His Son (' + r('John', 3, 16) + '). See ' + A('lordkills', 'THE LORD KILLS') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('amalek', 'Mercy And The Sword: Based Camp on Amalek and the Sermon on the Mount', 'Mercy And The Sword',
       'Based Camp Says Jesus\' Sermon Was Meant To Deceive')
