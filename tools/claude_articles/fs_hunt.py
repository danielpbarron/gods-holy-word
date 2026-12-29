# Builds docs/claude/fallenstate/garland-hunt/index.html, answering The Fallen State episode
# "Bishop Garland Hunt Joins Jesse Lee Peterson! (#463)".
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('463')
WOMEN = '<a href="../../atc/women/#iii-submission">Scriptural View Of Women</a>'

Q(S('1 Timothy', 2, 11, 12))

P('Jesse Lee Peterson had Bishop Garland Hunt of <a href="https://thefathershouseatl.org/">The Father\'s House</a>' + site('https://thefathershouseatl.org/', 'The leadership page of the website names Bishop Garland R. Hunt as senior pastor of The Father\'s House, in Peachtree Corners, Georgia, outside Atlanta.') + ' in Atlanta on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 463</a>). '
  'Hunt and his wife are co-pastors. He says God called her to preach, that "a calling is not based on gender," that Paul\'s command of silence was Hebrew tradition, and that a woman can be an evangelist, a pastor or a prophet. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"A Calling Is Not Based On Gender"')
P('Hunt says of his wife, ' + fq('So when we started the church, we began a church as co-pastors.') + ' Asked why, he says, ' + fq('Because she\'s called of God, too.') + ' and,')
Q(fs('Because I believe that God also has a calling, and a calling is not based on gender, the calling is based on the anointing.', 'Garland Hunt'))
P('He points to Jeremiah, called from the womb. But Jeremiah was a man, and God\'s word to him says nothing of women pastors (' + r('Jeremiah', 1, 5) + '). Where God speaks of who may teach and rule in the assembly, He does base it on man and woman. After the words quoted at the top Paul gives the reason:')
Q(S('1 Timothy', 2, 13, 14))
P('The overseer must be ' + sq('a one-woman man', '1 Timothy', 3, 2) + ', and so must the elder (' + r('Titus', 1, 6) + '). A "calling" or an "anointing" that sends a woman to do what God forbids is not from God. See Darwin Fish, ' + WOMEN + ', section III.C, "Submission In The Church."')

H('II', '"It Was Hebrew Tradition"')
P('<span id="ii-it-was-the-hebrew-tradition"></span>Paul wrote,')
Q(S('1 Corinthians', 14, 34, 35))
P('Hunt says of this, ' + fq('No, it was Hebrew tradition that there was separation.', 'No, it was the Hebrew tradition that there was separation.') + ' and,')
Q(fs('And that he did keep the order of the church, but that did not subjugate her to not have the ability to speak on behalf of the Lord.', 'Garland Hunt', 'And he did keep the order of the church, but that did not subjugate her to not have the ability to speak on behalf of the Lord.'))
P('Paul does not give a tradition as his reason. He gives the law, ' + sq('just as also the law says', '1 Corinthians', 14, 34) + ', and in the letter to Timothy he gives the creation and the fall. He does not say the women are to sit apart. He says they are to be silent, and that it is ' + sq('shameful for women to speak in assembly', '1 Corinthians', 14, 35) + '. And he says whose word it is:')
Q(S('1 Corinthians', 14, 37))

H('III', '"A Woman Can Be A Pastor"')
P('Hunt says,')
Q(fs('I do believe that God calls Esther, I mean, you\'d call different women.. Deborah as a judge.', 'Garland Hunt', words='I do believe that God calls Esther, I mean, you\'d go different women in Deborah as a judge.'))
P('and, ' + fq('He\'s called women to do even those that first proclaim, he first appeared to women.') + ' and, of the gifts in Ephesians 4, ' + fq('so a woman can be an evangelist, a woman can be a pastor, a woman can be a prophet', words='so a woman can be an evangelist a woman can be a pastor woman can be a prophet'))
P('None of these proves it. Esther was a queen who obeyed Mordecai (' + r('Esther', 2, 20) + '). The Scripture does not show her teaching in an assembly. Yehvah raised up the judges (' + r('Judges', 2, 16) + '), and Deborah was judging Israel (' + r('Judges', 4, 4) + '), and He still puts women in authority (' + r('Romans', 13, 1) + '). That is not to say it is a good thing. Isaiah counts it a mark of a people led astray: ' + sq('women rule over them', 'Isaiah', 3, 12) + '. But we are told, ' + sq('do not resist the evil one', 'Matthew', 5, 39) + ', and so we are to ' + sq('be subject to higher authorities', 'Romans', 13, 1)[:-1].replace(' (', ' even when they are bad (') + '), though there are exceptions, for against love ' + sq('there is no law', 'Galatians', 5, 22, 23) + '. The risen Christ did appear first to Mary Magdalene (' + r('Mark', 16, 9) + '), and He told the women, ' + sq('Go, announce to my brethren that they should go into Galilee', 'Matthew', 28, 10) + '. That was an errand, not a pulpit. When a witness of His resurrection was to be chosen in Judas\'s place, it had to be one ' + sq('of the men', 'Acts', 1, 21) + '.')
P('There were women who prophesied. Philip had ' + sq('four virgin daughters who prophesied', 'Acts', 21, 9) + ', and a woman may pray or prophesy with her head covered (' + r('1 Corinthians', 11, 5) + '). Older women are to be ' + sq('teachers of good, so that they may train the young women', 'Titus', 2, 3, 4) + '. But Ephesians 4:11 does not say a woman may be a shepherd over men, and the same apostle wrote, "I do not permit a woman to teach, nor to have authority over a man."')

H('IV', '"Once You Give Your Life To Jesus"')
P('Hunt says of his own beginning, ' + fq('Now, I had just given my life to the Lord just to show you my confusion.') + ' and later,')
Q(fs('Once you give your life to Jesus, the Lord gives you power over sin and death.', 'Garland Hunt'))
P('The new birth does not begin with a man giving something to the Lord. It begins with God: ' + sq('You did not choose me, but I chose you', 'John', 15, 16) + ', and')
Q(S('John', 1, 12, 13))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

H('V', 'Conclusion')
P('Hunt sets a "calling" above what the Scripture plainly says, and explains the commandment away as a custom of the Hebrews. But Paul wrote ' + sq("the lord's commandments", '1 Corinthians', 14, 37) + ', and the commandment is, ' + sq('Let a woman learn in quietness in all submission', '1 Timothy', 2, 11) + '.')

finish('garland-hunt', 'Let A Woman Teach: Bishop Garland Hunt On The Fallen State', 'Let A Woman Teach',
       'The False Teaching Of Garland Hunt')
