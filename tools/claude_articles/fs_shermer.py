# Builds docs/claude/fallenstate/michael-shermer/index.html, answering The Fallen State episode
# "Atheist Michael Shermer Joins Jesse! (#173)" (2020-05-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('173')
CAUSE = '<a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, section I</a>'

Q(S('Psalms', 14, 1))

P('In May 2020 Jesse Lee Peterson had Dr. Michael Shermer, publisher of <i>Skeptic</i> magazine, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 173</a>). '
  'Shermer says he was a Christian for seven years before becoming an atheist. He says there is no God, no Satan, no soul, and no fallen state, that God and religion were invented to make men cooperate, that we are born with a sense of right and wrong, that Jesus would have accepted homosexuals, and that a husband being head of his wife is a barbaric idea. '
  'Peterson\'s own doctrines, including his answer here that God only allows suffering, are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"There Is No God"')
P('Shermer says, ' + fq('I don\'t believe in God, that\'s it.') + ' He gives his reason:')
Q(fs('Why would innocent children be, you know, felled by cancer, by hurricanes and tsunamis? And why would God allow that? Well, maybe he can\'t. Maybe he\'s just not omniscient.', 'Michael Shermer'))
Q(fs('In my opinion, there is no good answer other than, well, there\'s no God and just stuff happens. You know, bad things happen and there is no God to stop it or make it. God doesn\'t make it happen. God doesn\'t let it happen. There is no God.', 'Michael Shermer'))
P('The question assumes that there are innocent people and that God owes them a painless life. But ' + sq('all sinned', 'Romans', 5, 12) + '. When men asked Jesus about eighteen killed by a falling tower, He did not say they were worse than others, and He did not say God was absent:')
Q(darwin('Luke', 13, 4, 5))
P('And nothing just happens. God says,')
Q(S('Isaiah', 45, 7))
P('"If there is evil in a city, has not Yehvah done it?" (' + r('Amos', 3, 6) + '). The man who demands that God explain Himself is answered: "Yet indeed, O man, who are you who answers back to the God?" (' + r('Romans', 9, 20) + '). See ' + CAUSE + ', where Darwin writes on God as the cause of all things.')

H('II', '"The Arguments For God\'s Existence"')
P('Shermer says, ' + fq('I think the arguments for God\'s existence are not as good as the counter arguments.') + ' and he does not think God is needed for ' + fq('the creation of the universe or why there\'s something rather than nothing or the origins of morality or consciousness') + '. But God does not offer Himself as the conclusion of an argument. He says that every man already knows:')
Q(S('Romans', 1, 20))
P('The Scripture begins, ' + sq('In the beginning Gods, he created the heavens and the earth.', 'Genesis', 1, 1) + ' It does not argue for Him. And ' + sq('he who comes to the God must believe that he is', 'Hebrews', 11, 6) + '.')

H('III', '"Invented Ideas"')
P('Of God and of government Shermer says,')
Q(fs('I\'m arguing that these were both invented ideas to get people to be more cooperative, more pro-social, follow the rules, quit being a free rider, a cheater, a bully, a criminal', 'Michael Shermer'))
P('and he says morals come ' + fq('from our our internal nature that we\'re born with a sense of right and wrong') + '. He is nearer the truth than he knows. Men who have never heard the law ' + sq('show the work of the law written on their hearts, their conscience bearing witness', 'Romans', 2, 14, 15) + '. But a law written on the heart has a writer. And that same heart is no ' + fq('better angel', 'better angel') + ': ' + sq('The heart is more deceitful than all things, and it is incurable.', 'Jeremiah', 17, 9) + ' Shermer puts it down to ' + fq('our evolutionary nature') + ', but the man was formed by God from the dust (' + r('Genesis', 2, 7) + ').')

H('IV', '"There\'s No Fallen State"')
P('Shermer says, ' + fq('No, there\'s no fallen state because you\'re premised that God created us.') + ' and ' + fq('Oh, well, I don\'t believe in Satan.') + ' But the fall explains what he sees in every man, the cheater and the bully he speaks of:')
Q(S('Romans', 5, 12))
P('David says, ' + sq('Behold, I was brought forth in iniquity, and in sin my mother conceived me.', 'Psalms', 51, 5) + '')

H('V', '"There\'s No Soul"')
P('Shermer says,')
Q(fs('I think there is no mind There\'s just brain. There\'s no soul. There\'s just body.', 'Michael Shermer'))
P('But Jesus said,')
Q(S('Matthew', 10, 28))
P('Asked whether he would go to heaven if it exists, Shermer says, ' + fq('I think so.') + ' But ' + sq('he who does not believe has already been condemned', 'John', 3, 18) + ', and the unbelieving have their part ' + sq('in the lake that burns with fire and brimstone', 'Revelation', 21, 8) + '. See ' + A('hell', 'Hell') + '.')

H('VI', '"Jesus Would Have Been Totally Accepting"')
P('Of homosexuals Shermer says, ' + fq('Jesus would accept these people.') + ' and ' + fq('In my opinion, Jesus would have been totally accepting.') + ' and,')
Q(fs('Jesus did not judge people for who they are. He said, he judged people by what they did.', 'Michael Shermer'))
P('Jesus does judge men by what they do, and this is something men do. He said the world hates Him ' + sq('because I testify about it that its works are evil', 'John', 7, 7) + '. To the woman taken in adultery He said, ' + sq('Go and from now on sin no more.', 'John', 8, 11) + ' And His word to all is, ' + sq('unless you repent, you will all likewise perish', 'Luke', 13, 3) + '. Jesus is God, and it is His law that says a man shall not lie with a male (' + r('Leviticus', 18, 22) + '). See ' + A('homosexuality', 'Homosexuality &amp; Marriage') + '.')

H('VII', '"A Religious Barbaric Idea"')
P('Asked whether he is the head of his wife, Shermer says, ' + fq('No, there\'s no head.') + ' and ' + fq('There\'s no hierarchy.') + ' Of the husband as head he says,')
Q(fs('That\'s such a religious barbaric idea.', 'Michael Shermer'))
P('It is God\'s idea: ' + sq('the head of every man is the Christ, and head of a woman is the man, and Christ\'s head is the God', '1 Corinthians', 11, 3) + '. Christ Himself has a head.')

H('VIII', 'Conclusion')
P('Shermer cannot believe in a God who would let a child die, so he believes that there is no God, no soul, no fall, and no head. But the things that are made leave him without excuse, and the fool who says in his heart that there is no God is not speaking from his reason. "They are corrupt. They have done abominable deeds."')

finish('michael-shermer', 'The Fool Has Said In His Heart: Michael Shermer On The Fallen State', 'The Fool Has Said In His Heart',
       'The False Teaching Of Michael Shermer')
