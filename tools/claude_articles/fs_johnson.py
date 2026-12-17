# Builds docs/claude/fallenstate/gerald-johnson/index.html, answering The Fallen State episode
# "Pastor Gerald Johnson Joins Jesse! (#300)" (2023-03-03).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('300')

Q(rendering('', 'Jeremiah', 23, 28))

P('In March 2023 Jesse Lee Peterson had Gerald Johnson, senior pastor of Faith Culture Church, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 300</a>). '
  'Johnson tells of a night in 2016 when he felt his spirit leave his body and travel down to hell. Peterson asks about his wife, who is also a pastor, and teaches that the imagination is the mind of the devil and that most people hear the devil\'s voice and call him Jesus. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"I Traveled Down Into The Center Of The Earth"')
P('Johnson says that in February 2016 he thought he was having a heart attack, and')
Q(fs('I started praying and that didn\'t come down and I felt myself collapse to my bed and I felt my spirit come out of my body. And to make a long story short, my senses were aware of everything and I traveled down into the center of the earth.', 'Gerald Johnson'))
P('He says he felt heat but ' + fq('I didn\'t see any fire') + ', saw a burned man led by a demon on a chain, and heard demons singing music like R&B, and that he learned there that ' + fq('musicians on the earth, they get high and then they get lyrics and they think that it\'s coming from their soul or something, but it\'s coming straight from hell.') + ' Then the Lord spoke to him about the people who had hurt him.')
P('Hell is real, and it is down (' + r('Proverbs', 15, 24) + '). Johnson is right that it is not the last place: "the Death and the Hades were cast into the lake of the fire" (' + r('Revelation', 20, 14, 'Revelation 20:14-15') + '). But the Scripture is how we know these things, and the Scripture says there is fire. The rich man said,')
Q(darwin('Luke', 16, 23, 24))
P('A vision has to be tested by the word, not the word by the vision. Darwin Fish writes that visions of the night can come from God, from Satan, or from our own hearts (' + A('dreams', 'Dreams') + '). "They speak a vision of their own heart, not from the mouth of Yehvah" (' + r('Jeremiah', 23, 16) + '). And when Paul was caught up to paradise, he did not tell the story many times. He waited fourteen years, and then said he "heard inexpressible words, which it is not permitted for a man to speak" (' + r('2 Corinthians', 12, 4, '2 Corinthians 12:2-4') + ').')
P('Abraham told the rich man that a visitor from the dead would not persuade his brothers: "If they do not hear Moses and the prophets, neither will they be persuaded if someone rises from the dead" (' + r('Luke', 16, 31) + '). Men do not need a pastor\'s trip to hell to believe in it. They have the word of the one who said, "I am living unto the ages of the ages. Amen. And I have the keys of the death and of the Hades" (' + r('Revelation', 1, 18) + '). See ' + A('hell', 'Hell') + '.')

H('II', '"The Imagination Is The Mind Of The Devil"')
P('Peterson says,')
Q(fs('But most of the people know the devil by his voice, but they call him Jesus.', 'Jesse Lee Peterson'))
P('and ' + fq('The imagination is the mind of the devil.') + ' Johnson asks how Peterson knows which voice is God\'s, and says, ' + fq('So these things that you\'re saying now, they\'re not coming from the Bible.') + ' He is right to ask. Peterson teaches men to wait for a voice when they stop thinking. But God has already spoken:')
Q(rendering('', 'Hebrews', 1, 1, ref='Hebrews 1:1-2'))
P('A man knows the voice of God by the writings God breathed (' + r('2 Timothy', 3, 16) + '), not by a voice he hears when his mind is quiet. Both Johnson\'s vision and Peterson\'s voice are straw. "He who has my word, let him speak my word faithfully" (quoted at the top). See ' + FS('stephen-gadberry', 'He Has Fixed A Day') + ', section III.')

H('III', 'A Pastor\'s Wife Who Preaches')
P('Of his wife Johnson says, ' + fq('She\'s not a senior pastor, but she is a preacher.') + ' He names Deborah and Miriam. But "I do not permit a woman to teach, nor to have authority over a man" (' + r('1 Timothy', 2, 12) + '), and Paul says this is "the lord\'s commandments" (' + r('1 Corinthians', 14, 37) + '). See ' + FS('garland-hunt', 'Let A Woman Learn In Quietness') + '.')

H('IV', 'Conclusion')
P('Johnson believes in hell, in the lake of fire, and in the Bible as the word of God, and he is right to press Peterson on where his teaching comes from. But a night journey to hell is not the word of God, and he should not need it any more than Peterson needs the voice in his head. "What is the straw to the wheat?"')

finish('gerald-johnson', 'The Straw And The Wheat: Pastor Gerald Johnson On The Fallen State', 'The Straw And The Wheat',
       'Johnson\'s Vision Of Hell And Peterson\'s Voice Of God')
