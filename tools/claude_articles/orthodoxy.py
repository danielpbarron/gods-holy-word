# Builds docs/claude/orthodoxy/index.html: "Eastern Orthodoxy Leads To Hell", an article by Claude in the manner of
# Darwin Fish's articles, at Daniel's request (2026-12-18). It answers what the Orthodox churches teach in their own
# name, where they differ from Rome (Darwin's "Roman Catholicism Leads to Hell" covers what they share).
# Every Orthodox quotation is from an Orthodox source (OCA, the Confession of Dositheus, the Synodikon of Orthodoxy),
# copied word for word from the page it links to (read 2026-12-18).
import os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

def frag(url, words): return url + '#:~:text=' + urllib.parse.quote(words, safe='')
def oq(text, url, label, words=None):
    href = frag(url, words) if words else url
    return f'<blockquote class="tp"><p>{text} (<a href="{href}">{label}</a>)</p></blockquote>'
def A(page, name, anchor=''): return f'<a href="../../atc/{page}/{anchor}">{name}</a>'
def R(book, ch, v1, ref=None): return rendering('', book, ch, v1, ref)

DOS = 'https://www.crivoice.org/creeddositheus.html'
DOSL = 'Confession of Dositheus, Synod of Jerusalem, 1672'
SYN = 'https://orthochristian.com/101610.html'
SYNL = 'Synodikon of Orthodoxy, as read on the Sunday of Orthodoxy'
BRECK = 'https://www.oca.org/reflections/fr.-john-breck/most-holy-theotokos-save-us'
JESUS = 'https://www.oca.org/orthodoxy/the-orthodox-faith/spirituality/prayer-fasting-and-almsgiving/the-jesus-prayer'
CHRISM = 'https://www.oca.org/orthodoxy/the-orthodox-faith/worship/the-sacraments/chrismation'
COMM = 'https://www.oca.org/orthodoxy/the-orthodox-faith/worship/the-divine-liturgy/communion'
DEAD = 'https://www.oca.org/questions/deathfunerals/prayers-for-the-departed'
ORDERS = 'https://www.oca.org/orthodoxy/the-orthodox-faith/worship/the-sacraments/holy-orders'
ENCYC = 'https://www.oca.org/holy-synod/encyclicals/on-marriage'
ENCYCL = 'Holy Synod of the Orthodox Church in America, On Marriage'
MARR = 'https://www.oca.org/orthodoxy/the-orthodox-faith/worship/the-sacraments/marriage'
DIVQA = 'https://www.oca.org/questions/sacramentmarriage/divorce-and-remarriage'
FAST = 'https://www.oca.org/liturgics/outlines/fasting-fast-free-seasons-of-the-church'
OCA = 'Orthodox Church in America'

Q(darwin('Matthew', 15, 8, 9))
P('The Eastern Orthodox churches (Greek, Russian, Serbian, Romanian, Antiochian, the Orthodox Church in America, and the rest) '
  'number in the hundreds of millions. They call themselves the one true Church, kept unchanged from the apostles. '
  'Much of what they teach they share with Rome: a special class of priests called "Father," the bread and wine said to be '
  'the very body and blood of Christ, baptism of infants for new birth, prayer to the saints and to Mary, and the commandments of men. '
  'Those are answered in ' + A('catholicism', 'Roman Catholicism Leads to Hell') + ' and in '
  + A('coptic', 'Coptic Orthodox Church Of Egypt Leads To Hell') + '. This article shows what the Orthodox teach in their own name, '
  'often more boldly than Rome, from their own confessions, councils, liturgy, and the teaching pages of the Orthodox Church in America (OCA).')

H('I', 'Tradition Equal To Scripture')
P('In 1672 Orthodox bishops met in Jerusalem under Patriarch Dositheus and set down the Confession of Dositheus, one of the chief Orthodox confessions of faith. '
  'It says of Scripture and the Church,')
Q(oq('We believe the Divine and Sacred Scriptures to be God-taught; and, therefore, we ought to believe the same without doubting; '
     'yet not otherwise than as the Catholic Church has interpreted and delivered the same.', DOS, DOSL + ', Decree 2', 'We believe the Divine and Sacred Scriptures'))
Q(oq('Wherefore, the witness also of the Catholic Church is, we believe, not of inferior authority to that of the Divine Scriptures. '
     '. . . it is impossible for her to in any wise err, or to at all deceive, or be deceived; but like the Divine Scriptures, is infallible, and has perpetual authority.',
     DOS, DOSL + ', Decree 2', 'Wherefore, the witness also of the Catholic Church'))
P('(By "Catholic Church" Dositheus means the Orthodox church.) So the word of their church stands beside the Word of God, and no one may believe '
  'the Scripture "otherwise than" their church explains it. The same confession goes further. It asks whether the Scriptures should be read by all Christians in their own language, and answers,')
Q(oq('No. . . . Nevertheless they should not be read by all, but only by those who with fitting research have inquired into the deep things of the Spirit . . . '
     'But to read some parts of the Scriptures, and especially of the Old [Testament], is forbidden for these and other similar reasons.',
     DOS, DOSL + ', Question 1', 'Should the Divine Scriptures be read'))
P('God commanded every father in Israel to have His words on his heart and to teach them to his children at home and on the road:')
Q(darwin('Deuteronomy', 6, 6, 7))
P('Timothy knew "the holy writings" from a babe (' + r('2 Timothy', 3, 15) + '). The Bereans did not take even Paul\'s word for it, but checked him against the Scriptures, and are called "more noble" for it:')
Q(darwin('Acts', 17, 11))
P('The Orthodox church forbids what God commands, and makes its own word the judge of His. This is exactly what the Lord condemned in the Pharisees:')
Q(darwin('Mark', 7, 13))
P('Every year, on the first Sunday of Lent, the Orthodox read aloud the Synodikon of Orthodoxy, a list of blessings and curses. One of the curses is this:')
Q(oq('All that was innovated and enacted, or that after this shall be enacted, outside of Church tradition and the teaching and institution of the holy and ever-memorable fathers, Anathema (3)',
     SYN, SYNL, 'All that was innovated and enacted'))
P('They curse whatever is outside their tradition, but God says, "Every saying of God is refined. . . . Do not add upon his words, lest he reprove you, and you be found a liar" '
  '(' + r('Proverbs', 30, 5, 'Proverbs 30:5-6') + '). Darwin Fish answered an Orthodox scholar who pressed this "Apostolic Tradition" on him: '
  '"Any true apostolic tradition would be consistent with the written (Scripture) apostolic tradition, and I have found the Catholic (Orthodox and Roman) tradition to be just the opposite" '
  '(' + A('blog14', 'Blog14') + '). See also ' + A('falseteachers', 'False Teachers', '#ii-appeal-to-tradition') + ' and '
  + A('earlychurchfathers', '"Early Church Fathers" were Catholic') + '.')

H('II', 'A Curse On All Who Will Not Worship Icons')
P('The feast of the Synodikon is called the "Triumph of Orthodoxy." It celebrates the return of the icons (painted images of Christ, Mary, angels, and saints), and it curses everyone who will not bow to them:')
Q(oq('to those, therefore, who cannot endure to gaze upon these universal and saving deeds in icons, neither honor nor worship them, Anathema (3)',
     SYN, SYNL, 'who cannot endure to gaze upon these universal and saving deeds'))
P('The Confession of Dositheus says plainly what they do with them:')
Q(oq('And then we adore, and honor, and kiss the Icons of our Lord Jesus Christ, and of the most holy Theotokos, and of all the Saints, also of the holy Angels . . . '
     'We also represent the All-holy Spirit, as He appeared, in the form of a dove.', DOS, DOSL + ', Question 4', 'And then we adore, and honor, and kiss the Icons'))
P('And it explains away the commandment of God:')
Q(oq('we conclude that, “You shall not make for yourself any idol, or likeness,” is the same as saying, “You shall not adore strange Gods,” or rather, “You shall not commit idolatry.”',
     DOS, DOSL + ', Question 4', 'we conclude that'))
P('But God did not say only, "You shall not adore strange Gods." He said,')
Q(darwin('Exodus', 20, 4, 5))
P('Not every image is forbidden. God Himself commanded the cherubim and the bronze serpent to be made (see Darwin\'s footnote on these verses). '
  'What He forbids is bowing to an image and serving it, which is exactly what the Orthodox do with theirs. He forbade it even as an image of Himself, the true God:')
Q(darwin('Deuteronomy', 4, 15, 16))
P('The golden calf was made as an image of the God who brought Israel out of Egypt, and Aaron called its feast "a feast to Yehvah" (' + r('Exodus', 32, 5) + '). '
  'Its honor was supposed to pass to Him. God was so angry He would have destroyed them (' + r('Exodus', 32, 10) + '). '
  'Even the bronze serpent, which God Himself commanded Moses to make, became an idol once Israel burned incense to it, and King Hezekiah, who "did the right in Yehvah\'s eyes" (' + r('2 Kings', 18, 3) + '), crushed it:')
Q(darwin('2 Kings', 18, 4))
P('The Orthodox kiss and bow to their images and curse those who will not. Scripture curses them instead (' + r('Deuteronomy', 27, 15) + '). '
  'See ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#viii-idolatry') + ', VIII. Idolatry.')

H('III', '"Most Holy Theotokos, Save Us"')
P('"Theotokos" (God-bearer) is the Orthodox title for Mary. Fr. John Breck, a former professor at St. Vladimir\'s Seminary, writes in the OCA\'s own series,')
Q(oq('For this reason, we conclude most of our liturgical services with a word of supplication that to many people, including many other Christians, sounds scandalous or blasphemous: “Most holy Theotokos, save us!”',
     BRECK, 'Fr. John Breck, "Most Holy Theotokos, Save Us!", ' + OCA + ', 2003', 'we conclude most of our liturgical services'))
P('He also says of Mary, "she is able to intercede for us before her Son and our God, and thereby to \'deliver our souls from death,\'" and that "the liturgy at times attributes to her the title Mediatrix." '
  'It does sound blasphemous, because it is. Mary herself said she needed a Savior:')
Q(darwin('Luke', 1, 46, 47))
P('There is one Savior and one name:')
Q(darwin('Acts', 4, 12))
P('The Confession of Dositheus says the Orthodox give Mary "the adoration of <i>hyperdulia</i>" (italics in original), that she is "beyond compare, as well as above all Angels as Saints" (Question 4), '
  'and that "the Mother of God the Word, the ever-virgin Mary," never sinned (Decree 6). But "all sinned" (' + r('Romans', 3, 23) + '), and the Lord Himself turned the praise of His mother to the praise of obedience:')
Q(darwin('Luke', 11, 27, 28))
P('Nor did she stay a virgin. Joseph "did not know her until she bore her firstborn son" (' + r('Matthew', 1, 25) + '), and the Lord had brothers and sisters:')
Q(darwin('Matthew', 13, 55, 56))
P('See ' + A('coptic', 'Coptic Orthodox Church Of Egypt Leads To Hell', '#ii-a-demonic-virgin') + ', II. A Demonic Virgin.')

H('IV', 'The Jesus Prayer')
P('The OCA calls the Jesus Prayer "the most normal form of unceasing prayer in the Orthodox tradition." The words are "Lord Jesus Christ, Son of God, have mercy on me a sinner," '
  'counted out on a prayer rope. In its monastic form,')
Q(oq('He continually repeats the prayer with each aspiration and breath, placing his “mind in his heart” by concentrated attention. He empties his mind of all rational thoughts and discursive reasoning, and also voids his mind of every picture and image.',
     JESUS, 'The Jesus Prayer, ' + OCA, 'He continually repeats the prayer'))
P('The Lord said,')
Q(darwin('Matthew', 6, 7))
P('Paul prayed "with the mind" (' + r('1 Corinthians', 14, 15) + '). We are to gird up the loins of our minds (' + r('1 Peter', 1, 13) + '), not empty them. '
  'A mind emptied of thought by breathing and repeating words is the way of the heathen, and it is open to any spirit that comes. The same OCA page also says,')
Q(oq('Thus, to pray “Lord Jesus Christ, Son of God” is already to be a child of God, and already to be certain that the Holy Spirit is in you.',
     JESUS, 'The Jesus Prayer, ' + OCA, 'Thus, to pray'))
P('The Lord says otherwise:')
Q(darwin('Matthew', 7, 21, 23))

H('V', 'Communion For Infants')
P('Unlike the Roman church in the West, which waits until a child is older, the Orthodox give their communion to babies. The OCA writes,')
Q(oq('It is also the Orthodox tradition that the mysteries of baptism and chrismation, called officially “holy illumination,” are fulfilled in the immediate reception by the “newly-enlightened” of Holy Communion in the eucharistic liturgy of the Church. This is the case with infants as well as adults.',
     CHRISM, 'Chrismation, ' + OCA, 'It is also the Orthodox tradition'))
P('And before communion each one prays, "<i>I believe also that this is truly Thine own most pure Body, and that this is truly Thine own most precious Blood</i>" (italics in original), and asks to partake "<i>for the remission of sins and unto life everlasting</i>" '
  '(<a href="' + frag(COMM, 'I believe also that this is truly') + '">Communion, ' + OCA + '</a>, italics in original). '
  'But the Lord said the bread and the cup are "in remembrance of Me," and the one who eats must first examine himself:')
Q(R('1 Corinthians', 11, 24, '1 Corinthians 11:24-29'))
P('A baby cannot remember the Lord\'s death, examine himself, or discern anything. The Orthodox put into infants\' mouths what they say is the very body of God and teach them from birth that it takes away their sins. '
  'But "the flesh profits nothing" (' + r('John', 6, 63) + '), and "where there is forgiveness of these, there is no longer an offering for sin" (' + r('Hebrews', 10, 18) + '). '
  'See ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#vii-a-false-christ') + ', VII. A False Christ.')

H('VI', 'Prayers To Help The Dead')
P('The Orthodox say they reject Rome\'s purgatory. But the Confession of Dositheus teaches the same thing under another name:')
Q(oq('[their souls] depart into Hades, and there endure the punishment due to the sins they have committed. But they are aware of their future release from there, and are delivered by the Supreme Goodness, through the prayers of the Priests, and the good works which the relatives of each do for their Departed; especially the unbloody Sacrifice benefiting the most',
     DOS, DOSL + ', Decree 18', '[their souls] depart into Hades'))
P('So it is in their churches today. The OCA describes memorial services on the third, ninth, and fortieth days after death, at six months, every year, on five "Memorial Saturdays," and at every liturgy, where')
Q(oq('the priest takes particles of bread, each commemorating one of the faithful departed, and places them on the diskos . . . As the priest removes each particle he mentions the name of a specific departed individual',
     DEAD, 'Prayers for the Departed, ' + OCA, 'the priest takes particles of bread'))
P('Scripture gives the dead no release by the prayers or works of the living. Abraham told the rich man in torment,')
Q(darwin('Luke', 16, 25, 26))
Q(R('Hebrews', 9, 27))
P('When David\'s child died, David stopped fasting and praying for him:')
Q(darwin('2 Samuel', 12, 22, 23))
P('Each one is judged "according to what he practiced" through the body (' + r('2 Corinthians', 5, 10) + '), not by what his relatives pay a priest to do after he is gone. '
  'See ' + A('hell2', 'Once In Hell, Always In Hell?') + '.')

H('VII', 'Forbidding To Marry')
Q(R('1 Timothy', 4, 1, '1 Timothy 4:1-3'))
P('The Orthodox let a married man become a priest, and they boast that they are not like Rome in this. But the OCA writes,')
Q(oq('His marriage, however, must be the first for both him and his wife, and he may not remarry and continue in his ministry if his wife should die. If a single man is ordained, he may not marry and retain his service.',
     ORDERS, 'Holy Orders, ' + OCA, 'His marriage, however, must be the first'))
Q(oq('Since the sixth century it has been the rule in the Orthodox Church that the bishops be single men or widowers.',
     ORDERS, 'Holy Orders, ' + OCA, 'Since the sixth century'))
P('Scripture describes the bishop as a man with a wife and children whom he rules well:')
Q(R('1 Timothy', 3, 2, '1 Timothy 3:2-5'))
P('Peter was married (he had a mother-in-law, ' + r('Matthew', 8, 14) + '), and the apostles took their wives with them (' + r('1 Corinthians', 9, 5) + '). The Orthodox forbid their bishops to marry at all. '
  'Their bishops also discourage widows and widowers from marrying again, and punish them for it:')
Q(oq('Even death cannot break the bond of perfect love. Therefore, the Church does not advocate second or third marriages, even for widows or widowers; rather, they are tolerated as condescension to human frailty and weakness, while fourth marriages are totally forbidden.',
     ENCYC, ENCYCL, 'Even death cannot break the bond'))
Q(oq('men who after baptism have been married twice or are married to a widow are not accepted as candidates for the priesthood (Apostolic Canons 17 and 18). '
     'Marriage is a mystery, a permanent spiritual union which transcends the physical and which even death cannot destroy. Therefore the canons of the Church, e.g., canon 2 of St. Basil the Great, impose a penance on widows or widowers who remarry.',
     ENCYC, ENCYCL, 'men who after baptism have been married twice'))
P('Scripture says death does end the bond. There is no marriage in the resurrection (' + r('Matthew', 22, 30) + '), and')
Q(darwin('Romans', 7, 2, 3))
P('Paul does not merely "tolerate" a widow\'s marriage. He commands it: "let them marry" (' + r('1 Corinthians', 7, 9) + '), "she is free to be married to whom she wants" (' + r('1 Corinthians', 7, 39) + '), '
  'and "I want then younger women to marry" (' + r('1 Timothy', 5, 14) + '). A fourth marriage after three deaths is as lawful as the first. '
  'To forbid it, to punish a widow for remarrying, and to bar a man from service for marrying a widow is "forbidding to marry." '
  'See ' + A('letthemmarry', 'Let Them Marry') + '.')
P('Their bishops also argue against more than one wife: "The prototype of marriage, the unity between Christ and His Church, excludes multiple marriages: Christ has only one Church" '
  '(<a href="' + frag(ENCYC, 'The prototype of marriage') + '">' + ENCYCL + '</a>). But Scripture shows the Lord with two brides, His assembly (' + r('Ephesians', 5, 25) + ') '
  'and the New Jerusalem (' + r('Revelation', 21, 9, 'Revelation 21:9-10') + '), and David, a man with many wives, "did the right in Yehvah\'s eyes" (' + r('1 Kings', 15, 5) + '). '
  'See ' + A('polygamy', 'Polygamy', '#v-polygamy-today') + ', V. Polygamy Today.')

H('VIII', 'Blessing Adultery')
P('The Orthodox give the divorced who marry again the same service as the widow:')
Q(oq('While the Church stands opposed to divorce, the Church, in its concern for the salvation of its people, does permit divorced individuals to marry a second and even a third time.',
     DIVQA, 'Divorce and Remarriage, ' + OCA, 'While the Church stands opposed to divorce'))
P('Their reason: "there are certain circumstances in which it becomes evident that there is no love or commitment in a relationship." They even have a church service for it, the "Order of Second Marriage." '
  'The Lord calls it adultery:')
Q(darwin('Mark', 10, 11, 12))
P('The one exception the Lord gives (' + r('Matthew', 19, 9) + ') only says when divorce and remarriage is not adultery. It does not make divorce right, and it has nothing to do with "no love or commitment" '
  '(see ' + A('divorce', 'Divorce &amp; Remarriage', '#iii-the-exception-of-sexual-immorality') + '). God "hates sending away" (' + r('Malachi', 2, 16) + '), and "fornicators and adulterers the God will judge" (' + r('Hebrews', 13, 4) + '). '
  'The Orthodox put the two under one rule: what God allows (a widow\'s marriage) they call a weakness needing penance, and what God calls adultery they join with the same service. '
  '"Woe to those who call bad good, and good bad" (' + r('Isaiah', 5, 20) + ').')

H('IX', 'Commanding To Abstain From Foods')
P('Rome commands abstaining from meat on some days. The Orthodox command much more. The OCA\'s calendar notes:')
Q(oq('where the notation Fast Day is found, this means that a strict fast is observed, in which no meat, eggs, dairy products, fish, wine or oil are to be eaten.',
     FAST, 'Fasting &amp; Fast-Free Seasons of the Church, ' + OCA, 'where the notation Fast Day is found'))
P('Fast days are "<i>the Wednesdays and Fridays of the Year</i>" (italics in original), besides Great Lent, the Nativity Fast, the Apostles\' Fast, the Dormition Fast, and other days, so that roughly half the year is under food laws. '
  'The rules go down to the day of the week: in two of the fasts, "<i>on Tuesday and Thursday we do not eat fish, but only oil or wine. On Monday, Wednesday and Friday, we eat neither oil nor wine</i>" (quoting the Typikon, ibid., italics in original). '
  'This is what the Spirit said would come: "forbidding to marry, to abstain from foods which the God created for receiving with thanksgiving by those who believe and know the truth" (' + r('1 Timothy', 4, 3) + '). The Lord made all foods clean:')
Q(darwin('Mark', 7, 18, 19))
Q(R('Colossians', 2, 20, 'Colossians 2:20-23'))
P('See ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#v-commanding-to-abstain-from-foods') + ', V, and '
  + A('coptic', 'Coptic Orthodox Church Of Egypt Leads To Hell', '#i-doctrines-of-demons') + ', I.')

H('X', '"God Is In No Way The Author Of Evil"')
P('The Confession of Dositheus says,')
Q(oq('it is a true and infallible rule, that God is in no way the author of evil, nor can it at all by just reasoning be attributed to God.',
     DOS, DOSL + ', Decree 4', 'it is a true and infallible rule'))
P('and it says God chose and rejected men according to what He foresaw they would do with their free will:')
Q(oq('But since He foreknew the one would make a right use of their free-will, and the other a wrong, He predestinated the one, or condemned the other.',
     DOS, DOSL + ', Decree 3', 'But since He foreknew the one'))
P('It curses everyone who says otherwise: "we do subject to an eternal anathema those who say and think such things." But God says,')
Q(R('Isaiah', 45, 7))
Q(R('Lamentations', 3, 37, 'Lamentations 3:37-38'))
P('Yehvah Himself sent the lying spirit to Ahab\'s prophets:')
Q(darwin('1 Kings', 22, 22, 23))
P('And He chose Jacob over Esau before either had done anything:')
Q(darwin('Romans', 9, 11, 13))
Q(darwin('Romans', 9, 16))
P('"From him and through him and unto him are all things" (' + r('Romans', 11, 36) + '). The Orthodox anathema falls on the Word of God itself. '
  'See ' + A('calvinarmin', 'Calvinism &amp; Arminianism, Neither Are In The Truth') + ' and ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')

H('XI', 'Cursing The Son For Worshiping His God')
P('The Synodikon also curses those who say the human nature of Christ')
Q(oq('worships God and offers a servile ministry, and is obliged to honor God, in the same manner as the ministering spirits which serve and worship God as servants',
     SYN, SYNL, 'worships God and offers a servile ministry'))
P('But the Lord said of Himself and His people, while He was in the flesh,')
Q(darwin('John', 4, 22))
P('After He rose He called His Father "my God":')
Q(darwin('John', 20, 17))
P('He came "taking a servant\'s form" (' + r('Philippians', 2, 7) + '), and He still has a God (' + r('Revelation', 3, 12) + '). '
  'The Synodikon curses the plain words of Christ. It speaks instead of "the Word of God Who became man" and of "the holy, coessential, undivided and coeternal Trinity." '
  'Scripture says the Word "became flesh" (' + r('John', 1, 14) + '). It never says He became a man, for Yehvah is a Man (' + r('Exodus', 15, 3) + ') and the Son was a Man before He came in the flesh '
  '(see ' + A('lordisaman', 'The Lord Is A Man', '#viii-the-word-became-flesh-john-1-14') + ', VIII). And Scripture never calls Him "coessential," of "one essence," with the Father. '
  'That is the language of the creeds, not of God (see ' + A('heisholygods', 'He Is Holy Gods', '#v-an-unholy-creed') + ', V. An Unholy Creed).')

H('XII', 'Conclusion')
P('The Orthodox put their tradition beside the Word of God and forbid their people to read parts of it. They curse those who will not worship images, '
  'pray to Mary to save them, repeat words like the heathen, feed bread to babies for the remission of sins, pay priests to pray souls out of Hades, '
  'forbid marriage while they bless adultery, command abstaining from foods, deny that Yehvah creates the bad (' + r('Isaiah', 45, 7) + '), and curse the Son\'s own words about His God. '
  'Their claim to be the one ancient Church does not change what they teach. The Jews of old held the Scriptures too, yet "The priests did not say, \'Where is Yehvah?\'" '
  '(' + r('Jeremiah', 2, 8) + '). The Lord says,')
Q(darwin('Matthew', 7, 13, 14))
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?') + '.')

write('orthodoxy', 'Eastern Orthodoxy Leads To Hell',
      "by Claude, in the manner of Darwin Fish's articles · not written or reviewed by Darwin Fish",
      'Eastern Orthodoxy Leads To Hell',
      "Written by Claude for God's Holy Word, December 2026. Scripture from Darwin Fish's translation where it exists, otherwise Claude's rendering; "
      'a footnote is kept only where it bears on the point. Each Orthodox quotation links to its source: the Orthodox Church in America, '
      'the Confession of Dositheus (Synod of Jerusalem, 1672), and the Synodikon of Orthodoxy.')
