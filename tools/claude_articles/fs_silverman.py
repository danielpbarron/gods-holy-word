# Builds docs/claude/fallenstate/david-silverman/index.html, answering The Fallen State episode
# "Atheist Activist David Silverman Joins Jesse! (#404)" (2025-05-09).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('404')

Q(darwin('Romans', 1, 19, 20))

P('In May 2025 Jesse Lee Peterson had David Silverman, the former president of American Atheists, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 404</a>). '
  'Silverman says he has never seen any evidence for God, that evolution is proven, that an all-knowing God would leave no free will, and that a good God would not make the sun cause cancer. He says the God of the Bible is one of several thousand, and that religion is the greatest lie ever told. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"Not Yet To See A Single Piece Of Evidence"')
P('Silverman defines himself this way:')
Q(fs('It is a person who says, I have no belief in a God because I have not yet to see a single piece of evidence to believe in a God.', 'David Silverman'))
P('and of God, ' + fq('If he wants me to believe in him or her, then she better show herself to me.') + ' But God has shown Himself, and the Scripture says no one is short of evidence. He is "clearly seen" in what He made, "so that they are without excuse" (quoted at the top). "The heavens declare the glory of God" (' + r('Psalms', 19, 1) + ').')
P('Silverman says the ancients saw rain come from heaven and gave the credit to a god they had carved. Paul said the rain is a witness, but to the God who made heaven:')
Q(darwin('Acts', 14, 17))
P('And to a man who wants God to appear before he will believe, Abraham\'s answer to the rich man stands: "If they do not hear Moses and the prophets, neither will they be persuaded if someone rises from the dead" (' + r('Luke', 16, 31) + '). Someone did rise from the dead.')

H('II', '"Proven Fact"')
P('Silverman speaks of primates ' + fq('created over the period of thousands of generations via the mechanism of evolution, which is proven fact') + '. But God made the beasts "according to her kind" (' + r('Genesis', 1, 24) + '), and He made man from the dust:')
Q(darwin('Genesis', 2, 7))
P('Peterson asks him where the first creatures got their breath. That is the right question. The God Silverman denies is the one "himself giving to all life and breath" (' + r('Acts', 17, 25) + '). See ' + BC('pre-adamites', 'One Blood') + ' and ' + BC('genesis-numbers', 'The Flood Was Real') + '.')

H('III', '"Free Will Doesn\'t Exist"')
P('Silverman says,')
Q(fs('Whatever is going to happen, if your God exists and is omniscient, free will doesn\'t exist.', 'David Silverman'))
P('He thinks this disproves God. But Paul raised the same objection two thousand years ago, and answered it:')
Q(darwin('Romans', 9, 19, 20))
P('God does declare "the end from the beginning" (' + r('Isaiah', 46, 10) + '), and "it is not of the one who wills, nor of the one who runs, but of God who has mercy" (' + r('Romans', 9, 16) + '). That does not make God unjust. It makes Him God. See ' + FS('christian-democrats', 'Born From Above') + '.')

H('IV', '"Would He Make The Sun Cause Cancer?"')
P('Silverman asks,')
Q(fs('If your God existed, would He make the sun cause cancer?', 'David Silverman'))
P('Death and disease are not a sign that there is no God. They are what God said would follow sin: "cursed is the ground for your sake" (' + r('Genesis', 3, 17) + '), and')
Q(darwin('Romans', 8, 20, 21))
P('The creation groans because man sinned, not because no one made it.')

H('V', '"One Of Several Thousand"')
P('Silverman says,')
Q(fs('Remember, your God is one of several thousand being celebrated all over the world today.', 'David Silverman'))
P('and holding up a bottle, ' + fq('This is God. This right here, this thing, this half empty bottle of slim fat shake, this is God.') + ' The Scripture agrees with him about the thousands. ' + sq('For all the gods of the peoples are worthless idols, but Yehvah made the heavens', 'Psalms', 96, 5) + '. That is the difference between Him and the bottle, and it is a difference Silverman can check by looking up. ' + sq('The gods that did not make the heavens and the earth will perish from the earth and from under these heavens', 'Jeremiah', 10, 10, 11, ref='Jeremiah 10:11') + '.')

H('VI', '"The Greatest Lie Ever Told"')
P('Silverman says religion lives ' + fq('On the promise that all religions can\'t keep, which is eternal life and salvation from one way or another.') + ' and,')
Q(fs('Religion is the greatest lie ever told, and I will fight it.', 'David Silverman'))
P('Of the religions of men he is right. They cannot keep that promise. But one promise was made by ' + sq('the God who cannot lie', 'Titus', 1, 2) + ', and He has given proof of it to all men by raising a man from the dead (' + r('Acts', 17, 31) + '). ' + sq('But now Christ has been raised from the dead. He became the firstfruits of those who have fallen asleep', '1 Corinthians', 15, 19, 20, ref='1 Corinthians 15:20') + '.')

H('VII', 'Conclusion')
P('Silverman admits, ' + fq('I\'m super envious of the fact that believers have this peace of mind that I wish I had, man.') + ' He has put his finger on it. "\'There is no peace,\' says my Gods, \'for the wicked\'" (' + r('Isaiah', 57, 21) + '). He says he lacks evidence, but the Scripture says he is "without excuse." "The fool has said in his heart, \'There is no Gods\'" (' + r('Psalms', 14, 1) + '). See ' + FS('satanist', 'The Fool Has Said') + '.')

finish('david-silverman', 'Without Excuse: Atheist David Silverman On The Fallen State', 'Without Excuse',
       'The False Teaching Of David Silverman')
