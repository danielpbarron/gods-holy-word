# Builds docs/claude/fallenstate/ray-comfort/index.html, answering The Fallen State episode
# "Ray Comfort of Living Waters Ministry Talks Christianity, Sin, Racism, Trump & Politics! (#144)" (2019-09-27).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('144')

Q(S('Matthew', 7, 13, 14))

P('In September 2019 Jesse Lee Peterson had Ray Comfort of <a href="https://livingwaters.com/">Living Waters</a>' + site('https://livingwaters.com/', 'The website is that of Living Waters, an evangelism ministry, and it carries Ray Comfort\'s name on its articles and on its video channel. It does not state his office on its front page.') + ' on <a href="https://thefallenstate.tv/"><i>The Fallen State</i></a>' + site('https://thefallenstate.tv/', 'The show\'s own podcast feed gives this address as its website, and the front page calls itself "The Fallen State TV weekly web series hosted by Jesse Lee Peterson."') + ' (<a href="' + EPU + '">episode 144</a>). '
  'Comfort preaches in the open air at Huntington Beach and takes people through the Ten Commandments. In this hour he says little that is contrary to the Scripture, and much that is right against Peterson. His false teaching is in what he will not say. Darwin Fish has an article on him, ' + A('raycomfort', 'Ray Comfort, A False Evangelist') + ', and this article follows it. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', 'What Comfort Says Rightly')
P('Peterson asks, ' + fq('Is the Bible the word from God or is the Bible the word of God?') + ' Comfort answers, ' + fq('Both.') + ' When Peterson says the word of God is within him, Comfort says, ' + fq('I check up on it in Scripture if I say something make sure it\'s in the Bible') + '. That is what the Bereans did, ' + sq('daily examining the writings, if they have these things so', 'Acts', 17, 11) + '. He tells Peterson that homosexuals, adulterers and thieves will not inherit the kingdom of God, that men are to do the teaching in the assembly, and that a man is to examine himself by his fruit and not by ' + fq('your decision card') + '. All of that is so.')

H('II', '"But God Has His Church"')
P('Peterson asks what is wrong with the Christian churches today. Comfort names abortion, blasphemy, and a lack of the fear of God, and then says,')
Q(fs('But God has his church, He knows those that are His.', 'Ray Comfort'))
Q(fs('And He\'s gonna sort them out on the day of judgment.', 'Ray Comfort'))
P('The verse he has in mind does not stop where he stops:')
Q(S('2 Timothy', 2, 19))
P('Those who are His depart from unrighteousness now. They do not wait in the churches of the broad way to be sorted out later. Comfort\'s ministry is "interdenominational," and he has written that on the charismatic issue, prophecy, and predestination, "I don\'t have an opinion because I don\'t want to divide the Body of Christ," and that he refers doctrinal issues "back to the local pastors" (both quoted in Darwin\'s article). So in this hour he will name the sins that every denomination already condemns, but he never tells Peterson\'s audience which churches teach a false way. He sends men who hear him to whatever church is near.')
P('But there is ' + sq('one lord, one faith, one immersion', 'Ephesians', 4, 4, 5, ref='Ephesians 4:5') + ', not many. The man who loves the truth says, ' + sq('I hate every false path', 'Psalms', 119, 104) + '. He is commanded ' + sq('to contend for the faith once for all delivered to the saints', 'Jude', 1, 3, ref='Jude 3') + ', and to mark and turn aside from those who teach otherwise (' + r('Romans', 16, 17) + '). And of the one who brings another teaching,')
Q(S('2 John', 1, 10, 11))
P('The way is narrow, and few find it (quoted at the top). A preacher who will not say which way is false leaves men on the broad one.')

H('III', '"I Just Share The Gospel"')
P('Comfort says, ' + fq('I don\'t try and get decisions from people or talk them into anything.') + ' and ' + fq('I don\'t make the seed grow. God makes the seed grow.') + ' That is right as far as it goes (' + r('1 Corinthians', 3, 6, '1 Corinthians 3:6-7') + '). But the apostles did not plant and then hand the hearer to any teacher at hand. Paul warned ' + sq('night and day', 'Acts', 20, 31) + ' of the wolves who would come, and he named false teachers by name (' + r('2 Timothy', 2, 17, '2 Timothy 2:17-18') + '). The good news comes with ' + sq('teaching them to keep all things which I commanded you', 'Matthew', 28, 20) + '.')

H('IV', 'Conclusion')
P('In this episode Ray Comfort defends the Bible against a man who calls it a roadmap, and he should. But he is a guide who points men to the gate and will not tell them which roads beyond it lead to destruction. "Everyone who transgresses and does not remain in the teaching of the Christ does not have God" (' + r('2 John', 1, 9, '2 John 9') + ').')

finish('ray-comfort', 'Wide Is The Gate That Leads To Life: Ray Comfort On The Fallen State', 'Wide Is The Gate That Leads To Life',
       'The False Teaching Of Ray Comfort')
