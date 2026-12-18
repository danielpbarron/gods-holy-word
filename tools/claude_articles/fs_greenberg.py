# Builds docs/claude/fallenstate/arik-greenberg/index.html, answering The Fallen State episode
# "Dr. Arik Greenberg Joins Jesse! (#228)" (2021-07-23).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('228')

Q(darwin('Romans', 11, 23))

P('In July 2021 Jesse Lee Peterson had Dr. Arik Greenberg, founder of the <a href="https://www.instituteforreligioustolerance.org/">Institute for Religious Tolerance, Peace and Justice</a>' + site('https://www.instituteforreligioustolerance.org/', 'The website is that of the Institute for Religious Tolerance, Peace and Justice. Its front page does not name its founder, so it is matched to Dr. Greenberg by the name of the institute alone.') + ' and a doctor of religious studies, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 228</a>). '
  'Greenberg says he is both a Jew and a follower of Jesus. He believes Jesus is a son of God but not the only Son, that Paul taught the Jewish people do not need to believe in Jesus to be right with the Father, that Jews, Christians and Muslims worship the same God, that all men are naturally sons of God, that a man comes to God by being a good person, and that God is everything. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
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
P('Jesus said to the Jews of His own day, "if you do not believe that I am, you will die in your sins" (' + r('John', 8, 24) + '). Greenberg answers that John was written ' + fq('by whoever it was') + ', that the New Testament holds ' + fq('some ideas that are maybe a bit at odds with others') + ', and that ' + fq('Every time we open the Bible, we\'re picking and choosing.') + ' Of John\'s word that some are of the devil he says, ' + fq('I don\'t think that I agree with John') + '. But a man who picks and chooses is his own authority. ' + sq('the writing is not able to be destroyed', 'John', 10, 35) + ', and "Every writing is God-breathed" (' + r('2 Timothy', 3, 16) + '), John\'s Gospel as much as Paul\'s letters. See ' + FS('ray-comfort', 'Wide Is The Gate That Leads To Life') + '.')

H('III', '"I Have Trouble With The Idea Of The Only Son Of God"')
P('Greenberg says the Synoptic Gospels can be read as calling Jesus "a son of God," and that ' + fq('I have trouble with the idea of the only Son of God which we see in the Gospel of John.') + ' He points to Romans 8, where Jesus is "the firstborn among many brethren" (' + r('Romans', 8, 29) + '). But the Synoptics say what John says. In Mark, the Father says from heaven, "You are my beloved son" (' + r('Mark', 1, 11) + '), and in Jesus\' own parable the owner of the vineyard sends servant after servant, the prophets, and last of all his son:')
Q(darwin('Mark', 12, 6))
P('One beloved son, after all the prophets. That is why He is "the firstborn" of the brethren: they "become children of God" by believing in His name (' + r('John', 1, 12) + '), but He is the Son.')

H('IV', '"We Worship The Same God"')
P('Of Jews, Christians and Muslims Greenberg says,')
Q(fs('I believe that we come from the same God, I believe that we believe in the same God, we worship the same God, albeit from a different theological perspective.', 'Arik Greenberg'))
P('and he calls Muslims ' + fq('our brothers and sisters under the same God') + '. But the difference is not one of perspective. It is whether a man has God at all:')
Q(S('1 John', 2, 23))
P(sq('He who does not honor the son does not honor the father who sent him', 'John', 5, 23) + '. The Muslim says God has no son, and the Jew who rejects Jesus rejects the Son the Father sent. Neither has the Father. See ' + FS('tovia-singer', 'Pierced For His Own Transgressions') + '.')

H('V', '"Naturally Sons And Daughters Of God"')
P('Greenberg says,')
Q(fs('So I believe that we are naturally sons and daughters of God.', 'Arik Greenberg'))
P('and he appeals to Romans 8. But Romans 8 says who the sons are: ' + sq('For as many as are led by God\'s spirit, these are sons of God', 'Romans', 8, 14, 16) + '. They received ' + sq('a spirit of adoption', 'Romans', 8, 14, 16) + ', and no one adopts those who are already his by nature. ' + sq('For you are all sons of God through the faith in Christ Joshua', 'Galatians', 3, 26) + '. And John, with whom Greenberg does not agree, only wrote down what Jesus said: ' + sq('You are of the devil father', 'John', 8, 44) + '. Greenberg even says of Hitler that ' + fq('he therefore had to have good within him') + '. But ' + sq('There is none who does kindness. There is not even one', 'Romans', 3, 10, 12) + '.')

H('VI', '"By Being A Good Person"')
P('Asked how a man returns to the Father, Greenberg says,')
Q(fs('I think by being a good person and trying to understand God\'s message as best we can.', 'Arik Greenberg'))
P('and of peace, ' + fq('I think it\'s up to us to create that peace') + '. But God saves ' + sq('not out of works which are in righteousness which we did, but according to his mercy', 'Titus', 3, 5) + '. See ' + A('notbyworks', 'Salvation Is Not By Works') + '.')

H('VII', '"God Is Everything"')
P('Asked whether God is a man, Greenberg says,')
Q(fs('I think he is equally woman as he is man, as he is animal, as he is. God is in everything. God is everything.', 'Arik Greenberg'))
P('But God is not His creation. He is ' + sq('The God who made the world and all the things in it', 'Acts', 17, 24, 25) + ', and those who confuse the two ' + sq('worshiped and served the creature rather than the creator', 'Romans', 1, 25) + '. Greenberg\'s error is not that he finds the woman or the animal in God. God made male and female in His image (' + r('Genesis', 1, 27) + '), the Scripture speaks of Him in the feminine (' + r('Malachi', 4, 2) + '; ' + r('Proverbs', 8, 1) + '; see ' + A('GodFemale', 'God In The Feminine') + '), and the Horses of ' + r('Zechariah', 1, 8) + ' are called Yehvah of hosts (see ' + A('horses', 'The Horses of Zechariah 1 Are God!') + '). His error is saying "God is everything." The Horses of Zechariah are Yehvah, but the horses of the earth are not (' + r('Isaiah', 31, 3) + '). And the answer to Peterson\'s question is yes. God overwhelmingly speaks of Himself as a Man: ' + sq('Yehvah is a man of war', 'Exodus', 15, 3) + '. See ' + A('lordisaman', 'The LORD Is A Man') + '. Greenberg also says, ' + fq('I don\'t think I\'m the head of my wife.') + ' The Scripture says he is (' + r('Ephesians', 5, 23) + ').')

H('VIII', 'Conclusion')
P('Greenberg wants peace among the faiths, and he hopes the Jewish people, and all people, can come to the Father without the Son. Paul hoped for something better for them: that they would not "continue in the unbelief," and be grafted in again.')

finish('arik-greenberg', 'Grafted In By Unbelief: Dr. Arik Greenberg On The Fallen State', 'Grafted In By Unbelief',
       'The Errors Of Arik Greenberg')
