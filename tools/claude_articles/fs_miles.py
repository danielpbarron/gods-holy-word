# Builds docs/claude/fallenstate/krissy-miles/index.html, answering The Fallen State episode
# "Pastor Krissy Miles Joins Jesse Lee Peterson on The Fallen State! (#434)" (2025-12-19).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('434')

Q(S('1 Timothy', 2, 12, 14))

P('In December 2025 Jesse Lee Peterson had Krissy Miles, executive pastor of <a href="https://nfluencechurch.org/">Nfluence Church</a>,' + site('https://nfluencechurch.org/', 'The website names Krissy Miles as executive pastor of Nfluence Church, in Granger, Indiana, and Lucas Miles as its senior pastor.') + ' on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 434</a>). '
  'Miles says she was called by God to be a pastor, that the Bible teaches there is no difference between male and female, that Adam is to blame for Eve\'s confusion, that a man is born again by inviting Jesus to be his Lord, that God is "one God, three persons," and that we can do greater works than God. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"I Was Definitely Called By God"')
P('Peterson asks whether she went to school to be a pastor or was called by God. Miles answers,')
Q(fs('I was definitely called by God.', 'Krissy Miles'))
P('and later, ' + fq('Well, I do because I\'m a pastor') + '. God does not call a woman to what He has forbidden to women. The passage at the top is His word on it, and He says it again:')
Q(S('1 Corinthians', 14, 34, 35))
P('Paul says the things he writes are ' + sq("the lord's commandments", '1 Corinthians', 14, 37) + '. An overseer is to be ' + sq('a one-woman man', '1 Timothy', 3, 2) + '. A woman who says God called her to pastor is saying that God called her to break His commandment. See <a href="../../atc/women/#ii-authority">Scriptural View Of Women, section II</a>, and ' + FS('garland-hunt', 'Let A Woman Teach') + '.')

H('II', '"No Difference Between Male And Female"')
P('Asked whether she obeys her husband, Miles says,')
Q(fs('I do. We are mutually submitted to one another, as Scripture says, but no, we definitely fall underneath the headship and the authority that Scripture offers in a mutually submissive relationship, right? So the Bible teaches that there is no difference between male and female.', 'Krissy Miles'))
P('She grants that there are physical and emotional differences, but says, ' + fq('spiritually speaking, we\'re obviously one in Christ Jesus.') + ' Paul did write, ' + sq('there is not male and female; for you are all one in Christ Joshua', 'Galatians', 3, 28) + '. That is about who is in Christ. It is not about who is head. The same apostle wrote,')
Q(S('Ephesians', 5, 22, 24))
P('There is ' + sq('being subject to one another in fear of Christ', 'Ephesians', 5, 21) + ', said to all. But no verse says, "Husbands, be subject to your wives." It says ' + sq('head of a woman is the man', '1 Corinthians', 11, 3) + '. The wife is subject "in everything," and that is not a "mutually submissive relationship." See <a href="../../atc/women/#iii-submission">Scriptural View Of Women, section III</a>.')

H('III', '"Blame Adam"')
P('Speaking of the garden, Miles says,')
Q(fs('I said, if anybody\'s gonna be at fault, you should blame Adam for not explaining the tree very well to Eve that she was so confused when the serpent came to her.', 'Krissy Miles', words='I said, if anybody\'s gonna be at fault, you should blame Adam for not explaining the tree very well to Eve that she was so confused when the snooper came to her.'))
P('Scripture does not say Adam explained the tree poorly. The woman knew the command, for she repeated it to the serpent (' + r('Genesis', 3, 2, 'Genesis 3:2-3') + '). What Scripture says is that the serpent deceived her: ' + sq('The serpent deceived me and I ate', 'Genesis', 3, 13) + '. Her deceiver was the serpent, not Adam. God did hold Adam at fault, but for a different thing:')
Q(S('Genesis', 3, 17))
P('Adam\'s fault was that he listened to his wife and ate. And God gives the woman\'s deception as a reason women are not to teach: ' + sq('Adam was not deceived, but the woman, being deceived, came to be in transgression', '1 Timothy', 2, 14) + '. Miles turns the account around to excuse the woman, and she does it as a woman teaching.')

H('IV', '"Inviting Him To Be The Lord Of My Life"')
P('Miles says of herself, ' + fq('And so when I came to know the Lord and I gave my life to him, it was just like a brand new experience.') + ' Asked how she knows she is born again, she says,')
Q(fs('We say, I\'m repenting from my past ways and I\'m asking Jesus to not only come in and wash me clean from my past sin, but I\'m also inviting him to be the Lord of my life.', 'Krissy Miles'))
P('and, ' + fq('It\'s one thing to make Jesus our savior. We also have to know how to make him our Lord, which means that we continue to follow him.') + ' No man makes Christ Lord. ' + sq('God has made him both Lord and Christ', 'Acts', 2, 36) + '. And she says,')
Q(fs('God will never force anything on us. He\'ll never make us do anything that we don\'t wanna do. We have free will.', 'Krissy Miles'))
P('But the new birth is not by a man\'s will:')
Q(S('John', 1, 12, 13))
Q(S('John', 6, 44))
P(sq('So then, it is not of the one who wills, nor of the one who runs, but of God who has mercy', 'Romans', 9, 16) + '. Those who believed in Antioch were ' + sq('as many as were appointed unto eternal life', 'Acts', 13, 48) + '. See ' + A('whatmustido', 'What Must I Do To Be Saved?') + ' and <a href="../../atc/calvinarmin/#i-total-depravity-or-free-will-calvinists-contend">Calvinism &amp; Arminianism, section I</a>.')

H('V', '"One God, Three Persons"')
P('Peterson asks whether she believes in the order of God in Christ, Christ in man, man over woman. Miles answers with a creed:')
Q(fs('I believe in the Trinity and I believe that in the Trinity, in the Godhead, there are co-equal, co-eternal persons of the Godhead that are all equal, all God.', 'Krissy Miles'))
P('Asked where she got the Trinity, she says, ' + fq('This, this, this is a word in a terminology that was, you know, brought forth by church councils, right?') + ' and, ' + fq('You don\'t have to use the word Trinity to know that God is three persons, that God is.') + ' and, ' + fq('This is an Orthodox biblical position.'))
P('Miles is right, against Peterson, that the holy spirit is God. But "one God, three persons" and "co-equal, co-eternal persons" are the words of councils, as she says herself, and councils are no authority. The error is not in speaking of persons, for a person who is God is a God. The error is the creed\'s, which forbids saying so: "they are not three Gods, but one God." The Scripture never says that. It says, ' + sq('he is holy Gods', 'Joshua', 24, 19) + '. And where she was asked about order, Scripture gives one: ' + sq('the head of every man is the Christ, and head of a woman is the man, and Christ\'s head is the God', '1 Corinthians', 11, 3) + '. See <a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>.')

H('VI', 'Greater Works Than God?')
P('Peterson asks, could we do greater works than God? Miles answers,')
Q(fs('On this earth, yes, we can. We can do greater works... Yes, of course we can. Because we\'re bringing people into salvation through the message of the cross, we\'re doing greater works than he did.', 'Krissy Miles', words='On this earth, yes, we can. We can do greater works than God. Yes, of course we can. Because we\'re bringing people into salvation through the message of the cross, we\'re doing greater works than he did.'))
P('Christ said,')
Q(S('John', 14, 12))
P('He did not say "greater than God."' + fn('Not that such a thing is beyond God. ' + sq('with God nothing shall be impossible', 'Luke', 1, 37) + ', so He is able to create someone who can do greater things than Himself. For example, He created Jacob, who prevailed over Him in a wrestling match. "Then Jacob was left alone, and a man wrestled with him until the rising of dawn. And when he saw that he did not prevail, he touched the socket of his thigh" (' + r('Genesis', 32, 24, 'Genesis 32:24-25') + '). And He said to Jacob, "you have struggled with Gods and with men and have prevailed" (' + r('Genesis', 32, 28, 'Genesis 32:28') + '). See also ' + sq('in his strength he struggled with Gods. And he struggled with the messenger and prevailed', 'Hosea', 12, 3, 4) + '. But that is not what Christ said in John 14:12.') + ' Two verses before, He said whose works they are: ' + sq('the father who remains in me, he does the works', 'John', 14, 10) + '. And of those who believe He said, ' + sq('apart from me, you are not able to do anything', 'John', 15, 5) + '. No man brings anyone into salvation.' + fn('Scripture does speak of men saving others. Paul wrote, ' + sq('If somehow I might provoke to jealousy my flesh and save some of them', 'Romans', 11, 14) + ', and ' + sq('I have become all things to all, so that by all means I might save some', '1 Corinthians', 9, 22) + '. He told Timothy, ' + sq('for doing this, you will save both yourself and those who hear you', '1 Timothy', 4, 16) + '. See also ' + sq('how do you know, wife, whether you will save the husband?', '1 Corinthians', 7, 16) + '; ' + sq('the one who turned back a sinner out of the wandering of his way will save a soul from death', 'James', 5, 20) + '; and ' + sq('others save with fear, snatching them out of fire', 'Jude', 1, 23, ref='Jude 23') + '. Yet nothing happens outside of God\'s control. ' + sq('Who is this who said, and it was, if my Lords did not command it?', 'Lamentations', 3, 37) + ' No one comes to Christ ' + sq('unless the father who sent me drags him', 'John', 6, 44) + '. So when a man saves another, it is God who does it through him, as the verses that follow say.') + ' ' + sq('the Lord was adding the ones being saved daily to the assembly', 'Acts', 2, 47) + ', and')
Q(S('1 Corinthians', 3, 6, 7))
P('Whatever works a believer does, God does them, and no work of God is greater than God.')

H('VII', 'Conclusion')
P('Miles says God called her to do what God forbids a woman to do. She makes husband and wife mutually subject, blames Adam where God says the woman was deceived, has a man born again by his own invitation, confesses a creed of councils, and says we can do greater works than God. ' + sq('I do not permit a woman to teach', '1 Timothy', 2, 12) + '.')

finish('krissy-miles', 'The Woman Was Not Deceived: Pastor Krissy Miles On The Fallen State', 'The Woman Was Not Deceived',
       'The False Teaching Of Krissy Miles')
