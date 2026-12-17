# Builds docs/claude/fallenstate/arik-greenberg/index.html, answering The Fallen State episode
# "Dr. Arik Greenberg Joins Jesse! (#228)" (2021-07-23).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('228')

Q(darwin('Romans', 11, 23))

P('In July 2021 Jesse Lee Peterson had Dr. Arik Greenberg, founder of the Institute for Religious Tolerance, Peace and Justice and a doctor of religious studies, on <i>The Fallen State</i> (<a href="' + EPU + '">episode 228</a>). '
  'Greenberg says he is both a Jew and a follower of Jesus. He believes Jesus is a son of God but not the only Son, and that Paul taught the Jewish people do not need to believe in Jesus to be right with the Father. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"I Think Paul Believes That The Jewish People Don\'t Necessarily Have To Change"')
P('Greenberg points to Paul\'s olive tree in Romans 11, and says,')
Q(fs('So with that said, I think Paul, Paul I think believes that the Jewish people don\'t necessarily have to change and shift and focus exclusively on Jesus as their personal Lord and Savior in order to be okay with the Father.', 'Arik Greenberg'))
P('But in that very chapter Paul says why the natural branches were broken off: "for the unbelief they were broken off, and you have stood by the faith" (' + r('Romans', 11, 20) + '). And they come back the same way: "if they do not continue in the unbelief, they will be grafted in" (quoted at the top). Paul prayed for Israel\'s salvation because they were not saved:')
Q(darwin('Romans', 10, 1, 4))
P('"The gifts and the calling of the God are irrevocable" (' + r('Romans', 11, 29) + '), but the calling is to Christ. Peter told "all the house of Israel" that "God has made him both Lord and Christ, this Joshua whom you crucified" (' + r('Acts', 2, 36) + '), and of Him, "the salvation is not in any other" (' + r('Acts', 4, 12) + ').')

H('II', '"You Can Return To The Father Without Believing In The Son"')
P('Peterson says, ' + fq('And Jesus said himself that no man can return to the Father without believing in the Son.') + ' He is right:')
Q(darwin('John', 14, 6))
P('Jesus said to the Jews of His own day, "if you do not believe that I am, you will die in your sins" (' + r('John', 8, 24) + '). Greenberg answers that John was written ' + fq('by whoever it was') + ', and that ' + fq('Every time we open the Bible, we\'re picking and choosing.') + ' But "Every writing is God-breathed" (' + r('2 Timothy', 3, 16) + '), John\'s Gospel as much as Paul\'s letters. See ' + FS('ray-comfort', 'Not As A Word Of Men') + '.')

H('III', '"I Have Trouble With The Idea Of The Only Son Of God"')
P('Greenberg says the Synoptic Gospels can be read as calling Jesus "a son of God," and that ' + fq('I have trouble with the idea of the only Son of God which we see in the Gospel of John.') + ' He points to Romans 8, where Jesus is "the firstborn among many brethren" (' + r('Romans', 8, 29) + '). But the Synoptics say what John says. In Mark, the Father says from heaven, "You are my beloved son" (' + r('Mark', 1, 11) + '), and in Jesus\' own parable the owner of the vineyard sends servant after servant, the prophets, and last of all his son:')
Q(darwin('Mark', 12, 6))
P('One beloved son, after all the prophets. That is why He is "the firstborn" of the brethren: they "become children of God" by believing in His name (' + r('John', 1, 12) + '), but He is the Son. See ' + FS('rizza-islam', 'The Only Begotten Son') + '.')

H('IV', 'Conclusion')
P('Greenberg wants peace among the faiths, and he hopes the Jewish people can come to the Father without the Son. Paul hoped for something better for them: that they would not "continue in the unbelief," and be grafted in again.')

finish('arik-greenberg', 'Grafted In Again: Dr. Arik Greenberg On The Fallen State', 'Grafted In Again',
       'A Jewish Follower Of Jesus On Whether Israel Needs The Son')
