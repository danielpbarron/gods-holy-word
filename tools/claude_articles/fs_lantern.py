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
  'Ali argues that Jesus is not unique: Adam, David and Melchizedek are also called sons of God or had no father. Peterson, to Ali\'s surprise, agrees that Jesus is not God, and says God loves everyone, even Hitler. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Do You Believe Jesus Is God? No."')
P('Ali says Muslims do not believe God is a human. Peterson answers,')
Q(fs('No, it\'s not a Christian idea that God is a human either. That\'s not the Christian idea. Okay, are you Christian yourself? I am. But God is not a human. Do you believe Jesus is God? No. God is a spirit and Jesus is the son of the father.', 'Jesse Lee Peterson and Muhammed Ali'))
P('"God is spirit" (' + r('John', 4, 24) + '), but the Bible also says, "Yehvah is a man of war" (' + r('Exodus', 15, 3) + '). And Jesus is God. Thomas said to Him, "My Lord and My God!" (' + r('John', 20, 28) + '), and the Father says to the Son, "Your throne, the God, is forever and ever" (' + r('Hebrews', 1, 8) + '). See ' + MAN + ', and ' + FS('theo-kousouli', 'Before Abraham Was, I Am') + '.')

H('II', '"You\'ve Got David Called The Begotten Son Of God"')
P('Ali opens with this:')
Q(fs('Is Jesus the only one who\'s called the Son of God in the Bible? The Bible calls Adam in the genealogy of Jesus. It says Adam the son of God. You\'ve got David called the begotten son of God. In Psalms chapter 2 verse 7.', 'Muhammed Ali'))
P('Adam is "of God" in Luke\'s genealogy (' + r('Luke', 3, 38) + ') because God made him from the dust; he had no father to name. But Psalm 2:7 is not about David. The apostles say whom it is about:')
Q(darwin('Acts', 13, 33))
P('"For to which of the messengers did he ever say, \'You are my son. Today I have begotten you\'?" (quoted at the top). Ali also points to Melchizedek, ' + fq('it says he has no genealogy, no father, no mother') + '. But Hebrews says why: Melchizedek was "made like the son of the God" (' + r('Hebrews', 7, 3) + '). He is the picture, and the Son is the One he pictures. See ' + FS('rizza-islam', 'The Only Begotten Son') + '.')

H('III', '"Do You Believe Your God Loves Hitler? Yes."')
P('Peterson asks how Allah can love some and not all, ' + fq('because God, my God, he love all') + '. Ali asks,')
Q(fs('Okay, do you believe your God loves Hitler? Yes.', 'Muhammed Ali and Jesse Lee Peterson'))
P('That God loves all, even His enemies, is true (' + r('John', 3, 16) + '; ' + r('Matthew', 5, 44) + '). But the Bible does not say God loves all men alike, or that He does not hate. It says, "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '), and "the wicked and the one who loves violence his soul hates" (' + r('Psalms', 11, 5) + '). That is not Hitler alone. "For all sinned and fall short of the glory of the God" (' + r('Romans', 3, 23) + '). God loves those whom He hates, and His love is shown in this: "while we were yet sinners, Christ died for us" (' + r('Romans', 5, 8) + '). See ' + HATE + '.')

H('IV', '"If My Lie Leads People To Righteousness"')
P('When Peterson says the Quran allows lying to unbelievers, Ali answers that Paul allows it:')
Q(fs('He says, if my lie leads people to righteousness, then why do you call me a sinner? So if you\'ve got an issue with lying to support belief, then you should have an issue with Paul, but Islam doesn\'t have that belief.', 'Muhammed Ali'))
P('Paul raises that question only to condemn it. Read the next verse:')
Q(darwin('Romans', 3, 7, 8))
P('"Whose judgment is just." Paul\'s becoming "as a Jew" to the Jews (' + r('1 Corinthians', 9, 20) + ') was not lying; it was setting aside his own liberty so as not to stand in their way.')

H('V', 'Conclusion')
P('Ali came to show that Jesus is only a prophet, and Peterson gave him half of it. But the Psalm that Ali quoted answers them both: "You are my son. Today I have begotten you." No messenger, no prophet, and no other son was ever called that.')

finish('muslim-lantern', 'Today I Have Begotten You: The Muslim Lantern On The Fallen State', 'Today I Have Begotten You',
       'A Muslim Apologist On Whether Jesus Is Unique, And Jesse Lee Peterson On Whether Jesus Is God')
