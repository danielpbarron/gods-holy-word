# Builds docs/claude/fallenstate/miguel-martinez/index.html, answering The Fallen State episode
# "Pastor Miguel Martinez Joins Jesse Lee Peterson! (#444)".
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('444')

Q(S('Romans', 1, 3, 4))

P('In March 2026 Jesse Lee Peterson had Pastor Miguel Martinez of <a href="https://firstbaptistnorwalk.org/">First Baptist Church of Norwalk</a>' + site('https://firstbaptistnorwalk.org/', 'The website is that of First Baptist Church of Norwalk, California, and its sermons page lists Miguel Martinez as the preacher of recent sermons. The show\'s page for this episode calls him head pastor of the First Baptist Church of Norwalk.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 444</a>). '
  'Martinez answers Peterson from the Scripture on several points, and on some he is right: sin entered through one man, and Christ is God. But he says the woman is made to stand "toe to toe" with the man, that Christ was conceived in Mary "ex nihilo," and he confesses the creed of the Trinity. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Side By Side, Toe To Toe"')
P('Peterson says a wife is to help with the children and the house. Martinez answers,')
Q(fs('No, but the idea of help mate in Scripture actually has to do with a side by side, toe to toe, a person who is the match, the complement.', 'Miguel Martinez', 'No, but the idea of help made in Scripture actually has to do with a side by side, toe to toe, a person who is the match, the compliment.'))
P('and, ' + fq('In other places in Scripture where that word is used, it\'s the person with the shield that helps the warrior.') + ' and, ' + fq('that word is used to describe Yahweh, God Himself, as the help-meet of man.'))
P('God said, ' + sq('I will make for him a helper as his opposite', 'Genesis', 2, 18) + '. The word for helper is used of God: ' + sq('He is our help and our shield', 'Psalms', 33, 20) + '. But there God is the help and the shield. The word is not the name of a man who carries a shield beside a warrior, and the Scripture does not use it to put the woman "toe to toe" with the man. It says why she was made and where she stands:')
Q(S('1 Corinthians', 11, 8, 9))
P('To the woman God said, ' + sq('he will rule over you', 'Genesis', 3, 16) + ', and the holy women were ' + sq('subject to their own men, as Sarah obeyed Abraham, calling him lord', '1 Peter', 3, 5, 6) + '. When Peterson asks whether he believes in the order of God, Christ, man and woman, Martinez says, ' + fq('I guess there is a sense that\'s true about that.') + ' and, ' + fq('For the sake of conversation, sure.') + ' Scripture is not so unsure: ' + sq('the head of every man is the Christ, and head of a woman is the man, and Christ\'s head is the God', '1 Corinthians', 11, 3) + '.')
P('Martinez is right that a man may listen to his wife when what she says agrees with God: ' + fq('when my wife gives advice that is sound and biblical and in harmony with the revelation of God, which is scripture, the Bible, then I am totally fine with listening to her counsel.') + ' Abraham was told, ' + sq('All that Sarah said to you, listen to her voice', 'Genesis', 21, 12) + '. But that is a helper under a head, not two standing toe to toe. See <a href="../../atc/women/#iii-submission">Scriptural View Of Women, section III</a>.')

H('II', '"Conceived In Her Ex Nihilo"')
P('Peterson says a child is born in sin because the mother\'s nature is evil. Martinez answers, ' + fq('I would say that scripture indicates that that the sinful nature is a paternal thing.') + ' The Scripture does say the sin came in through a man:')
Q(S('Romans', 5, 12))
P('and ' + sq('in the Adam all die', '1 Corinthians', 15, 22) + '. Darwin Fish writes that Jesus\' flesh was the same as ours "minus the sin factor that we all inherit through Adam," because "He had no fallen father" (<a href="../../atc/lordisaman/#viii-the-word-became-flesh-john-1-14">The Lord Is A Man of War, section VIII</a>). But Martinez then says,')
Q(fs('So, that\'s why Mary has a virgin birth because the child Christ is conceived in her ex nihilo.', 'Miguel Martinez'))
P('<i>Ex nihilo</i> means out of nothing. Christ\'s flesh was not made out of nothing in Mary. The passage at the top says He is ' + sq('from David\'s seed according to flesh', 'Romans', 1, 3) + '. God swore to David to raise up the Christ ' + sq('out of fruit of his loins, which is according to flesh', 'Acts', 2, 30) + '. Gabriel said to Mary, ' + sq('you shall conceive in your womb', 'Luke', 1, 31) + ', and Elizabeth called Him ' + sq('the fruit of your womb', 'Luke', 1, 42) + '. He was ' + sq('born of a woman', 'Galatians', 4, 4) + ', and')
Q(S('Hebrews', 2, 16, 17))
P('If He were made out of nothing, He would not be of Abraham\'s seed or David\'s, and the promises would not be kept in Him.')

H('III', '"I\'m A Trinitarian"')
P('Martinez rightly says that Christ is God and that He prayed to the Father. But asked why God would pray to God, he says,')
Q(fs('Because they\'re two persons. I\'m a Trinitarian again.', 'Miguel Martinez'))
P('and, ' + fq('So yes, it\'s three persons and they speak to each other.') + ' The error is not in speaking of persons. The Father and the Son are two (' + r('John', 8, 17) + '-18), and a person who is God is a God. The error is the creed\'s, which forbids saying so: "they are not three Gods, but one God." The Scripture never says that. It says, ' + sq('he is holy Gods', 'Joshua', 24, 19) + ', and it shows God speaking to God: ' + sq('My God, my God, why did you forsake me?', 'Matthew', 27, 46) + '. Peterson\'s question has an answer in the Scripture\'s own words, and it is not the creed. See <a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>.')
P('He also says of Philippians 2, ' + fq('it says He emptied Himself by taking up the nature of a man.') + ' Paul\'s words are that He ' + sq('emptied himself, taking a servant\'s form, coming to be in likeness of men', 'Philippians', 2, 7) + '. It does not say He first became a man then. ' + sq('The second man is the lord out of heaven', '1 Corinthians', 15, 47) + '. See <a href="../../atc/lordisaman/#viii-the-word-became-flesh-john-1-14">The Lord Is A Man of War, section VIII</a>.')

H('IV', 'Conclusion')
P('Martinez knows that sin entered through one man and that Christ is God. But he sets the woman toe to toe with the man where God set the man as her head, he has Christ\'s flesh made out of nothing where God says it is from David\'s seed, and he confesses the creed of the Trinity, which says "not three Gods," where Scripture says "he is holy Gods."')

finish('miguel-martinez', 'Not From David\'s Seed: Pastor Miguel Martinez On The Fallen State', 'Not From David\'s Seed',
       'The False Teaching Of Miguel Martinez')
