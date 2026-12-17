# Builds docs/claude/fallenstate/muslim-lantern/index.html, answering The Fallen State episode
# "The Muslim Lantern's Muhammed Ali Joins Jesse! (#332)" (2023-10-13).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('332')
MAN = '<a href="../../atc/lordisaman/#i-god-appears-as-a-man">The LORD Is A Man</a>'
HATE = '<a href="../../atc/godhateseveryone/#i-god-hates-sinners">God Hates Everyone, section I, "God Hates Sinners"</a>'

Q(rendering('', 'Hebrews', 1, 5))

P('In October 2023 Jesse Lee Peterson had Muhammed Ali of the YouTube channel <i>The Muslim Lantern</i> on <i>The Fallen State</i> (<a href="' + EPU + '">episode 332</a>). '
  'Ali argues that Jesus is not unique: Adam, David and Melchizedek are also called sons of God or had no father. He says that God is not a man and has no son, that the Creator loves a man based on his actions, that every child is born disposed to know God, that Paul approved of lying, that heaven is whatever a man desires, and that Christianity is false and the Quran is true. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"You\'ve Got David Called The Begotten Son Of God"')
P('Ali opens with this:')
Q(fs('Is Jesus the only one who\'s called the Son of God in the Bible? The Bible calls Adam in the genealogy of Jesus. It says Adam the son of God. You\'ve got David called the begotten son of God. In Psalms chapter 2 verse 7.', 'Muhammed Ali'))
P('Adam is "of God" in Luke\'s genealogy (' + r('Luke', 3, 38) + ') because God made him from the dust; he had no father to name. But Psalm 2:7 is not about David. The apostles say whom it is about:')
Q(darwin('Acts', 13, 33))
P('"For to which of the messengers did he ever say, \'You are my son. Today I have begotten you\'?" (quoted at the top). Ali also points to Melchizedek, ' + fq('it says he has no genealogy, no father, no mother') + '. But Hebrews says why: Melchizedek was ' + sq('made like the son of the God', 'Hebrews', 7, 3) + '. He is the picture, and the Son is the One he pictures. See ' + FS('rizza-islam', 'The Only Begotten Son') + '.')

H('II', '"Then How Many Gods Do You Have Now?"')
P('Ali argues,')
Q(fs('So the Quran says, you want to say Jesus is God, you have to say Adam is God because he\'s better from the ask. He has no father, he has no mother. Then how many gods do you have now?', 'Muhammed Ali'))
P('But no one who believes the Scripture says Jesus is God because He had no human father. He is God because of who He was before He was born: ' + sq('In the beginning was the word, and the word was with the God, and God was the word', 'John', 1, 1) + '. ' + sq('And the word became flesh and dwelt among us', 'John', 1, 14) + '. Adam began when God formed him. The Son speaks of ' + sq('the glory which I was having with you before the world was', 'John', 17, 5) + '. Thomas said to Him, ' + sq('My Lord and My God!', 'John', 20, 28) + ', and the Father says to the Son, ' + sq('Your throne, the God, is forever and ever', 'Hebrews', 1, 8) + '. See ' + FS('theo-kousouli', 'Before Abraham Was, I Am') + '.')

H('III', '"We Don\'t Believe God Is A Man"')
P('Ali says, ' + fq('We don\'t believe Allah is a human.') + ' and ' + fq('We don\'t believe God is a man.') + ' Of the name Father he says,')
Q(fs('We don\'t use the term father. We don\'t believe God becomes pregnant or gives birth.', 'Muhammed Ali'))
P('No one says God gives birth. But the Scripture does say, ' + sq('Yehvah is a man of war', 'Exodus', 15, 3) + '. And it says God is a father and has a son, and it says what the man is who denies it:')
Q(S('1 John', 2, 22, 23))
P('Ali says Allah is ' + fq('the God of Jesus') + ' and of Abraham and the prophets. But a god who has no son is not the God of Abraham, and he who does not have the Son does not have the Father. Ali quotes his book: ' + fq('The Quran says, do not say three.') + ' The Scripture does not teach the creed of three persons in one God. But it does say that the father is God, the son is God, and the holy spirit is God. See ' + MAN + ' and <a href="../../atc/heisholygods/">He Is Holy Gods</a>.')

H('IV', '"The Creator Loves You Based On Your Actions"')
P('Ali says,')
Q(fs('Similarly, Allah\'s love is conditional and the condition is that you do righteousness, you try to be your best, try to do as much as you can. No one is perfect, we\'re not asking you for perfection, but to do as as much good as you can to avoid as much evil as you can and to believe in God, not to associate partners with him. And then Allah will love you.', 'Muhammed Ali'))
P('This is salvation by works: do as much good as you can, and then God will love you. But "as much as you can" has never made a man righteous, and God\'s love for those He saves did not wait for it:')
Q(S('Romans', 5, 8))
P('And a man is counted righteous another way altogether: ' + sq('to the one who does not work, but believes upon the one who justifies the ungodly, his faith is accounted for righteousness', 'Romans', 4, 5) + '. God does hate the workers of iniquity (' + r('Psalms', 5, 5) + '), and that is every man by his works (' + r('Romans', 3, 23) + '). See ' + A('notbyworks', 'Salvation Is Not By Works') + ' and ' + HATE + '.')

H('V', '"Every Child Is Born With That"')
P('Ali says every man is born with a disposition to know God:')
Q(fs('We believe every child is born with that natural disposition, called the Fittra, to recognize their Creator. So we believe they\'re initially born to recognize God and to recognize parts of good and bad.', 'Muhammed Ali'))
P('Men do know that God is, from the things that are made (' + r('Romans', 1, 20) + '). But they are not born disposed toward Him. ' + sq('The wicked are estranged from the womb. They go astray from the belly, speaking lies', 'Psalms', 58, 3) + '. ' + sq('Behold, I was brought forth in iniquity, and in sin my mother conceived me', 'Psalms', 51, 5) + '.')

H('VI', '"If My Lie Leads People To Righteousness"')
P('When Peterson says the Quran allows lying to unbelievers, Ali answers that Paul allows it:')
Q(fs('He says, if my lie leads people to righteousness, then why do you call me a sinner? So if you\'ve got an issue with lying to support belief, then you should have an issue with Paul, but Islam doesn\'t have that belief.', 'Muhammed Ali'))
P('Paul raises that question only to condemn it. Read the next verse:')
Q(darwin('Romans', 3, 7, 8))
P('"Whose judgment is just." Paul\'s becoming "as a Jew" to the Jews (' + r('1 Corinthians', 9, 20) + ') was not lying; it was setting aside his own liberty so as not to stand in their way.')

H('VII', '"If You Want 10 Billion, You Can Have 10 Billion"')
P('Asked about virgins in heaven, Ali says,')
Q(fs('If you want the million, you can have million. If you want 10 billion, you can have 10 billion. This is the point of heaven, right?', 'Muhammed Ali'))
P('It is not. Jesus said, ' + sq('in the resurrection neither do they marry nor are they given in marriage', 'Matthew', 22, 30) + '. The city of God is not a place where the desires of the flesh are fed without end. Nothing unclean enters it, ' + sq('but only those written in the book of the life of the lamb', 'Revelation', 21, 27) + '.')

H('VIII', '"Christianity Is False And Islam Is True"')
P('Ali says, ' + fq('But I know for a fact, without a shadow of that Christianity is not the truth') + ', and that in an Islamic state a Christian may not preach, ' + fq('because Christianity is false and Islam is true') + '. He tells the audience to ' + fq('pick up a copy of the Quran') + '. The Quran came six hundred years after the apostles, by a man who said a messenger from heaven gave it to him. Paul wrote of that very thing beforehand:')
Q(S('Galatians', 1, 8))
P('God does send delusion to those who do not love the truth (' + r('2 Thessalonians', 2, 11) + '), but He does not send it as His word. See ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')

H('IX', 'Conclusion')
P('Ali came to show that Jesus is only a prophet. But the Psalm he quoted answers him: "You are my son. Today I have begotten you." No messenger, no prophet, and no other son was ever called that, and "Everyone who denies the son does not have the father either."')

finish('muslim-lantern', 'Today I Have Begotten You: The Muslim Lantern On The Fallen State', 'Today I Have Begotten You',
       'The False Teaching Of Muhammed Ali, The Muslim Lantern')
