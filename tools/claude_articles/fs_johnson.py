# Builds docs/claude/fallenstate/gerald-johnson/index.html, answering The Fallen State episode
# "Pastor Gerald Johnson Joins Jesse! (#300)" (2023-03-03).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('300')

Q(rendering('', 'Jeremiah', 23, 28))

P('In March 2023 Jesse Lee Peterson had Gerald Johnson, senior pastor of <a href="https://faithculturechurch.org/">Faith Culture Church</a>,' + fn('The front page of this website does not name the pastor. It is matched to Gerald Johnson by a contact listing that gives his email address at that domain, and by his LinkedIn title, "Pastor Gerald Johnson - Faith Culture Church." An archived copy of the website is at <a href="https://archive.is/newest/https://faithculturechurch.org/">archive.is</a>.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 300</a>). '
  'Johnson tells of a night in 2016 when he felt his spirit leave his body and travel down to hell. He builds his teaching about hell, demons and music on that night. His wife is also a pastor, and he defends it by Deborah and Miriam. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"I Traveled Down Into The Center Of The Earth"')
P('Johnson says that in February 2016 he thought he was having a heart attack, and')
Q(fs('I started praying and that didn\'t calm it down, and I felt myself collapse to my bed, and I felt my spirit come out of my body. And to make a long story short, my senses were aware of everything and I traveled down into the center of the earth.', 'Gerald Johnson', words='I started praying and that didn\'t come down and I felt myself collapse to my bed and I felt my spirit come out of my body. And to make a long story short, my senses were aware of everything and I traveled down into the center of the earth.'))
P('He says he felt heat but ' + fq('I didn\'t see any fire') + ', saw a burned man led by a demon on a chain, and heard demons singing music like R&B, and that he learned there that ' + fq('musicians on the earth, they get high and then they get lyrics and they think that it\'s coming from their soul or something, but it\'s coming straight from hell.') + ' Then the Lord spoke to him about the people who had hurt him.')
P('Hell is real, and it is down (' + r('Proverbs', 15, 24) + '). Johnson is right that it is not the last place: "the Death and the Hades were cast into the lake of the fire" (' + r('Revelation', 20, 14, 'Revelation 20:14-15') + '). But the Scripture is how we know these things, and the Scripture says there is fire. It does not show demons there as keepers holding men on chains. The eternal fire ' + sq('was prepared for the Devil and his messengers', 'Matthew', 25, 41) + ', for their own torment. The rich man said,')
Q(darwin('Luke', 16, 23, 24))
P('A vision has to be tested by the word, not the word by the vision. Darwin Fish writes that visions of the night can come from God, from Satan, or from our own hearts (' + A('dreams', 'Dreams') + '). "They speak a vision of their own heart, not from the mouth of Yehvah" (' + r('Jeremiah', 23, 16) + '). And when Paul writes of a man in Christ who was caught up into the paradise fourteen years before, all he tells of it is that the man "heard inexpressible words, which it is not lawful for a man to speak" (' + r('2 Corinthians', 12, 4, '2 Corinthians 12:2-4') + ').')
P('Abraham told the rich man that a visitor from the dead would not persuade his brothers: "If they do not hear Moses and the prophets, neither will they be persuaded if someone rises from the dead" (' + r('Luke', 16, 31) + '). Men do not need a pastor\'s trip to hell to believe in it. They have the word of the one who said, "I am living unto the ages of the ages. Amen. And I have the keys of the death and of the Hades" (' + r('Revelation', 1, 18) + '). See ' + A('hell', 'Hell') + '.')

H('II', '"She Is A Preacher"')
P('Of his wife Johnson says, ' + fq('She\'s not a senior pastor, but she is a preacher.') + ' He defends it:')
Q(fs('I see women in leadership all throughout the Bible, not in leadership over the man, but I see them all throughout the Bible.', 'Gerald Johnson'))
Q(fs('You would have to ask God, why would he allow Deborah, the prophetess, to lead an entire nation or Miriam to lead an entire nation?', 'Gerald Johnson', 'You would have to ask God, why would he allow Dabora, the prophetess, to lead an entire nation or Mariam to lead an entire nation?'))
P('Miriam was a prophetess, and God says, ' + sq('I sent before you Moses, Aaron, and Miriam', 'Micah', 6, 4) + '. But where she is shown leading, ' + sq('all the women went out after her', 'Exodus', 15, 20, 21) + '. When she spoke against Moses, God struck her with leprosy (' + r('Numbers', 12, 1, 'Numbers 12:1-10') + '). Deborah judged Israel (' + r('Judges', 4, 4, 'Judges 4:4-5') + '), and when Barak would not go without her she told him, ' + sq('it will not be your glory upon the way which you go, for in a hand of a woman Yehvah shall sell Sisera', 'Judges', 4, 9) + '. Neither one is shown preaching in an assembly. And for the assembly there is a commandment, which no example sets aside:')
Q(S('1 Timothy', 2, 11, 12))
P('Johnson says the women he sees are ' + fq('not in leadership over the man') + '. But a woman who preaches to an assembly with men in it is teaching men. An overseer is to be ' + sq('a one-woman man', '1 Timothy', 3, 2) + ', and Paul says these things are ' + sq('the lord\'s commandments', '1 Corinthians', 14, 37) + '. See ' + FS('garland-hunt', 'Let A Woman Teach') + '.')

H('III', '"When I Gave My Heart To God"')
P('Johnson says, ' + fq('When I gave my heart to God, I did go to a church.') + ' That is how many speak. But the Scripture says who gives the new heart:')
Q(S('Ezekiel', 36, 26))

H('IV', 'Conclusion')
P('Johnson believes in hell, in the lake of fire, and in the Bible as the word of God, and he presses Peterson on where his teaching comes from: ' + fq('So these things that you\'re saying now, they\'re not coming from the Bible.') + ' The same must be asked of him. A night journey to hell is not the word of God, and Deborah is not a commandment. "What is the straw to the wheat?"')

finish('gerald-johnson', 'The Straw Is As The Wheat: Pastor Gerald Johnson On The Fallen State', 'The Straw Is As The Wheat',
       'The False Teaching Of Gerald Johnson')
