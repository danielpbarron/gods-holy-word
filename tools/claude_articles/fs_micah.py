# Builds docs/claude/fallenstate/jory-micah/index.html, answering The Fallen State episode
# "Pastor Jory Micah Joins Jesse! (#207)" (2021-02-12).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('207')
AUTH = '<a href="../../atc/women/#ii-authority">Scriptural View Of Women, section II, "Authority"</a>'
CURSE = '<a href="../../atc/women/#i-the-curse">Scriptural View Of Women, section I, "The Curse"</a>'
HOMO = '<a href="../../atc/homosexuality/#ii-homosexuality-is-evil">Homosexuality &amp; Marriage, section II</a>'

Q(rendering('', '1 Corinthians', 14, 34))

P('In February 2021 Jesse Lee Peterson had <a href="https://www.jorymicah.com/">Jory Micah</a>,' + site('https://www.jorymicah.com/', 'The website is Jory Micah\'s own blog, and it bears the name of her book, <i>Breaking the Glass Steeple</i>.') + ' a minister, seminary graduate and author of <i>Breaking the Glass Steeple</i>, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 207</a>). '
  'She tells how churches trained her and then would not hire her because she is a woman. She says there is no law that men are to be in authority over women, that women are preachers throughout the Bible, that the rule of the man is part of the fallen state, that the order of God is a heresy, that Jesus would sit under a woman preacher, and that she does not know for sure whether God is pleased with two men or two women married. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"I Don\'t Believe That There Is A Law"')
P('Micah says,')
Q(fs('A lot of times they\'re man-made laws and yeah we look at scripture and we cherry-pick and we do this and then all of a sudden we have a new law. So I don\'t believe that there is a law that men are to be an authority over women.', 'Jory Micah'))
P('But Paul says the women are "to be in subjection, just as also the law says" (quoted at the top). The law he means goes back to the beginning. To the woman God said,')
Q(darwin('Genesis', 3, 16))
P('Paul gives the same two reasons from Genesis when he writes, "I do not permit a woman to teach, nor to have authority over a man": "For Adam was formed first, then Eve; and Adam was not deceived, but the woman, being deceived, came to be in transgression" (' + r('1 Timothy', 2, 12, '1 Timothy 2:12-14') + '). That is not a verse picked out of its place. It is the order of creation and of the fall. See ' + CURSE + ' and ' + AUTH + '.')

H('II', '"Women Are Preachers Throughout The Whole Bible"')
P('Micah says, ' + fq('actually women are preachers throughout the whole Bible') + ', and asks, ' + fq('How can you be a prophet if you\'re not a preacher?') + ' She points to Deborah as ' + fq('basically the president of Israel') + '. Deborah was a prophetess and judged Israel (' + r('Judges', 4, 4, 'Judges 4:4-5') + '). But when Barak would not go to battle without her, she told him it was to his shame:')
Q(darwin('Judges', 4, 8, 9))
P('A woman leading was a mark against the men of that day, not a pattern for the assemblies. "My people, children are their oppressors, and women rule over them" (' + r('Isaiah', 3, 12) + '). Women prophesied (' + r('Acts', 21, 9) + '), but in the assemblies the word is plain: "Let your women be silent." See ' + FS('garland-hunt', 'Let A Woman Teach') + '.')

H('III', '"Patriarchy Is Part Of The Fallen State"')
P('Micah says,')
Q(fs('I think patriarchy is part of the fallen state, because we see in Genesis 3.16, we don\'t see patriarchy until Adam and Eve fall.', 'Jory Micah'))
P('But the man was over the woman before the fall. God made the man first and made the woman for him: ' + sq('I will make for him a helper as his opposite', 'Genesis', 2, 18) + '. Paul reasons from that, from creation and not from the curse:')
Q(S('1 Corinthians', 11, 8, 9))
P('What the fall added was toil and pain in it (' + r('Genesis', 3, 16) + '), not the order itself.')

H('IV', '"That\'s Actually A Heresy"')
P('Peterson gives the order: God, Christ, man, woman. Micah says, ' + fq('I do not believe in that.') + ' and then,')
Q(fs('No, that\'s actually a heresy because we\'re looking at the Trinity right now. The Trinity is the Father, Son, and the Holy Spirit, and we\'ve decided long ago that they are all equal in authority.', 'Jory Micah'))
P('What she calls a heresy is a verse:')
Q(S('1 Corinthians', 11, 3))
P('"We\'ve decided long ago" is the word of men in councils. The Son is God, and the Son says, ' + sq('my father is greater than I', 'John', 14, 28) + '. He has a head, and it is no shame to Him. So a woman having a head is no shame to her. See <a href="../../atc/heisholygods/">He Is Holy Gods</a>.')

H('V', '"A Male Like Jesus"')
P('Peterson asks what type of man would sit under a woman and let her teach over him. Micah answers, ' + fq('a male like Jesus', 'a male like Jesus a male like who') + ', and, ' + fq('I would say a humble Christian man.') + ' But the Jesus she speaks of chose twelve men as His apostles (' + r('Luke', 6, 13, 'Luke 6:13-16') + '), and it is His commandment that Paul writes: ' + sq('let him acknowledge the things which I write to you, that they are the lord\'s commandments', '1 Corinthians', 14, 37) + '. Those words come three verses after "Let your women be silent in the assemblies." The humble man is the one who obeys them.')

H('VI', '"I\'d Be Lying If I Said I Knew For Sure"')
P('Asked whether God would be pleased with two men or two women married, Micah says,')
Q(fs('I Don\'t know for sure. I think I\'d be lying if I said I knew for sure', 'Jory Micah'))
P('A minister of the gospel can know, because God has said:')
Q(darwin('Leviticus', 18, 22))
Q(darwin('Romans', 1, 26, 27))
P('She says, ' + fq('Well, let me tell you who some of the strongest Christians were in that program, LGBTQ people.') + ' But there are no such Christians. "Do not be deceived. Neither sexually immoral ones, nor idolaters, nor adulterers, nor soft ones, nor men who lie with males ... will inherit God\'s kingdom" (' + r('1 Corinthians', 6, 9, '1 Corinthians 6:9-10') + '). And then the hope: "And these things some of you were. But you were washed" (' + r('1 Corinthians', 6, 11) + '). See ' + HOMO + '.')

H('VII', '"What To Do With Their Bodies"')
P('Micah says she is pro-life, and yet,')
Q(fs('I believe very much in that the government should not tell women what to do with their bodies', 'Jory Micah', words='I believe very much and that the government should not tell women what to do with their bodies'))
P('But the child is not the woman\'s body. David says to God, ' + sq('You wove me together in my mother\'s belly', 'Psalms', 139, 13) + '. And the ruler is God\'s servant to punish the one who does evil (' + r('Romans', 13, 4) + '). God\'s own law set the penalty for harm to a child in the womb: "soul for soul" (' + r('Exodus', 21, 23) + '). Asked whether she supports same-sex marriages, she says that she supports ' + fq('people having their free will to choose what they want to do with their life') + ', and then, that she does not really know. But God has told us (' + r('Leviticus', 18, 22) + '; ' + r('Romans', 1, 26, 'Romans 1:26-27') + '), and He does not leave it to what men want: ' + sq('the God now commands all men everywhere to repent', 'Acts', 17, 30) + '. See ' + FS('michael-lee', 'Choice For Soul') + '.')

H('VIII', 'Conclusion')
P('Micah was hurt by churches that took her money and then shut the door, and some of what she says about them may be true. But she answers by setting aside the law where it says what she does not want, and by calling the order of God a heresy. "Let your women be silent in the assemblies ... just as also the law says."')

finish('jory-micah', 'As The Law Never Said: Jory Micah On The Fallen State', 'As The Law Never Said',
       'The Errors Of Jory Micah')
