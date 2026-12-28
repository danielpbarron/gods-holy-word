# Builds docs/claude/fallenstate/michael-lee/index.html, answering The Fallen State episode
# "Pro-Choice Christian Michael Lee Joins Jesse! (#350)" (2024-03-08).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('350')

Q(darwin('Exodus', 21, 22, 23))

P('In March 2024 Jesse Lee Peterson had Michael Lee, the author of <i>The Abortion Bible</i>, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 350</a>). '
  'Lee calls himself a Christian and says he supports abortion when a woman chooses it. He says the Bible is silent on it, that God gave women free agency, that there are many truths, that God\'s word is open to different interpretations, and that marriage is a partnership with no head. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"There Is No Verse That Says, Thus Sayeth The Lord"')
P('Asked whether God ever gave a woman the right to kill her baby, Lee says he does not believe that, but adds,')
Q(fs('I don\'t read that biblically, Because in the Bible, in the Bible, there is no verse that says, thus sayeth the Lord. Boom, this is wrong.', 'Michael Lee'))
P('and later,')
Q(fs('But you know Moses did not come down from the Ten Commandments and have 11th commandment. He didn\'t say it.', 'Michael Lee'))
P('Moses did not need an eleventh. The sixth is enough:')
Q(darwin('Exodus', 20, 13))
P('The only question is whether the child in the womb is a man. God answers it in the law Moses brought down. If men fighting strike a pregnant woman "and there is harm, then you shall give soul for soul" (quoted at the top). The child is a soul, and the man who kills him pays with his own. God made man "in the image of Gods" (' + r('Genesis', 9, 6) + '), and He makes him' + fn('Job says of the night he was conceived that it said, ' + sq('A man is conceived', 'Job', 3, 3).replace('A man', 'A <u>man</u>', 1)[:-1] + ', underlining added)' + '. He was a man from his conception.') + ' in the womb: "You wove me together in my mother\'s belly" (' + r('Psalms', 139, 13) + '); "Before I formed you in the belly I knew you" (' + r('Jeremiah', 1, 5) + ').')

H('II', '"Jesus Doesn\'t Speak About It"')
P('Lee says,')
Q(fs('It\'s fascinating on the abortion question that in the New Testament in the Gospels of Matthew, Mark, Luke and John, Jesus doesn\'t speak about it all one way or the other.', 'Michael Lee'))
P('and that Paul is ' + fq('pretty much silent') + '. But Jesus said, "out of the heart come evil thoughts, murders" (' + r('Matthew', 15, 19) + '), and Paul wrote, "you shall not murder" (' + r('Romans', 13, 9) + '). Neither of them had to say again that the child in the womb is a man, because Luke wrote it down:')
Q(darwin('Luke', 1, 41))
P('The word for the unborn John is the same word the angel used of the born Jesus: "You shall find a baby wrapped in cloths" (' + r('Luke', 2, 12) + '). Before birth and after, he is a baby. Israel once killed its children for its gods, and God called it what it is:')
Q(rendering('', 'Psalms', 106, 37, ref='Psalms 106:37-38'))

H('III', '"God Gave Women Free Agency"')
P('Asked why a Christian would favor abortion, Lee says,')
Q(fs('Because I feel that God gave man free agency and women, And the reality is, is that women are in all different kinds of situations.', 'Michael Lee'))
P('God causes all things, even the evil that men do. ' + sq('If there is bad in a city, has not Yehvah done it?', 'Amos', 3, 6) + '. See ' + '<a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, Neither Are In The Truth</a>' + '. But He never gave anyone the right to it. When He set the choice before Israel, He told them which one to take:')
Q(darwin('Deuteronomy', 30, 19))
P('Lee says he would support even his own wife\'s choice to abort, and that ' + fq('Everybody is against abortion.') + ' But no one is against a thing he would let his own child die by. "Behold, sons are an inheritance from Yehvah, the fruit of the womb is a reward" (' + r('Psalms', 127, 3) + ').')

H('IV', '"There Are Many Truths"')
P('Asked what is important to him, Lee says objective truth, and then,')
Q(fs('There is your truth, there is my truth, there is objective truth, there is somebody else\'s truth, and so everybody comes at things differently.', 'Michael Lee'))
P('and of a word of Scripture Peterson brings him, ' + fq('No, I just think it\'s open to different interpretations.') + ' But there is not my truth and your truth. Jesus said to the Father, ' + sq('Your word is truth', 'John', 17, 17) + '. And the Scripture ' + sq('does not come of one\'s own interpretation', '2 Peter', 1, 20, 21) + '. Those who make it mean what they need it to mean ' + sq('twist, as also the rest of the writings, unto their own destruction', '2 Peter', 3, 16) + '. He says God ' + fq('has given them the right to be able to determine their own path in life') + '. That is the rule of the days of the judges: ' + sq('Each did the right in his eyes', 'Judges', 21, 25) + '.')

H('V', '"I Believe In Partnership"')
P('Asked again and again whether he believes in the order of God, Christ over man and man over woman, Lee answers each time, ' + fq('I believe in partnership.') + ' and says,')
Q(fs('Well, I think it\'s equal. I think God made Adam and Eve. He didn\'t make just Eve to be a servant.', 'Michael Lee'))
P('God made the woman for the man: ' + sq('I will make for him a helper as his opposite', 'Genesis', 2, 18) + '. And ' + sq('the husband is head of the wife, as also the Christ is head of the assembly', 'Ephesians', 5, 23) + '. A man who will not be the head of his wife will not tell her she may not kill his child. The two errors go together.')

H('VI', 'Conclusion')
P('Lee is wrong that the Bible is silent. It says "You shall not kill," and it calls the unborn child a soul, a baby, and a man. He has many truths because he will not have the one. And "whoever sheds the Adam\'s blood, by the Adam his blood shall be shed" (' + r('Genesis', 9, 6) + ').')

finish('michael-lee', 'Choice For Soul: Michael Lee On The Fallen State', 'Choice For Soul',
       'The Errors Of Michael Lee')
