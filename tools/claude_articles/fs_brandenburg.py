# Builds docs/claude/fallenstate/daniel-brandenburg/index.html, answering The Fallen State episode
# "Father Daniel Brandenburg Joins Jesse Lee Peterson! (#430)" (2025-11-14).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('430')
BLOOD = '<a href="../../atc/lordisaman/#vii-god-s-soul-god-s-blood">The LORD Is A Man, section VII</a>'

Q(rendering('', 'Revelation', 1, 18))

P('In November 2025 Jesse Lee Peterson had Father Daniel Brandenburg, a Catholic priest and the author of <i>Leader Like No Other</i>, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 430</a>). '
  'They talk about his vow never to marry, why priests are called "father," Mary as "the mother of God" and "the new Eve," and whether Christ really died. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Real Christ Is Still Living. He Never Died."')
P('Peterson says that what died on the cross was only the ego, the false self:')
Q(fs('And so Christ died from an illusion, not the real Christ. The real Christ is still living. He never died.', 'Jesse Lee Peterson'))
P('This is the gospel turned upside down. Paul says the gospel by which men are saved is this,')
Q(rendering('', '1 Corinthians', 15, 3, ref='1 Corinthians 15:3-4'))
P('Jesus Himself said, "Thus it has been written, and thus it was necessary for the Christ to suffer and arise from the dead on the third day" (' + r('Luke', 24, 46) + '), and after He rose, "I became dead, and behold, I am living unto the ages of the ages" (quoted at the top). "the God demonstrates his own love for us, that while we were yet sinners, Christ died for us" (' + r('Romans', 5, 8) + '). If He never died, no one is saved.')
P('Brandenburg rightly calls Peterson\'s idea an old heresy, but then he divides Christ: ' + fq('He can\'t die in his divinity, of course, because his divine nature is immortal.') + ' Scripture does not divide Him that way. Paul told the elders of Ephesus to shepherd')
Q(darwin('Acts', 20, 28))
P('It was God\'s own blood. And the One who says "I became dead" says in the same breath, "I am the first and the last" (' + r('Revelation', 1, 17) + '). See ' + BLOOD + ', "God\'s Soul, God\'s Blood."')

H('II', '"Call No Man Father"')
P('Peterson asks why priests are called father, ' + fq('when God said call no man father') + '. Brandenburg answers that in the Aramaic and Greek ' + fq('the word is not father') + ', ' + fq('It\'s a different word.') + ' But it is the same word. Jesus said,')
Q(darwin('Matthew', 23, 9))
P('The word He forbids is the very word He uses for "your Father who is in the heavens." Calling it "Billy Bob" in English does not change what the title means: a religious father over men\'s souls. That belongs to God alone.')

H('III', '"She\'s The Mother Of God"')
P('Brandenburg says Catholics do not worship Mary, but ' + fq('We honor Mary because she\'s the mother of God.') + ' He adds that the early fathers ' + fq('talk about how Mary is the new Eve, the new woman') + ', and that ' + fq('Mary is recognized as the new Eve, who brings us back into relationship with God through her son, Jesus.') + ' But when a woman honored Mary for being His mother, Jesus turned her away from it:')
Q(darwin('Luke', 11, 27, 28))
P('Mary herself called God "my Savior" (' + r('Luke', 1, 47) + '); she needed saving like everyone else. Scripture never calls her a new Eve. It calls Christ the new Adam: "The last Adam became into a life-giving spirit" (' + r('1 Corinthians', 15, 45) + '). Mary brings no one back to God; "there is one God, and one mediator of God and men, a man, Christ Joshua" (' + r('1 Timothy', 2, 5) + ').')

H('IV', '"Christ Himself Never Got Married"')
P('Of his vow, Brandenburg says,')
Q(fs('Christ himself never got married. He didn\'t have sexual intimacy with anyone. And so we\'re imitating the life of Jesus in that total service to other', 'Daniel Brandenburg'))
P('A man may stay unmarried to serve the Lord, and Paul did (' + r('1 Corinthians', 7, 7, '1 Corinthians 7:7-8') + '). But a church that requires it of its overseers is doing what Paul warned about:')
Q(rendering('', '1 Timothy', 4, 1, ref='1 Timothy 4:1-3'))
P('God\'s rule for an overseer is that he be "a man of one woman" (' + r('1 Timothy', 3, 2) + '). Peter, whom Rome calls its first pope, had a wife (' + r('Matthew', 8, 14) + '; ' + r('1 Corinthians', 9, 5) + '). See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + ', section IV, "Forbidding To Marry."')

H('V', 'Conclusion')
P('Brandenburg is right that Christ truly died, and Peterson is wrong. But Brandenburg splits the Christ who died, calls men by the title Jesus forbade, gives Mary a place Scripture gives only to Christ, and forbids what God commands for overseers. The answer to both men is the same: "I became dead, and behold, I am living unto the ages of the ages."')

finish('daniel-brandenburg', 'I Became Dead: Father Daniel Brandenburg On The Fallen State', 'I Became Dead',
       'A Catholic Priest On Christ\'s Death, The Title "Father," Mary, And Celibacy')
