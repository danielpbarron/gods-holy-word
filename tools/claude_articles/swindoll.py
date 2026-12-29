# Builds docs/claude/swindoll/index.html, "The False Teaching Of Chuck Swindoll", at Daniel's request (2026-12-26): the tract
# names him under BEWARE and there was no article on him. His words are from his own ministry's website, insight.org.
from teachlib import *

LIB = 'https://insight.org/resources/article-library/'
WHY, HATE, RISK, ALT, FOUR = LIB + 'asking-why', LIB + 'does-god-hate', LIB + 'the-risk-in-grace', LIB + 'alternatives-to-grace', LIB + 'four-antilegalistic-strategies'
WARTS, UNLOVELY, LIBERTY = LIB + 'grace-allows-us-to-accept-ourselves-warts-and-all', LIB + 'its-time-to-embrace-grace-by-embracing-the-unlovely', LIB + 'defining-liberty'
SKIN, DENOM = LIB + 'an-invitation-to-touch-the-skin-of-infinite-god', LIB + 'why-are-there-so-many-denominations'

V('Romans', 16, 17, 18)
P('Chuck Swindoll has been heard on the radio program <i>Insight for Living</i> since 1979. He founded Stonebriar Community Church in Frisco, Texas, was president of Dallas Theological Seminary, '
  'and has written a great many books. He is known above all for <i>The Grace Awakening</i> (1990).' + own_note(
  'Sources for this article: the article library of <a href="https://insight.org/resources/article-library">Insight for Living</a>, Swindoll\'s own ministry. '
  'Most of the pieces quoted here are taken from his books: <i>The Finishing Touch</i> (1994), <i>The Grace Awakening Devotional</i> (2003) and his <i>New Testament Insights on Romans</i> (2010). '
  'One of them, on denominations, was written by his ministry\'s Biblical Counseling Ministry, and is marked so.') +
  ' He speaks gently and is widely loved. That is no commendation:')
V('Luke', 6, 26)
P('He is named among the false teachers in Darwin Fish\'s ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!', '#i-the-broad-way') + ' What follows is why.')

H('I', '"Too Kind To Do Anything Cruel"')
P('Writing about Job, who lost his children, his goods and his health, Swindoll gives sufferers one sentence to hold on to:')
said('No other single truth removes the need to ask "Why?" like this one: GOD IS TOO KIND TO DO ANYTHING CRUEL . . . TOO WISE TO MAKE A MISTAKE . . . TOO DEEP TO EXPLAIN HIMSELF. That\'s it! Job rested his case there.',
     WHY, 'Chuck Swindoll, "Asking Why," from <i>The Finishing Touch</i>')
P('Job did not rest his case there. He said the opposite, and he said it to God\'s face:')
V('Job', 30, 20, 21)
P('And afterward Yehvah said that Job had spoken of Him what is right (' + r('Job', 42, 7) + '). God Himself uses the word Swindoll says can never be used of Him:')
V('Isaiah', 13, 9)
V('Jeremiah', 30, 14)
P('In the same piece Swindoll quotes Job as saying, "Shall we accept only good from God and never adversity?" That verse is the answer to his own sentence. Job says the bad comes from God:')
V('Job', 2, 10)
P('The book ends the same way. Job\'s brothers and sisters comforted him ' + sq('concerning all the bad that Yehvah had brought upon him', 'Job', 42, 11) + '. '
  'God is kind, ' + sq('kind to the unthankful and evil', 'Luke', 6, 35) + ', and He is also severe. Paul tells us to look at both:')
V('Romans', 11, 22)
P('Swindoll looks at one and denies the other. The grieving mother he writes for is told something about God that is not so, and she is told that Job said it. '
  'See ' + A('lordkills', 'The Lord Kills') + '.')

H('II', '"Hating" As A Matter Of Priorities')
P('In "Does God Hate?" Swindoll takes up the words ' + sq('The Jacob I loved, and the Esau I hated', 'Romans', 9, 13) + '. He answers that')
said('"hating" in ancient Near East cultures had more to do with one\'s priorities than with one\'s emotions.', HATE, 'Chuck Swindoll, "Does God Hate?" from <i>Insights on Romans</i>')
P('He finishes by putting the word in quotation marks and giving it another meaning:')
said('God\'s "hatred"—His act of choosing one over another—is absolutely righteous and utterly just.', HATE, 'Chuck Swindoll, "Does God Hate?"')
P('God\'s hatred is righteous and just. But it is hatred. In the passage Paul quotes, God says what He did to the one He hated, and how long it will last:')
V('Malachi', 1, 2, 4)
P('Laying waste a man\'s mountains and being indignant with his people forever is not putting them second. Nor is this the only place:')
V('Psalms', 5, 5, 6)
V('Psalms', 11, 5)
P('Swindoll also supplies a reason for the choice, one that lies in the two men:')
said('Jacob <i>prized</i> the covenant. Esau <i>despised</i> the covenant.', HATE, 'Chuck Swindoll, "Does God Hate?"')
P('Esau did despise his birthright (' + r('Genesis', 25, 34) + '). But that is not why God hated him, and Paul wrote the sentence before the one Swindoll is explaining to make sure no one would say so:')
V('Romans', 9, 10, 13)
P('It was not from anything good or bad in them. God hates whom He wills to hate, and He has mercy on whom He wills. See Darwin Fish\'s ' + A('godhateseveryone', 'God Hates Everyone', '#iii-god-hates-because-he-decides-to-hate') +
  ', III. God Hates Because He Decides To Hate.')

H('III', '"Transaction Completed"')
P('Here is how Swindoll describes a man who has just been saved:')
said('He hasn\'t given up all to follow Christ. He hasn\'t been baptized. He hasn\'t promised to live a sacrificial, spotlessly pure life. He has simply taken the gift of eternal life. '
     'He has changed his mind toward Christ (repentance) and accepted the free gift of God apart from works. Period. Transaction completed.', RISK, 'Chuck Swindoll, "The Risk in Grace," from <i>The Grace Awakening Devotional</i>')
P('Salvation is a gift, and it is not from works (' + r('Ephesians', 2, 8) + '-9). But Christ said who can have it, and He said it to the crowds that were going along with Him, so that they would count the cost first:')
V('Luke', 14, 26, 27)
V('Luke', 14, 33)
P('Swindoll says the man has not given up all, and he is saved. Joshua says that man ' + sq('is not able to be my disciple', 'Luke', 14, 33) + '. '
  'They cannot both be right. Giving up all does not buy the gift. But the one Christ bought is not his own (' + r('1 Corinthians', 6, 19) + '-20), and whoever does not hate "his own soul" ' + sq('is not able to be my disciple', 'Luke', 14, 26) + '.')
P('Nor is repentance only to have "changed his mind toward Christ." Paul told king Agrippa what he preached everywhere he went:')
V('Acts', 26, 20)
P('And the grace of God does not wait for a later "process of growth" to begin its teaching. It comes instructing:')
V('Titus', 2, 11, 14)
P('See Darwin Fish\'s ' + A('whatmustido', 'What Must I Do To Be Saved?', '#iv-the-cost') + ', IV. The Cost.')

H('IV', '"Charmed Into Righteousness"')
P('In 2013 Swindoll told how his preaching changed:')
said('In the early days, when I got in the pulpit I was severe. I handed out a lot of reproof. I felt, we\'ve got to get this straight. These are biblical principles, and, you know, eternity\'s at stake. '
     'And one day Cynthia said, "We all know those things, but we just need to be charmed into righteousness," which is a line Reinhold Niebuhr used in one of his works.',
     WARTS, 'Chuck Swindoll, "Grace Allows Us to Accept Ourselves—Warts and All"')
P('Eternity was at stake, and it still is. Reproof is what a preacher is commanded to hand out:')
V('2 Timothy', 4, 2)
V('Titus', 1, 13)
V('Titus', 2, 15)
P('Scripture has a name for men who charm. They are the ones who ' + sq('through smooth words and blessing', 'Romans', 16, 18) + ' deceive. Swindoll gives a reason for leaving rebuke behind:')
said('In fact, grace brings conviction to the heart of the sinner much more quickly than a rebuke.', UNLOVELY, 'Chuck Swindoll, "It\'s Time to Embrace Grace by Embracing the Unlovely," 2004')
P('Rebuke is not the opposite of grace. God says it finds more grace than smoothness does, and He says what it is for:')
V('Proverbs', 28, 23)
V('Proverbs', 27, 5)
V('1 Timothy', 5, 20)

H('V', '"Grace Killers"')
P('Swindoll has a name for those he counts legalists. He calls them "grace killers," and says what marks them:')
said('Grace killers are notorious for a judgmental attitude. It is perhaps the single most un-Christlike characteristic in evangelical circles today.', ALT, 'Chuck Swindoll, "Alternatives to Grace"')
P('There is a judging that Scripture forbids, the judging of a hypocrite (' + r('Matthew', 7, 1) + '-5) and the judging of a brother over food or days (' + r('Romans', 14, 3) + '-5). But judging is not unlike Christ. The Father ' +
  sq('has given all judgment to the son', 'John', 5, 22) + ', and the son commands it:')
V('John', 7, 24)
V('1 Corinthians', 5, 12, 13)
P('Swindoll himself judges, and harshly, when it comes to those who judge:')
said('Grace killers cannot be mildly ignored or kindly tolerated. You can no more allow legalism to continue than you could permit a rattlesnake to slip into your house and hide.', FOUR, 'Chuck Swindoll, "Four Antilegalistic Strategies"')
P('So the sinner is to be embraced, and the one Swindoll counts a legalist is a rattlesnake. He also writes,')
said('I am of the firm conviction that where grace exists, so must various areas of gray.', ALT, 'Chuck Swindoll, "Alternatives to Grace"')
P('Paul does leave each man to be convinced in his own mind about days and foods. He does not leave the teaching of Christ gray. He told the Corinthians to ' +
  sq('all say the same thing', '1 Corinthians', 1, 10) + ', and he told the Romans to turn away from those who teach otherwise. See Darwin Fish\'s ' + A('judging', 'Judging Is Believing') + '.')

H('VI', '"God Loses The Very People He Loves"')
P('Swindoll explains why Christ came by describing God in a difficulty:')
said('What an awful predicament. God must punish sin. The penalty of sin is eternal death. But to carry out the sentence, God loses the very people He loves.', SKIN, 'Chuck Swindoll, "An Invitation to Touch the Skin of Infinite God"')
P('God has never been in a predicament. He is not a judge caught between a law He must keep and people He cannot bear to lose:')
V('Psalms', 115, 3)
V('Proverbs', 16, 4)
P('He is willing to show His wrath, and He prepared vessels for it:')
V('Romans', 9, 22)
P('And of those the Father gave to the son, He loses none:')
V('John', 6, 37, 39)
P('In the same piece Swindoll asks how a good God can allow evil to continue, and answers, ' + il('because He loves us', SKIN) + '. '
  'God does not merely allow it. ' + sq('Forming light and creating darkness, making peace and creating bad, I, Yehvah, do all these', 'Isaiah', 45, 7) + '.')

H('VII', '"No Longer Doing Something Due To Fear"')
P('Swindoll describes the liberty that grace brings as')
said('a freedom from the fear of condemnation before God as well as from an accusing conscience. Freedom from the demands of other people, from all the shoulds and oughts of the general public. Such freedom is <i>motivated</i>—motivated by unconditional love. '
     'When the grace of Christ is fully awake in your life, you find you\'re no longer doing something due to fear or out of shame or because of guilt, but you\'re doing it through love.', LIBERTY, 'Chuck Swindoll, "Defining Liberty," from <i>The Grace Awakening Devotional</i>')
P('There is no condemnation for those in Christ (' + r('Romans', 8, 1) + '), and perfect love casts out the fear that has punishment (' + r('1 John', 4, 18) + '). But the fear of God is not cast out of those He saves. It is commanded them, and in the same letters that preach the grace:')
V('Philippians', 2, 12)
V('1 Peter', 1, 17)
V('Hebrews', 12, 28, 29)
P('And of this freedom he says, ' + il('I can be me—fully and freely.', LIBERTY) + ' Christ said the reverse to everyone who would come after Him: ' + sq('let him deny himself and take up his cross', 'Luke', 9, 23) + '. Paul said,')
V('Galatians', 2, 20)
P('See Darwin Fish\'s ' + A('fearofgod', 'The True Fear of God', '#iii-why-fear-god') + '.')

H('VIII', '"To Be Expected And Even Valued"')
P('A reader wrote to Swindoll\'s ministry that there must be a hundred churches in his small city, each claiming to teach the correct way, and asked which one is right. The ministry\'s Biblical Counseling Ministry answered:')
said('Often the reasons for various denominations are the differences in style, purpose, and personality. Such distinctions are to be expected and even valued in the body of Christ.', DENOM, 'Insight for Living, "Why Are There So Many Denominations?"')
P('It offers Paul and Barnabas as men who formed ' + il("their own 'denominations'", DENOM) + '. They did not. They disagreed over whether to take Mark along, and went to different places (' + r('Acts', 15, 37) + '-41). Nothing is said of a different teaching or a different name. '
  'Denominations teach different things about God and how He saves, and take different names. That is what Paul would not have:')
V('1 Corinthians', 1, 10)
V('1 Corinthians', 3, 3, 4)
P('The man asked which church is right. He was told first to expect the differences and value them, and only at the end that many denominations teach against the Bible and that he should use the Bible as his standard. No church was named. See Darwin Fish\'s ' + A('unity', 'The Unity of the Saints') + '.')

H('IX', 'Conclusion')
P('Chuck Swindoll\'s god is too kind to be cruel, does not really hate, and is in a predicament over the people he is about to lose. Swindoll\'s gospel is a transaction with a man who has not given up all. '
  'His preaching charms where God commands reproof, and his name for those who still reprove is "grace killers." This is what people want to hear, and God said they would find men to say it:')
V('2 Timothy', 4, 3, 4)
V('Jeremiah', 23, 16, 17)
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?'))

publish('swindoll', 'The False Teaching Of Chuck Swindoll', 'December 29, 2026',
        "Each quotation of Chuck Swindoll and his ministry was copied from Insight for Living's website in December 2026 and links to its page.")
