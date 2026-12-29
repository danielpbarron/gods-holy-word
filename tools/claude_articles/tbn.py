# Builds docs/claude/tbn/index.html, "The False Teaching Of TBN", at Daniel's request (2026-12-26): the tract names TBN under
# BEWARE and there was no article on the network. Everything quoted is from TBN's own newsletters, which it keeps as PDFs on tbn.org.
from teachlib import *

MON = {'July 2004': '0407%20July', 'August 2004': '0408%20Aug', 'January 2005': '0501%20Jan', 'October 2006': '0610%20Oct', 'November 2007': '0711%20Nov', 'August 2009': '0908%20Aug',
       'October 2011': '1110%20Oct', 'February 2011': '1102%20Feb', 'March 2011': '1103%20March', 'July 2011': '1107%20July', 'July 2012': '1207%20July'}
def nl(month): return f'https://www.tbn.org/sites/default/files/{MON[month]}%20Newsletter.pdf'
def tq(text, month, who='Paul Crouch'): said(text, nl(month), f'{who}, TBN newsletter, {month}')

V('2 Peter', 2, 1, 3)
P('The Trinity Broadcasting Network (TBN) was started in 1973 by Paul and Jan Crouch, and is seen today all over the world. Both of them have died, and their son Matt leads it with his wife Laurie. '
  'Many of the men and women who have filled its hours are answered on this site one by one: ' + A('bennyhinn', 'Benny Hinn') + ', ' + A('jakes', 'T. D. Jakes') + ', ' + A('joelosteen', 'Joel Osteen') + ', ' +
  A('joycemeyer', 'Joyce Meyer') + ', ' + A('fredprice', 'Fred Price') + ', ' + A('hagee', 'John Hagee') + ', ' + A('drjeremiah', 'David Jeremiah') + ', ' + A('laurie', 'Greg Laurie') + '. '
  'This article is about what the network says in its own name, in the letters its founders sent every month to the people who paid for it.' + own_note(
  'Sources for this article: the TBN newsletters, which TBN keeps on its own website, <a href="https://www.tbn.org/">tbn.org</a>. Claude searched 117 of them, from 2004 to 2026. The ones quoted are from 2004 to 2012, when Paul and Jan Crouch wrote them. '
  'Capital letters and exclamation points in the quotations are theirs. They quote Scripture from the King James Version and The Living Bible (TLB), a paraphrase.'))

H('I', '"Too Much Is Made Of Jesus\' Poverty"')
P('In November 2007, under the headline "YOU ARE RICH!", Paul Crouch wrote to TBN\'s partners about Paul\'s words in 2 Corinthians 8:9. First he played down what they say:')
tq('By the way, too much is made of Jesus\' poverty.', 'November 2007')
tq('Jesus also had a house and a seamless robe, which was very valuable.', 'November 2007')
P('Joshua said that He did not have so much as a place to lie down:')
V('Luke', 9, 58)
P('Then Crouch gave the verse his own meaning:')
tq('Here is the bottom line. <b>Jesus came to earth spiritually rich, but He came to earth in poverty to make us materially rich!</b>', 'November 2007')
P('And he said what the riches are for: ' + il('<b><i>He wants you rich so that we can finance taking the Gospel to every human being on earth!</i></b>', nl('November 2007')) + ' This is the verse:')
V('2 Corinthians', 8, 9)
P('The man who wrote it was not materially rich, and neither were the churches he was boasting of, whose giving came out of deep poverty (' + r('2 Corinthians', 8, 2) + '). A few pages earlier he says in what way the poor are rich:')
V('2 Corinthians', 6, 10)
V('1 Corinthians', 4, 11)
P('If Christ became poor to make His people rich in goods, He failed with His own apostles. He said to a poor assembly, ' + sq('I know your works and the tribulation and the poverty, but you are rich', 'Revelation', 2, 9) + '. And,')
V('James', 2, 5)
V('Luke', 6, 24)

H('II', '"An Even More Shocking Confession"')
P('In October 2006 Crouch taught that God\'s promise to supply our needs ' + il('<b>IS NOT FOR EVERYONE</b>', nl('October 2006')) + ', but only for those who give. To prove it he went to the Corinthians, whom Paul had never charged for his preaching:')
tq('The apostle Paul makes a shocking admission to the church at Corinth: "DID I DO WRONG AND CHEAPEN MYSELF AND MAKE YOU LOOK DOWN ON ME BECAUSE I PREACHED GOD\'S GOOD NEWS TO YOU WITHOUT CHARGING YOU ANYTHING?"', 'October 2006')
P('He found the same in the next chapter:')
tq('Paul later goes on to make an even more shocking confession to the Corinthian church who apparently still refused to give', 'October 2006')
P('What he then quotes as the confession is, "<b>PLEASE FORGIVE ME FOR THIS WRONG</b>" (bold in original). So, by TBN\'s reading, Paul did wrong by not asking the Corinthians for money, and was sorry. Read what Paul wrote:')
V('2 Corinthians', 11, 7, 9)
V('2 Corinthians', 12, 13)
P('He is mocking the charge. In the same breath he says that he will go on doing it, and he says why:')
V('2 Corinthians', 11, 12, 13)
P('He would not take their money, so as to cut off the occasion from the false apostles, who wanted to be found just as he was. Preaching without charge was not his sin. It was his boast and his wage:')
V('1 Corinthians', 9, 18)
V('Acts', 20, 33, 35)
P('An apostle\'s answer to men who preach for money has been turned into an apology for not having preached for money, and sent out before a "Praise-a-thon." Peter wrote of men who ' +
  sq('will make merchandise of you with fabricated words', '2 Peter', 2, 3) + '. These are fabricated words.')

H('III', '"Name Your Seed"')
P('TBN learned from Oral Roberts to call a gift to the network a "seed." In February 2011 Crouch held up Solomon as the pattern:')
tq('SOLOMON DID NOT GO INTO DEBT TO BUILD THE TEMPLE — HE GAVE GOD A SIGNIFICANT SEED FIRST! Here it is: God took that seed and multiplied it so that Solomon had everything he needed to build', 'February 2011')
P('So the reader, when making a pledge, is told,')
tq('NAME YOUR SEED, i.e, "out of debt," "new job," "debt free home," "better car," and on and on — you name it. Then, wrap your seed with expectant faith.', 'February 2011')
P('In October of that year the list included ' + il("'husband,' 'wife' — or whatever you desire from God!", nl('October 2011')) + ' '
  'Solomon did offer a thousand burnt offerings at Gibeon. That night God told him to ask, and he named no car and no gold. It was because he did not ask for riches that God gave them to him:')
V('1 Kings', 3, 11, 13)
P('Nor did the gold for the temple come from his seed. His father David had it ready before he died (' + r('1 Chronicles', 22, 14) + '). Crouch took a man who asked for a hearing heart and made him the teacher of those who ask for a better car. James says of such asking,')
V('James', 4, 3)
P('The next month Crouch said that even God must plant to get what He lacks:')
tq('Remember, when God had a need — He planted a seed! And you and I are a part of God\'s harvest!', 'March 2011')
P('God gave His son because He loved, not because He had a need:')
V('Acts', 17, 24, 25)
V('Psalms', 50, 12)

H('IV', '"Holes In The Pocket"')
P('In July 2011 the text was Haggai, where Yehvah struck the people\'s crops because they left His house in ruins and lived in paneled houses of their own. Crouch asked his readers whether they were out of debt and whether they had a job, and then,')
tq('<b>Okay, here it is: Are you helping to build the Temples God desires?</b> If not, could the problem be the same as in Haggai\'s day? Praise God, TBN is building human temples — <i>but are YOU helping?</i>', 'July 2011')
tq('Yes, your blessing begins as you pick up your phone or write and tell Jan and me you are ready to build!', 'July 2011')
P('A man out of work is told that he may be under Yehvah\'s curse, and that it may lift when he telephones TBN. The people of Haggai\'s day had been sent home to build His house (' + r('Ezra', 1, 2) + '-3), and had left it and built their own (' + r('Haggai', 1, 9) + '). '
  'God has given no command to support a television network. When He blesses and when He strikes is in His own hand, and we do not read it off a man\'s pay:')
V('1 Samuel', 2, 6, 7)
P('Micah describes the men who teach this way:')
V('Micah', 3, 11)

H('V', '"Your Point Of Contact"')
P('In July 2004 the gift for a pledge was a vial of oil:')
tq('<i>this compact vial of pure olive oil mixed with spikenard can become your point of contact with faith so that the Lord may "raise you up" in Jesus\' name!</i>', 'July 2004', 'TBN')
tq('<i>Your love gift or Praise-a-Thon pledge will bring this oil and container to you as ever with our love and prayers for YOUR HEALING and divine health.</i>', 'July 2004', 'TBN')
P('It cites James 5:14. There the sick man calls the elders, and they come and pray over him. He does not send money for oil in the mail. When Simon thought God\'s gift could be had for money, Peter said,')
V('Acts', 8, 20)
P('The twelve were sent to heal with this instruction:')
V('Matthew', 10, 8)
P('And when Naaman was healed and wanted to give, Elisha swore he would take nothing. His servant Gehazi ran after the man to get something out of it, and went away a leper (' + r('2 Kings', 5, 16) + ', ' + r('2 Kings', 5, 20, '20') + '-27).')

H('VI', '"Jesus Never Rebuked The Sinners"')
P('In the same newsletter Crouch pleaded for the churches to be one, and said that it is the leaders who keep them apart:')
tq('Jesus never rebuked the sinners — but had much to say to the religious leaders', 'July 2004')
P('He rebuked whole cities of them:')
V('Matthew', 11, 20, 21)
P('To those who told Him of the Galileans Pilate had killed He said, ' + sq('unless you repent, you will all likewise perish', 'Luke', 13, 3) + '. To the woman at the well He named her five husbands and the man who was not her husband (' + r('John', 4, 18) + '). '
  'To a man He had healed He said, ' + sq('No longer sin, lest a worse thing happen to you', 'John', 5, 14) + '. '
  'It is a saying that suits a network that has something to lose by rebuking its viewers. A preacher who never rebukes sinners is not like Christ, and he is no friend to them:')
V('Luke', 24, 46, 47)

H('VII', '"Talking To The Devil"')
P('In July 2012 the lesson was spiritual warfare:')
tq('The trouble with most Christians\' warfare is that they don\'t do enough talking to the devil!', 'July 2012')
P('He asked whether his readers had ever been taught to ' + il('take authority over him, repossess what he had stolen from you, make him pay back double for all his thievery', nl('July 2012')) + ', and he told them what to say: ' +
  il('<b><i>I bind you, satan, in the name of Jesus Christ, Son of the living God!</i></b>', nl('July 2012')) + ' The apostles did cast out demons in His name (' + r('Acts', 16, 18) + '). '
  'But they are nowhere shown taking the devil to task, and Scripture says who does not dare to:')
V('Jude', 1, 9)
P('Even Yehvah, when He rebuked Satan, spoke this way (' + r('Zechariah', 3, 2) + '). Peter says that those who are bolder than the messengers of God are false teachers:')
V('2 Peter', 2, 10, 12)
P('And if goods are lost, it is not a debt for the devil to pay back. Job lost all he had by Satan\'s hand, and he did not say a word to Satan. He said, ' + sq('Yehvah gave, and Yehvah has taken. Blessed be the name of Yehvah', 'Job', 1, 21) + '.')

H('VIII', '"He Now Gives Those Keys To Me"')
P('Jan Crouch wrote in July 2004 of the keys that Christ took:')
tq('because He took the keys of Death, Hell and the Grave <u>for <i>me</i></u>, and because <u>He arose Triumphantly on the third day</u> holding those keys high above His beautiful, victorious head, and because <u>He now GIVES</u> those keys to me and to you', 'July 2004', 'Jan Crouch')
P('He had said to her, she wrote, ' + il('<i>I have given you</i>, Jan Crouch, <u>My authority</u>', nl('July 2004')) + '. The keys of the kingdom He gave to Peter (' + r('Matthew', 16, 19) + '). The keys of death and Hades He holds Himself, and years after He rose He still had them:')
V('Revelation', 1, 17, 18)
P('No one dies or lives because Jan Crouch says so. She has since died, on the day He chose. He says,')
V('Deuteronomy', 32, 39)

H('IX', '"His Holiness"')
P('TBN\'s newsletters for 2004 and 2005 tell of the Crouches\' visits with the pope of the Coptic Orthodox Church. Paul Crouch ' + il('<b><i>had the high honor of meeting His Holiness Pope Shenouda III</i></b>', nl('August 2004')) + ', and then the pope came to California:')
tq('<i>We were highly honored by a visit to TBN\'s international headquarters in Costa Mesa, CA by <b>His Holiness Pope Shenouda III</b>, head of the 10 million member Coptic Orthodox Church in Egypt. Pope Shenouda has agreed to provide a program for the <b>Healing Channel</b></i>', 'January 2005', 'TBN')
P('Of a cardinal of Rome he wrote, ' + il('He, too, was warm and open to our efforts for this historic meeting of Christians of all denominations.', nl('August 2004')) + ' "Pope" means father. Christ said,')
V('Matthew', 23, 9)
P('Shenouda\'s church and Rome both teach another way of salvation, with other mediators. See Darwin Fish\'s ' + A('coptic', 'Coptic Orthodox Church Of Egypt Leads To Hell') + ' and ' + A('catholicism', 'Roman Catholicism Leads to Hell', '#vi-false-gospel') +
  '. John does not tell us to give such men a program:')
V('2 John', 1, 9, 11)

H('X', '"We Are Right Where Jesus Would Be"')
P('In 2007 TBN bought the Holy Land Experience, a theme park in Orlando, Florida. Crouch wrote that')
tq('God in His great mercy has entrusted a part of HIS HOLY LAND to us, here in Orlando, Florida USA!', 'August 2009')
tq('The world simply cannot miss us — we are right where Jesus would be if He were here bodily and of course He is here spiritually!', 'August 2009')
P('The place he means is, in his words, ' + il('right across from Universal Studios', nl('August 2009')) + '. And his wife, by taking the park over, had ' + il('<b>caused it to be BORN AGAIN</b>', nl('August 2009')) + '. '
  'God chose His own land and His own city, and they are not in Florida (' + r('Psalms', 132, 13) + '-14; see ' + A('jerusalemisgod', 'Jerusalem is God') + '). When He comes bodily, His feet will stand on the Mount of Olives (' + r('Zechariah', 14, 4) + '). '
  'And to be born again is to be born of God, without which no one sees His kingdom. It is not a thing for a joke about a renovated theme park:')
V('John', 1, 12, 13)

H('XI', 'Conclusion')
P('TBN turned Christ\'s poverty into a promise of wealth, Paul\'s boast into an apology, Solomon\'s wisdom into a way to a better car, and Yehvah\'s curse on Judah into a reason to telephone in a pledge. In each case the Scripture says the reverse, '
  'and in each case the money goes to TBN. The founders are gone, and the network they built this way goes on. Paul told Timothy what to do about such men:')
V('1 Timothy', 6, 3, 5)
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?'))

publish('tbn', 'The False Teaching Of TBN', 'December 28, 2026', "Each quotation was copied from TBN's own newsletters on its website in December 2026 and links to that newsletter.")
