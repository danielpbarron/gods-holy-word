# Builds docs/claude/fallenstate/exorcist/index.html, answering The Fallen State episode
# "EXORCIST, Brother Carlos Oliveira, Joins Jesse! (#229)" (2021-07-30).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('229')

Q(darwin('Matthew', 8, 16))

P('In July 2021 Jesse Lee Peterson had <a href="https://www.dailylivechurch.com/">Carlos Oliveira</a>,' + site('https://www.dailylivechurch.com/', 'His GodTube channel, which describes him as a Christian exorcist and deliverance minister, gives this website as his, and the website names Brother Carlos (Carlos A. Oliveira) as the one who runs the ministry.') + ' a deliverance minister who calls himself an exorcist, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 229</a>). '
  'Oliveira says that after he was saved he found he had many demons in him, that demons leave through the mouth, the ears, vomiting or yawning, that he can cast demons out of his son and his wife because they are under his authority, that God is not seen because He is a spirit, and that the real man is a spirit and not his flesh. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"I Found Out That I Had A Lot Of Demons In Me"')
P('Oliveira says he was saved in 1989,')
Q(fs('And then right after that, I joined a church and started working and learning about deliverance and then I found out that I had a lot of demons in me and I needed to find a way to get them out.', 'Carlos Oliveira', words='And then right after that, I joined a church and start working and learning about deliverance and then I found out that I had a lot of demons in me and I needed to find a way to get them out.'))
P('Demons are real, and Jesus cast them out. But a man God has saved is not a house for them:')
Q(rendering('', '2 Corinthians', 6, 15, ref='2 Corinthians 6:15-16'))
P('When Christ takes a man, the strong one has already been bound and robbed:')
Q(darwin('Luke', 11, 21, 22))
P('God "delivered us out of the authority of the darkness" (' + r('Colossians', 1, 13) + '), and "he who was born of the God keeps himself, and the evil one does not touch him" (' + r('1 John', 5, 18) + '). "Greater is he who is in you than he who is in the world" (' + r('1 John', 4, 4) + '). A man full of demons after his "salvation" was not yet born from above.')

H('II', '"Through Diarrhea Or Through Vomiting Or Coughing Or Yawning"')
P('Oliveira says,')
Q(fs('When you cast a demon out, for the most part, that demon is gonna come out through your mouth or through your ears or through diarrhea or through vomiting or coughing or yawning.', 'Carlos Oliveira', words='When you cast a demon out, for the most part, that demon is going to come out through your mouth or through your ears or through diarrhea or through vomiting or coughing or yawning.'))
P('and that he has authority over the demons in his son and his wife because ' + fq('he is my son, my bloodline, he\'s under my spiritual authority') + '. None of this is in the Scripture. Jesus "cast out the spirits with a word" (quoted at the top). There is no teaching of exits through the body, of a bloodline authority, or of a ministry of casting demons out of believers. There is a warning about men who used Jesus\' name as a formula:')
Q(darwin('Acts', 19, 13, 16))
P('And Jesus said that when an unclean spirit goes out from a man and comes back to find its house "empty," it takes along "seven more spirits more evil than himself," and ' + sq('the latter state of that man becomes worse than the first', 'Matthew', 12, 43, 45) + '. The answer to demons is not deliverance sessions but the new birth.')

H('III', '"Your Real You Is A Spirit, Not Your Flesh"')
P('Oliveira says,')
Q(fs('I mean, you could see everything, but nobody here can see you because your real you is a spirit, not your flesh.', 'Carlos Oliveira'))
P('But God "formed the man, dust from the ground, and breathed in his nostrils the breath of life; and the man became a living soul" (' + r('Genesis', 2, 7) + '). Man is not a spirit wearing a body. "The soul of the flesh is in the blood" (' + r('Leviticus', 17, 11) + '). And when Christ rose, He showed His disciples that He was not a spirit:')
Q(darwin('Luke', 24, 39))
P('See <a href="../../atc/lordisaman/#vii-god-s-soul-god-s-blood">The Lord Is A Man of War, section VII</a>.')

H('IV', '"Because God Is A Spirit"')
P('Asked why Jesus is not seen, Oliveira says, ' + fq('Because he\'s a spirit.') + ' and of God,')
Q(fs('Okay why is that that you don\'t see God because God is a spirit unless he wants to reveal himself to you', 'Carlos Oliveira'))
P('But the risen Jesus said the opposite of Himself, that a spirit does not have flesh and bones as He has (quoted above). And God has been seen, and He has feet:')
Q(S('Exodus', 24, 10, 11))
P('Jesus said, ' + sq('He who has seen me has seen the father', 'John', 14, 9) + '. See ' + A('lordisaman', 'The LORD Is A Man') + '.')

H('V', 'Conclusion')
P('Oliveira has seen real evil, and Peterson rightly asks him about the anger that drove him to beat his wife and children. But the cure the Scripture gives is not a minister who drives out demons through coughing and yawning. It is God, who delivers a man "out of the authority of the darkness" and makes him His temple.')

finish('exorcist', 'He Cast Them Out With A Cough: Exorcist Carlos Oliveira On The Fallen State', 'He Cast Them Out With A Cough',
       'The False Teaching Of Carlos Oliveira')
