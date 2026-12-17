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

P('In February 2021 Jesse Lee Peterson had Jory Micah, a minister, seminary graduate and author of <i>Breaking the Glass Steeple</i>, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 207</a>). '
  'She tells how churches trained her and then would not hire her because she is a woman. She says there is no law that men are to be in authority over women, that women are preachers throughout the Bible, and that she does not know for sure whether God is pleased with two men or two women married. '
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
P('A woman leading was a mark against the men of that day, not a pattern for the assemblies. "My people, children are their oppressors, and women rule over them" (' + r('Isaiah', 3, 12) + '). Women prophesied (' + r('Acts', 21, 9) + '), but in the assemblies the word is plain: "Let your women be silent." See ' + FS('garland-hunt', 'Let A Woman Learn In Quietness') + '.')

H('III', '"I\'d Be Lying If I Said I Knew For Sure"')
P('Asked whether God would be pleased with two men or two women married, Micah says,')
Q(fs('I Don\'t know for sure. I think I\'d be lying if I said I knew for sure', 'Jory Micah'))
P('A minister of the gospel can know, because God has said:')
Q(darwin('Leviticus', 18, 22))
Q(darwin('Romans', 1, 26, 27))
P('"Do not be deceived. Neither sexually immoral ones, nor idolaters, nor adulterers, nor soft ones, nor men who lie with males ... will inherit God\'s kingdom" (' + r('1 Corinthians', 6, 9, '1 Corinthians 6:9-10') + '). And then the hope: "And these things some of you were. But you were washed" (' + r('1 Corinthians', 6, 11) + '). See ' + HOMO + '.')

H('IV', '"Where Does The Bible Say Eve Disobeyed Her Husband?"')
P('Micah is right on one point. When Peterson says Eve suffers ' + fq('because the woman listened to the serpent and disobeyed her husband') + ', she asks, ' + fq('Where does the Bible say Eve disobeyed her husband?') + ' The Bible says she was deceived and ate what God had forbidden (' + r('Genesis', 3, 13) + '; ' + r('1 Timothy', 2, 14) + '). It does not say she disobeyed Adam. But the man\'s rule over her comes from God\'s own words to her afterward (' + r('Genesis', 3, 16) + '), and that is what Micah sets aside.')

H('V', 'Conclusion')
P('Micah was hurt by churches that took her money and then shut the door, and some of what she says about them may be true. But she answers by setting aside the law where it says what she does not want. "Let your women be silent in the assemblies ... just as also the law says."')

finish('jory-micah', 'Just As Also The Law Says: Jory Micah On The Fallen State', 'Just As Also The Law Says',
       'A Woman Minister On Women\'s Authority, Deborah, And Same-Sex Marriage')
