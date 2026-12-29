# Builds docs/claude/fallenstate/daniel-brandenburg/index.html, answering The Fallen State episode
# "Father Daniel Brandenburg Joins Jesse Lee Peterson! (#430)" (2025-11-14).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('430')
BLOOD = '<a href="../../atc/lordisaman/#vii-god-s-soul-god-s-blood">The LORD Is A Man, section VII</a>'

Q(rendering('', 'Revelation', 1, 18))

P('In November 2025 Jesse Lee Peterson had <a href="https://www.frdanielbrandenburg.com/">Father Daniel Brandenburg</a>,' + site('https://www.frdanielbrandenburg.com/', 'The website presents itself as the site of Fr. Daniel Brandenburg, LC, a Catholic missionary priest, and a press release for <i>Leader Like No Other</i> gives this address as his.') + ' a Catholic priest and the author of <i>Leader Like No Other</i>, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 430</a>). '
  'Brandenburg says that Christ died only in His humanity, that the word "father" Jesus forbade is a different word, that Mary is the mother of God and the new Eve who brings us back to God, that priests imitate Christ by not marrying, that heaven is not a place, and he rests his teaching again and again on the fathers of the church and two thousand years of tradition. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"He Can\'t Die In His Divinity"')
P('Peterson says that the real Christ never died. Brandenburg rightly calls that an old heresy, but in answering it he divides Christ:')
Q(fs('But the fathers of the church very clearly spoke out about, no, Jesus really, truly did die in his humanity. He can\'t die in his divinity, of course, because his divine nature is immortal.', 'Daniel Brandenburg'))
P('The Scripture does not divide Him that way. It does not say a nature died. It says He died: "I became dead, and behold, I am living unto the ages of the ages" (quoted at the top), and the One who says it says in the same breath, "I am the first and the last" (' + r('Revelation', 1, 17) + '). Paul told the elders of Ephesus to shepherd')
Q(darwin('Acts', 20, 28))
P('It was God\'s own blood. If only a humanity died, then no more than a man died for sins. See ' + BLOOD + ', "God\'s Soul, God\'s Blood."')

H('II', '"Call No Man Father"')
P('Peterson asks why priests are called father, ' + fq('when God said call no man father') + '. Brandenburg answers that in the Aramaic and Greek ' + fq('the word is not father') + ', ' + fq('It\'s a different word.') + ' But it is the same word. Jesus said,')
Q(darwin('Matthew', 23, 9))
P('The word He forbids is the very word He uses for "your Father who is in the heavens." Calling it "Billy Bob" in English does not change what the title means: a religious father over men\'s souls. That belongs to God alone.')

H('III', '"She\'s The Mother Of God"')
P('Brandenburg says Catholics do not worship Mary, but ' + fq('We honor Mary because she\'s the mother of God.') + ' He adds that the early fathers ' + fq('talk about how Mary is the new Eve, the new woman') + ', and that ' + fq('Mary is recognized as the new Eve, who brings us back into relationship with God through her son, Jesus.') + ' But when a woman honored Mary for being His mother, Jesus turned her away from it:')
Q(darwin('Luke', 11, 27, 28))
P('Mary herself called God "my Savior" (' + r('Luke', 1, 47) + '); she needed saving like everyone else. Scripture never calls her a new Eve. It calls Christ "the last Adam": "The last Adam became into a life-giving spirit" (' + r('1 Corinthians', 15, 45) + '). Mary brings no one back to God; "there is one God, and one mediator of God and men, a man, Christ Joshua" (' + r('1 Timothy', 2, 5) + ').')

H('IV', '"Christ Himself Never Got Married"')
P('Of his vow, Brandenburg says,')
Q(fs('Christ himself never got married. He didn\'t have sexual intimacy with anyone. And so we\'re imitating the life of Jesus in that total service to others.', 'Daniel Brandenburg', words='Christ himself never got married. He didn\'t have sexual intimacy with anyone. And so we\'re imitating the life of Jesus in that total service to other'))
P('But the Scripture does not say that Christ never married. It calls Him a bridegroom (' + r('Matthew', 9, 15) + '; ' + r('John', 3, 29) + '), and it names His wives. The assembly of believers is His wife (' + r('Ephesians', 5, 25, 'Ephesians 5:25-32') + '): ' + sq('the wedding of the lamb has come, and his wife has made herself ready', 'Revelation', 19, 7) + '. So is the holy city, the new Jerusalem: ' + sq('I will show you the woman, the bride of the lamb', 'Revelation', 21, 9) + '. And Christ is Yehvah, who says to Israel, ' + sq('I am a husband to you', 'Jeremiah', 3, 14) + ', who describes Himself married to two sisters, Israel and Judah (' + r('Jeremiah', 3, 6, 'Jeremiah 3:6-14') + '; ' + r('Ezekiel', 23, 1, 'Ezekiel 23:1-5') + '), and of whom it is written, ' + sq('For your Husbands, your Makers, Yehvah of hosts is his name', 'Isaiah', 54, 5) + '. He will be married to Israel again (' + r('Hosea', 2, 16, 'Hosea 2:16-20') + '). See <a href="../../atc/polygamy/#v-polygamy-today">Polygamy, section V</a> ("Christ does not have only one wife. He has two"), ' + A('divorce', 'Divorce & Remarriage') + ', and ' + A('heisholygods', 'He Is Holy Gods') + '. So a vow never to marry does not imitate Him.')
P('A man may stay unmarried to serve the Lord, and Paul did (' + r('1 Corinthians', 7, 7, '1 Corinthians 7:7-8') + '). But a church that requires it of its overseers is doing what Paul warned about:')
Q(rendering('', '1 Timothy', 4, 1, ref='1 Timothy 4:1-3'))
P('God\'s rule for an overseer is that he be "a one-woman man" (' + r('1 Timothy', 3, 2) + '). Peter, whom Rome calls its first pope, had a wife (' + r('Matthew', 8, 14) + '; ' + r('1 Corinthians', 9, 5) + '). See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + ', section IV, "Forbidding To Marry."')

H('V', '"The Fathers Of The Church"')
P('Asked where he got it that Jesus is God, Brandenburg says,')
Q(fs('Well, uh, 2000 years of Christianity, uh, consistently and constantly attesting to the fact that Jesus is God based upon the witness of scripture.', 'Daniel Brandenburg'))
P('He appeals to ' + fq('the constant witness of the fathers of the church') + ', says ' + fq('all Christians believe in the Trinity') + ', and tells Peterson his view is ' + fq('not coherent with Christian tradition for the last 2,000 years') + ' and ' + fq('contrary to scripture and tradition') + '. Jesus is God, but not because two thousand years of men have said so. The same fathers and the same tradition gave him Mary as the new Eve and a priesthood forbidden to marry. Jesus said of tradition,')
Q(S('Mark', 7, 8, 9))
P('The rule is ' + sq('not to think beyond what is written', '1 Corinthians', 4, 6) + '. See ' + A('earlychurchfathers', '"Early Church Fathers" were Catholic') + ' and ' + FS('calvin-robinson', 'Thus Says The Church') + '.')

H('VI', '"It\'s Not A Place"')
P('Asked where heaven is, Brandenburg says,')
Q(fs('It\'s not a place. It\'s a state.', 'Daniel Brandenburg'))
P('Jesus said, ' + sq('I go to prepare a place for you', 'John', 14, 2, 3) + '. He was taken up into it bodily while His disciples watched, and He will come from it ' + sq('in the manner in which you saw him go into the heaven', 'Acts', 1, 11) + '. A risen man with flesh and bones is somewhere. And the Scripture says far more of heaven than "a state." Heaven is God\'s throne (' + r('Isaiah', 66, 1) + '; ' + r('Matthew', 5, 34) + '), and Jesus said, ' + sq('whoever swears by the heaven, swears by the throne of God and by the one who sits on it', 'Matthew', 23, 22) + '. Daniel told Nebuchadnezzar he would be restored after he knew "that the Heavens rule" (' + r('Daniel', 4, 26) + '), that is, "that the Most High rules" (' + r('Daniel', 4, 25) + '). The son who came home said, ' + sq('I sinned against heaven', 'Luke', 15, 18) + '. Heaven is no condition of a man\'s soul. It is God Himself. See <a href="../../atc/throne/#ii-heaven">The Throne, Heaven, and the Kingdom Are God, section II</a>.')

H('VII', '"To Lead And Follow"')
P('Asked whether women were created to lead or to follow, Brandenburg says, ' + fq('The simple answer is both.') + ' and asked whether he would follow a woman, ' + fq('Yes.', 'Would you ever follow a woman? Yes.') + ' He says he has gone to a woman, a trained psychologist or a spiritual director, and told her his issues. But the Scripture says, ' + sq('I do not permit a woman to teach, nor to have authority over a man', '1 Timothy', 2, 12) + ', and gives the reason from creation (' + r('1 Timothy', 2, 13) + ').')

H('VIII', 'Conclusion')
P('Brandenburg is right that Christ truly died. But he splits the Christ who died, calls men by the title Jesus forbade, gives Mary a place Scripture gives only to Christ, forbids what God commands for overseers, and rests it all on the fathers. The Scripture\'s own word is enough: "I became dead, and behold, I am living unto the ages of the ages."')

finish('daniel-brandenburg', 'I Became Dead, But Only In Part: Father Daniel Brandenburg On The Fallen State', 'I Became Dead, But Only In Part',
       'The False Teaching Of Daniel Brandenburg')
