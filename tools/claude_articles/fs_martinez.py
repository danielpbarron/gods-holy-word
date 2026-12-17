# Builds docs/claude/fallenstate/miguel-martinez/index.html, answering The Fallen State episode
# "Pastor Miguel Martinez Joins Jesse Lee Peterson! (#444)".
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('444')

Q(darwin('Romans', 5, 12))

P('In March 2026 Jesse Lee Peterson had Pastor Miguel Martinez of First Baptist Church of Norwalk on <i>The Fallen State</i> (<a href="' + EPU + '">episode 444</a>). '
  'Most of the hour is Peterson pressing his teaching that when Adam listened to his wife she became his god and Satan became hers, that every man who listens to a woman suffers, and that children are born in sin because their mother\'s nature is evil. Martinez pushes back from the Scripture, and on most points he is right. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Every Time You Listen To The Woman"')
P('Peterson says,')
Q(fs('And even today, every time the man listen to women, whether it\'s your mother, girlfriend, wife, or even a woman, they suffer.', 'Jesse Lee Peterson'))
P('and he says God told Adam so. But God did not say "every time." He said "because you have listened," of that one act, and the curse fell on the ground:')
Q(darwin('Genesis', 3, 17))
P('Martinez answers that the woman is a "help meet," and that ' + fq('that word is used to describe Yahweh, God Himself, as the help-meet of man.') + ' That is true. The word in Genesis 2:18 ("I will make for him a helper") is the word of Psalm 33:20: "Yehvah. He is our help and our shield." A wife is made to help her husband (' + r('1 Corinthians', 11, 9) + '), and Sarah obeyed Abraham (' + r('1 Peter', 3, 6) + '). But Abraham was also told, "All that Sarah said to you, listen to her voice" (' + r('Genesis', 21, 12) + '). Adam\'s sin was not that he heard his wife. It was that he obeyed her against God\'s command. Martinez says as much: ' + fq('when my wife gives advice that is sound and biblical and in harmony with the revelation of God, which is scripture, the Bible, then I am totally fine with listening to her counsel.') + ' See ' + FS('garland-hunt', 'Let A Woman Learn In Quietness') + ', section III, on Peterson\'s "Satan is the woman\'s god."')

H('II', '"Because The Mother Nature Is Evil"')
P('Peterson asks,')
Q(fs('So the baby born through the woman, which her nature is evil, and so the child is born of sin because the mother nature is evil, right?', 'Jesse Lee Peterson'))
P('Martinez answers, ' + fq('I would say that scripture indicates that that the sinful nature is a paternal thing.') + ' He is right. The Scripture says the sin came in "through one man" (quoted at the top), and "in the Adam all die" (' + r('1 Corinthians', 15, 22) + '). David says, "in sin my mother conceived me" (' + r('Psalms', 51, 5) + '), but that is a confession of his own sinfulness from his beginning, not a teaching that sin comes through the mother alone.')
P('And if sin came through the mother\'s nature, then Christ would have been born in sin. He was "born of a woman" (' + r('Galatians', 4, 4) + '), "the seed" of the woman (' + r('Genesis', 3, 15) + '), and yet "without sin" (' + r('Hebrews', 4, 15) + '). He was born of a virgin. He had a mother, but He had no fallen father. Darwin Fish writes that Jesus\' flesh was the same as ours "minus the sin factor that we all inherit through Adam," because "He had no fallen father" (<a href="../../atc/lordisaman/#viii-the-word-became-flesh-john-1-14">The Lord Is A Man of War, section VIII</a>).')
P('Martinez goes too far the other way when he says ' + fq('the child Christ is conceived in her ex nihilo') + ', out of nothing. He was not made out of nothing in Mary. He is the son of God "who is from David\'s seed according to flesh" (' + r('Romans', 1, 3) + '), and that seed came through Mary.')
P('Peterson also says that when a man forgives his mother, God will ' + fq('take away the mama spirit, the mother nature, and give you back the father spirit') + '. Asked where that is, he says, ' + fq('In the Bible, in Genesis.') + ' It is not in Genesis or anywhere else in the Scripture.')

H('III', '"Mary Was The Only Virtuous Woman"')
P('When Martinez speaks of Ruth, Peterson says,')
Q(fs('Mary was the only virtuous woman.', 'Jesse Lee Peterson'))
P('But Boaz said to Ruth,')
Q(rendering('', 'Ruth', 3, 11))
P('"A virtuous woman, who can find?" (' + r('Proverbs', 31, 10) + ') says she is rare, not that there is only one. "A virtuous woman is the crown of her husband" (' + r('Proverbs', 12, 4) + ').')

H('IV', '"Shut Up, Woman, Go Sit Down"')
P('Peterson says that when Mary found the boy Jesus in the temple,')
Q(fs('And he like, shut up, woman, go sit down.', 'Jesse Lee Peterson'))
P('That is not what happened:')
Q(darwin('Luke', 2, 48, 49))
Q(darwin('Luke', 2, 51))
P('He answered her with a question, and then He went home with His parents "and was subject to them."')

H('V', 'Conclusion')
P('Peterson builds a doctrine on "because you listened to the woman" that the Scripture does not teach, and he adds sayings to Genesis and to Christ that are not there. Martinez answers him from the text: the woman is made to help, sin entered through one man, and Christ, born of a woman, was without sin because He had no fallen father.')

finish('miguel-martinez', 'Through One Man: Pastor Miguel Martinez On The Fallen State', 'Through One Man',
       'Peterson And Martinez On The Woman, The Fall, And The Sinful Nature')
