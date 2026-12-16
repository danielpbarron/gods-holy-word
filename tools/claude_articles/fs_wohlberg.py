# Builds docs/claude/fallenstate/steve-wohlberg/index.html, answering The Fallen State episode
# "Pastor Steve Wohlberg Joins Jesse! (#369)" (2024-08-16).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('369')

Q(darwin('John', 20, 28))

P('In August 2024 Jesse Lee Peterson had the Seventh-day Adventist pastor Steve Wohlberg on <i>The Fallen State</i> (<a href="' + EPU + '">episode 369</a>). '
  'In it Peterson says that nowhere does the Bible say Jesus is God, that God created His son, that Jesus has already returned, and that the devil is already destroyed. Wohlberg rightly answers these from the Scripture, but he says that the dead lie unconscious in their graves until the resurrection, and that he never gets angry. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', 'Jesus Is God')
P('Jesse Lee Peterson says,')
Q(fs('But it never said he was God. It said he\'s the Son, but nowhere in the Bible where it says Jesus is God.', 'Jesse Lee Peterson'))
P('Wohlberg rightly answers with John 1:1, "the Word was God." And Thomas said to the risen Christ, "My Lord and My God!" (quoted at the top). Paul says the Christ is "over all, God blessed unto the ages" (' + r('Romans', 9, 5) + '), and of the son the father says,')
Q(rendering('', 'Hebrews', 1, 8))
P('Peterson also says, ' + fq('when God created his Son') + '. But the son was not created. "All things were made through him, and without him not even one was made that was made" (' + r('John', 1, 3) + '). He said,')
Q(darwin('John', 8, 58))
P('"Joshua Christ is the same yesterday and today and to the ages" (' + r('Hebrews', 13, 8) + '). The son is God, and He has a God, His father (' + r('John', 20, 17) + '). He is not the father, as Wohlberg rightly says, and He is not a creature. "He is holy Gods" (' + r('Joshua', 24, 19) + '). See ' + A('heisholygods', 'He Is Holy Gods') + '.')

H('II', '"Jesus Has Already Returned"')
P('Peterson says,')
Q(fs('That everything is done and finished and Jesus has already returned.', 'Jesse Lee Peterson'))
P('and that the book of Revelation is past: ' + fq('But Revelation was speaking to those people who didn\'t have a chance to overcome because no sacrifice had been made for them.') + ' But Revelation was written after the sacrifice, to those who overcome "because of the blood of the lamb" (' + r('Revelation', 12, 11) + '), and it says, "Behold, he is coming with the clouds, and every eye will see him" (' + r('Revelation', 1, 7) + '). When He was taken up the messengers said,')
Q(darwin('Acts', 1, 11))
P('Wohlberg is right to answer with Titus 2:13, "waiting for the blessed hope and appearing of the glory of the great God and our Savior Joshua Christ." Peterson says, ' + fq('there\'s only one death and that\'s the death of the ego') + ', and ' + fq('He\'s already destroyed the devil.') + ' But "the last enemy is nullified, the death" (' + r('1 Corinthians', 15, 26) + '), at the resurrection, and the devil is not yet cast into the lake of fire (' + r('Revelation', 20, 10) + '). Until then,')
Q(rendering('', '1 Peter', 5, 8))
P('To say that the coming of the Lord and the resurrection are already past is the error Paul warned of:')
Q(rendering('', '2 Timothy', 2, 17, ref='2 Timothy 2:17-18'))

H('III', 'The Dead Are Not Asleep In The Grave')
P('But Wohlberg, explaining his video "Billy Graham Is Not In Heaven," says,')
Q(fs('And so I don\'t believe that when people die, their souls leave their bodies and float around and eventually go to heaven. I believe they\'re in their graves waiting for the resurrection', 'Steve Wohlberg'))
P('This is the Seventh-day Adventist teaching that the dead are unconscious. But Jesus said,')
Q(darwin('Luke', 16, 22, 23))
P('The bodies of both were buried, and both were awake. Paul desired "the departing and being with Christ, by much rather better" (' + r('Philippians', 1, 23) + '), and John saw "the souls of those who had been slaughtered," and they cried out to God (' + r('Revelation', 6, 9, 'Revelation 6:9-10') + '). The body sleeps in the grave until the resurrection (' + r('1 Thessalonians', 4, 16, '1 Thessalonians 4:16-17') + '), but the soul does not (' + r('Matthew', 10, 28) + '). '
  'Billy Graham is not in heaven, but that is because he preached a false gospel, not because the dead are asleep. See <a href="../../atc/adventists/#v-unconscious-dead-lie">Seventh-Day Adventists, section V</a> and ' + A('graham', 'Billy Graham a blind leader and false teacher') + '.')

H('IV', 'Anger')
P('Asked if he gets angry, Wohlberg says, ' + fq('I never get angry.') + ' and Peterson says,')
Q(fs('Human being anger is of their father to the devil.', 'Jesse Lee Peterson'))
P('But "Gods is a righteous judge, and a God who is indignant every day" (' + r('Psalms', 7, 11) + '), and Jesus looked around "with anger" (' + r('Mark', 3, 5) + '). "Be angry, and do not sin" (' + r('Ephesians', 4, 26) + '). See ' + FS('christian-democrats', 'Born From Above') + ', section III.')

H('V', 'Conclusion')
P('Peterson denies that Jesus is God and that He is coming again, and Wohlberg, who answers him from the Scripture on both, denies that the souls of the dead are awake. But "the souls of those who had been slaughtered" cry out under the altar, and "this Joshua who was taken up from you into the heaven, so shall he come."')

finish('steve-wohlberg', 'So Shall He Come: Pastor Steve Wohlberg On The Fallen State', 'So Shall He Come',
       'Jesse Lee Peterson Says Jesus Has Already Returned')
