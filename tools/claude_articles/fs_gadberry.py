# Builds docs/claude/fallenstate/stephen-gadberry/index.html, answering The Fallen State episode
# "Father Stephen Gadberry Joins Jesse Lee Peterson! (#429)" (2025-11-07).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('429')

Q(darwin('Matthew', 23, 9))

P('In November 2025 Jesse Lee Peterson had Stephen Gadberry, a Catholic priest and Air Force veteran, on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 429</a>). '
  'Gadberry speaks for the Catholic Church: the pope and the hierarchy, a Spirit given in baptism, sacraments by which priests give spiritual life and so are called fathers, and a priesthood that does not marry. Asked where he learned that Jesus is God, he says it is what he was taught in the church, by those who know more than he does. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"The Pope Is This Figurehead"')
P('Peterson asks why priests need popes. Gadberry answers,')
Q(fs('The hierarchy is an actual structure that it reveals and shows the unity of the church. You know, where it\'s many members, many parts, but one body. And that\'s what Christ prayed for, you know, in John 17. That all should be one. And the Pope is this figurehead, the servant of the servants of God.', 'Stephen Gadberry'))
P('The body does have a head, and the Scripture names him: ' + sq('he is the head of the body, the assembly', 'Colossians', 1, 18) + '. The body grows up ' + sq('into him in all things, who is the head, the Christ', 'Ephesians', 4, 15, 16) + '. Christ prayed for the unity of those the father gave Him (' + r('John', 17, 9, 'John 17:9-11') + '), not for a hierarchy under a bishop in Rome. Peter, whom Rome calls the first pope, called himself ' + sq('the fellow elder', '1 Peter', 5, 1, 3) + ' and told elders not to be ' + sq('lording it over the allotments', '1 Peter', 5, 1, 3) + '. See ' + A('catholicism', 'Roman Catholicism Leads to Hell') + '.')

H('II', '"We Give People Spiritual Life"')
P('Peterson asks why priests are called father when Jesus said to call no man father (quoted at the top). Gadberry says, ' + fq('That verse refers in that time to making people your God.') + ' and then,')
Q(fs('And through the sacraments that we celebrate, of baptism, of marriage, of Eucharist, of confessions, of anointing of the sick, we generate spiritual life. We give people spiritual life. We give them this spiritual energy. So therefore spiritually we\'re the fathers because we give them that life.', 'Stephen Gadberry', words='And through the sacraments that we celebrate a baptism of marriage, of Eucharist, of confessions, of anointing of the sick, we generate spiritual life. We give people spiritual life. We give them this spiritual energy. So therefore spiritually we\'re the fathers because we give them that life.'))
P('That is exactly the fatherhood Jesus forbids men to claim: "for one is your father, who is in the heavens." No priest generates spiritual life. God does, and not through rites: ' + sq('Having willed, he brought us forth by a word of truth', 'James', 1, 18) + '. Men are ' + sq('begotten again, not out of corruptible seed, but incorruptible, through a living word of God', '1 Peter', 1, 23) + '. And He saves ' + sq('not out of works which are in righteousness which we did, but according to his mercy', 'Titus', 3, 5) + '. See ' + FS('daniel-brandenburg', 'I Became Dead, But Only In Part, section II').replace('/">', '/#ii-call-no-man-father">') + ', where another priest answers the same question another way.')

H('III', '"If ... You\'re Baptized In Christ"')
P('Gadberry says,')
Q(fs('If you\'re alive as a human being and you\'re baptized in Christ, you have the indwelling of the Holy Spirit.', 'Stephen Gadberry'))
P('But the Spirit is not given by the act of baptism. In the house of Cornelius the Spirit fell on those who heard the word before any water (' + r('Acts', 10, 44, 'Acts 10:44-48') + '), and Simon the magician was baptized (' + r('Acts', 8, 13) + ') and remained ' + sq('in the gall of bitterness and the bond of unrighteousness', 'Acts', 8, 23) + '. The Spirit is given to those whom God gives a new birth, ' + sq('nor of the will of man, but of God', 'John', 1, 13) + '. ' + sq('The wind blows where it will', 'John', 3, 8) + '. He is not handed out by a priest with water.')
P('Baptism is not nothing. Those who respond to Christ in faith respond in obedience to His call to be baptized (' + r('Mark', 16, 16) + '; ' + r('Acts', 2, 38) + '), as the jailer and his house were immersed at once (' + r('Acts', 16, 33) + '). Those who refuse that command show themselves still in rebellion against God. Yet water, in and of itself, saves no one. The thief on the cross was saved (' + r('Luke', 23, 40, 'Luke 23:40-43') + '). The baptism that "now saves us" is "not a putting away of filth of flesh, but an inquiry of a good conscience unto God" (' + r('1 Peter', 3, 21) + '), and it must come from the faith of the one baptized (' + r('Hebrews', 11, 6) + '). See <a href="../../atc/whatmustido/#i-true-faith">What Must I Do To Be Saved?, section I, "True Faith"</a>. A ritual done by a false church, and most often upon an infant who has not repented, is not that. "Catholic baptism profits no one" (<a href="../../atc/catholicism/#vi-false-gospel">Roman Catholicism Leads to Hell, section VI</a>; see also section IX, "Infant Baptism," and <a href="../../atc/westminster/#xiv-false-baptism">Westminster Confession of Faith, section XIV, "False Baptism"</a>).')

H('IV', '"That\'s What I\'m Taught From In The Church"')
P('Gadberry says rightly that the father is God, Jesus is God, and the holy spirit is God. But asked where he got it, he says,')
Q(fs('Well, that\'s what I\'m taught from in the church', 'Stephen Gadberry'))
P('He goes on to say that Jesus said He is one with the Father. So He did (' + r('John', 10, 30) + '), and that is a good answer. But Gadberry does not stay with it. Peterson asks why he believes it just because someone told him, and he answers, ' + fq('Because they know more than me. And I have faith.', words='Because they know more than me. And I have faith in that side.') + ' and, ' + fq('Because I have faith in that testimony.') + ' That is faith in men. The Bereans would not take even an apostle that way. They were ' + sq('daily examining the writings, if they have these things so', 'Acts', 17, 11) + '. Jesus is God because the Scripture says so (' + r('John', 1, 1) + '; ' + r('John', 20, 28) + '; ' + r('Hebrews', 1, 8) + '), and Gadberry, who believes it because his church says so, believes the pope, the sacraments, and the rest on the same ground. He speaks of ' + fq('the persons of the Trinity') + '. That too is the church\'s wording and not the Scripture\'s. See <a href="../../atc/heisholygods/#v-an-unholy-creed">He Is Holy Gods, section V, "An Unholy Creed"</a>.')

H('V', '"For The Sake Of The Kingdom"')
P('Of marriage Gadberry says,')
Q(fs('As a priest, I have foregone that for the sake of the kingdom. In heaven, you\'re not given or taken in marriage, as scripture says.', 'Stephen Gadberry'))
P('A man may remain unmarried to serve the Lord, as Paul did. But Paul calls it a gift that not all have, and says, ' + sq('if they do not have self-control, let them marry', '1 Corinthians', 7, 7, 9) + '. Gadberry did not simply choose it. His church required it of him, and that is the thing foretold:')
Q(S('1 Timothy', 4, 1, 3))
P('God\'s rule for an overseer is that he be ' + sq('a one-woman man', '1 Timothy', 3, 2) + ', and Peter had a wife (' + r('1 Corinthians', 9, 5) + ').')

H('VI', '"Side By Side"')
P('Asked whether the man is over the woman, Gadberry says, ' + fq('No, I think the Lord put them side by side.', words='No, I think the Lord put him side by side.') + ' Asked whether the Scripture says so, he admits, ' + fq('I don\'t know if he says either way.') + ' It does say: ' + sq('head of a woman is the man', '1 Corinthians', 11, 3) + ', and ' + sq('the husband is head of the wife, as also the Christ is head of the assembly', 'Ephesians', 5, 23) + '. A priest of nearly ten years does not know it. His authority, as he said, is what he was taught in the church.')

H('VII', 'Conclusion')
P('Gadberry is a likable man who has given his life to a church. But that church has put a pope where Christ is head, priests where God is father, water where the new birth is, and its own testimony where the Scripture is. "And do not call anyone upon the earth your father, for one is your father who is in the heavens."')

finish('stephen-gadberry', 'Call The Priest Your Father: Father Stephen Gadberry On The Fallen State', 'Call The Priest Your Father',
       'The False Teaching Of Stephen Gadberry')
