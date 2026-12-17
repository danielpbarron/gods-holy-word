# Builds docs/claude/fallenstate/satanist/index.html, answering The Fallen State episode
# "Satanist Joseph Rose Joins Jesse! (#373)" (2024-09-13).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('373')

Q(rendering('', 'Psalms', 14, 1))

P('In September 2024 Jesse Lee Peterson had Joseph Rose, a Satanist and the host of a podcast called <i>Hail Satan</i>, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 373</a>). '
  'Rose says he is an atheist, that there is no God, no Satan, no heaven and no hell, that Satan is a good symbol of rebellion against the tyranny of God, and that his morals come from his own sense of what feels right. He believes that men and apes came from a single-celled organism, and he says that to hail Satan is to hail yourself. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"There Is No Gods"')
P('Asked whether he believes in God, in Satan, in heaven or hell, Rose answers "No" to each. Asked who created him, he says, ' + fq('I know that my mother and father created me.') + ' and of his breath, ' + fq('That\'s a pretty inherent biological function of humans.') + ' But Paul said,')
Q(darwin('Acts', 17, 24, 25))
P('The God who made him is "clearly seen" in what He made, "so that they are without excuse" (' + r('Romans', 1, 20) + '). Rose does not lack evidence. He is the man of whom it is written, "The fool has said in his heart, There is no Gods" (quoted at the top).')

H('II', '"We View Satan As Good"')
P('Rose says,')
Q(fs('We view Satan as good, and the character of Satan is sort of the rebel against the tyranny of God in those stories.', 'Joseph Rose'))
P('and of those stories, ' + fq('I don\'t believe that the stories are true stories that happened') + '. But Satan is no story and no symbol. He is "the great dragon... the ancient snake, who is called Devil and Satan, who deceives the whole inhabited world" (' + r('Revelation', 12, 9) + '). Jesus said of him,')
Q(darwin('John', 8, 44))
P('The "rebel against the tyranny of God" was a liar from the beginning. His first words to man were the promise Rose still believes:')
Q(darwin('Genesis', 3, 4, 5))
P('A man may deny that Satan exists and still do his desires, just as Jesus said. And the fire Rose says does not exist "was prepared for the Devil and his messengers" (' + r('Matthew', 25, 41) + '). See ' + A('hell', 'Hell') + ' and ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')

H('III', 'Indulgence And A Man\'s Own Sense')
P('Rose says the Satanic Bible teaches ' + fq('that satan represents indulgence instead of abstinence') + ', and of his morals,')
Q(fs('You start to develop your own sense of what feels right and what feels wrong', 'Joseph Rose'))
P('But "the heart is more deceitful than all things, and it is incurable. Who can know it?" (' + r('Jeremiah', 17, 9) + '), and')
Q(rendering('', 'Proverbs', 14, 12))
P('The indulgences he celebrates have a name in the Scripture:')
Q(rendering('', 'Galatians', 5, 19, ref='Galatians 5:19-21'))

H('IV', '"A Single Celled Organism Somewhere"')
P('Rose says he believes in evolution, that ' + fq('apes and humans share a common ancestor') + ', and of that ancestor,')
Q(fs('Well, originally, it was probably a single celled organism somewhere.', 'Joseph Rose'))
P('His reason is that ' + fq('that seems to be the one we\'re going with right now') + '. But God made each living thing ' + sq('according to its kind', 'Genesis', 1, 24, 27, ref='Genesis 1:25') + ', and man apart from them all: ' + sq('So Gods, he created the man in his image', 'Genesis', 1, 24, 27, ref='Genesis 1:27') + '. ' + sq('there is one flesh of men, and another flesh of beasts', '1 Corinthians', 15, 39) + '. See ' + BC('genesis-numbers', 'The Flood Was Real') + '.')

H('V', '"Hail Thyself"')
P('Asked whom he hails when he says "Hail Satan," Rose says,')
Q(fs('When we are together and doing our big Hail Satans like we like to do sometimes, it\'s all about us.', 'Joseph Rose'))
P('and that the phrase is ' + fq('hail yourself or hail thyself and that\'s really what it\'s all about') + '. This is the oldest religion there is, the one the snake offered: "you will be like Gods." Paul says that in the last days ' + sq('the men will be lovers of self', '2 Timothy', 3, 2) + ', and of such men, ' + sq('whose end is destruction, whose god is the belly, and whose glory is in their shame', 'Philippians', 3, 19) + '.')

H('VI', 'Conclusion')
P('Rose hails a Satan he says is not real and denies a God whose breath he breathes. "Professing to be wise, they became foolish" (' + r('Romans', 1, 22) + '). But the God he denies is the one "himself giving to all life and breath," and the devil he calls a symbol is the father of the lie he believes.')

finish('satanist', 'The Fool Has Said: Satanist Joseph Rose On The Fallen State', 'The Fool Has Said',
       'The False Teaching Of Joseph Rose')
