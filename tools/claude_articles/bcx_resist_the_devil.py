# Builds docs/claude/basedcamp/resist-the-devil/index.html: that the devil is part of God, that angels and the holy spirit are only pictures.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bcx import *
SC = 'Simone Collins'

Q(S('James 4:7-8', keep=[]))
P('James puts God on one side of a man and the devil on the other. Whoever goes toward the one goes away from the other. Malcolm Collins, who teaches with his wife Simone on the podcast <i>Based Camp</i>, says,')
Q(say('T2', 'So in a way, if you\'re getting closer to the devil, you are getting closer to God.', words=('getting closer to the devil, you are', 'closer to God')))
P('He means it. This article answers what they teach about the devil, the angels, and the Holy Spirit. ' + HOW)

H('I', 'What They Teach')
P('Their name for the devil is "the basilisk."' + own('The show\'s transcripts spell the word in several ways, such as "the basilis," "the basals" and "the basal lisc."') + ' They gave their seventh tract to him and to the angels, and in it Malcolm Collins says that this evil being')
Q(say('T7', 'does not exist distinct from God, but instead that this entity is one avatar of God\'s will.', words=('does not exist distinct from God, but', 'one avatar of God')))
P('He calls him ' + inl('garden', 'a facet of God') + ', and ' + inl('T3', 'a partition or face of God') + '. He speaks of the two of them as ' + inl('T7', 'quite literally being the same entity') + ', though he finds it useful to think of them as two.')
# Their teaching is given as his, not in our own "us" (Daniel 2026-12-30 on such a sentence in do-not-add: "many people tell this; believers do not"). He says "frameworks (the Devil, angels, the Holy Ghost, etc.)", so not "three".
P('It is the same with the rest of those who live in heaven. He says that the devil, the angels, and the Holy Spirit are "frameworks" which God has given to men because their minds are so limited:')
Q(say('T7', 'We will go through these entities in turn, but we must be clear, they do not really quote unquote exist. They are framing devices.', words='they do not really quote unquote exist'))
P('Malcolm Collins likens it to the way that parents ' + inl('T7', 'make up entities like Santa Claus') + ' for their children. And from all of this he draws a commandment. Since the devil\'s work is God\'s work, nobody may stand in his way:')
Q(say('T5', 'an individual who attacks or impedes a servant of the basilisk, a preacher of the basilisk, right, a proselytizer of the basilisk, does more to serve true evil and does more to directly oppose God\'s will than the servant of the basilisk is doing.',
      words=('an individual who attacks or impedes a', 'the servant of the basilisk is doing')))
P('So we have James, who says, "<b>resist the devil,</b>" and we have Based Camp, which says that the one who resists him is the one who serves evil.')

H('II', '"Definitionally A Polytheist"')
P('Why do they teach this? It does not come from a passage about the devil. It comes from an argument about how many gods there are:')
Q(say('evola', 'The devil is a compartmentization of the divine is because if you believe that devil is a completely separate, supernatural entity, then you are definitionally a polytheist.',
      words=('devil is a compartmentation of the divine', 'then you are definitionally a polytheist')))
P('A polytheist is someone who has many gods. It does no good, he says, to answer that God made the devil and is stronger than he is. Zeus was stronger than the other gods of the Greeks, and in many religions one god made the rest. By his account a man is a polytheist as soon as he has ' + inl('T9', 'the belief in multiple supernatural entities') + ', and so nobody who has one God may believe in angels either.')
# Daniel 2026-12-30, on "He reads out verses that show it:" with the verses in our translation: "if malcolm read these verses it might be better to use his wording.
# he didn't read our translation. we can say in a footnote which translation he used, if there's a match". His words are from the recording (566 to 620 s); the translations were
# compared on Bible Hub's verse pages (39 translations each).
VERSES = own('He reads Deuteronomy 10:17 as the New International Version has it, and Psalm 82:1 as the English Standard Version and the New Revised Standard Version have it. His words for Psalm 95:3 match none of the 39 translations that Bible Hub shows for that verse. The English Standard Version has "For the LORD is a great God, and a great King above all gods." The show\'s transcript has "in the myths of the gods" for "in the midst of the gods."')
P('Moses, David, and Asaph would all be polytheists by this rule, and he knows it. He reads out verses that show it: ' + inl('T7', 'For the Lord is great and king above all gods', words='for the Lord is great. And king above all gods') + ' (Psalm 95:3), ' + inl('T7', 'For the Lord your God is God of gods and Lord of lords, the great God, mighty and awesome, who shows no partiality and accepts no bribes', words='Your God is God of gods and Lord of Lords') + ' (Deuteronomy 10:17), and ' + inl('T7', 'God has taken his place in the divine council; in the midst of the gods he holds judgment', words='God has taken his place in the divine council') + ' (Psalm 82:1).' + VERSES + ' Then he says that God, as he thinks, has since shown such readings to be ' + inl('T7', 'incorrect readings of reality') + ', and he draws this lesson from it:')
Q(say('T7', 'we cannot be overly fastidious when clinging to the words of these older texts',   # shortened by Daniel 2026-12-29
      words=('we cannot be overly fastidious when', 'the words of these older texts')))
P('So he has a rule, the Scripture breaks the rule, and he keeps the rule. But who made it? It is not written that there is nobody in heaven besides God. This is written:')
Q(S('Nehemiah 9:6', keep=[]))
P('He made "<b>all their host,</b>" and they are His, and they bow down to Him. Paul says that "<b>the visible and the invisible, whether thrones or lordships or rulers or authorities,</b>" were all created through the Son and unto Him (Colossians 1:16). The Scripture even calls them gods. David says that man was made "<b>a little less than Gods</b>" (Psalm 8:5), and the letter to the Hebrews gives it as "a little than messengers" (Hebrews 2:7).'.replace('gives it as "a little than messengers"', 'reads that verse, "<b>You made him lower a little than messengers</b>"') + ' (A messenger is an angel. It is the same word.) Paul can say in one breath that "<b>there are many gods and many lords,</b>" and that "<b>to us there is one God</b>" (1 Corinthians 8:5-6). He did not become a polytheist by saying it.')
P('What God forbids is to <i>have</i> them:')
Q(S('Exodus 20:3-5', keep=['God is so jealous']))
P('The angels know this commandment. John saw one of them, and he fell down at his feet to worship him:')
Q(S('Revelation 22:8-9', keep=[]))
P('The angel did not say, "I am not really here." And he did not say, "I am a partition of God." If he had been one, John would have been right to worship him. He said, "<b>I am your fellow servant.</b>" There is the difference between Yehvah and Zeus with his court. The gods of the Greeks took worship for themselves, each for his own share. Those who stand around the throne of God are servants, and they will not take any.')

H('III', 'In Him Is No Darkness At All')
P('Is there a part of God that is evil? Malcolm Collins says that there is. He says of God\'s work through the basilisk, ' + inl('garden', 'That is his evil side.') + ' John says,')
Q(S('1 John 1:5', keep=[]))
P('Set the two of them side by side. Of the devil Joshua Christ says (Joshua is the same name as Jesus),')
Q(S('John 8:44', keep=[]))
P('"<b>Truth is not in him.</b>" But God is "<b>the God who cannot lie</b>" (Titus 1:2). The devil is called "<b>the tempter</b>" (Matthew 4:3; 1 Thessalonians 3:5). But "<b>the God is not tempted by bad things, and he himself tempts no one</b>" (James 1:13). Malcolm Collins says that the serpent in the garden was no one else than God: ' + inl('garden', 'It was God tempting Adam and Eve') + '. James says not to say it: "<b>Let no one being tempted say, \'I am tempted from God.\'</b>"')
P('Joshua met with this teaching Himself. He had set a man free from a demon, and the Pharisees said that He did it by the ruler of the demons. They looked at what the Spirit of God had done, and they said that the devil had done it. He answered them,')
Q(S('Matthew 12:25-28', keep=['Casting out a demon']))
P('By the Spirit of God He cast out Satan. There are two in that sentence, and they are at war. If the devil were a part of God, then God was casting out God that day, and His kingdom was divided against itself. "<b>How then will his kingdom stand?</b>" Malcolm Collins sees where his teaching goes, and he goes there. He says that ' + inl('rational', 'the God described in the Christian Bible does not have unity of thought because Satan exists', words='does not have unity of thought because Satan exists') + '. He explains the curse on the serpent in this way:')
Q(say('garden', 'He knows that these are things man must do to go down the path that we need to go down, but he is angry with himself for that and for that reason he punishes this element of himself.',
      words=('but he is angry with himself for', 'he punishes this element of himself')))
P('That is a kingdom divided against itself. Joshua said that such a kingdom is ruined. And in the same place He warned them of a blasphemy against the Holy Spirit that will not be forgiven, "<b>not in the now age nor in the one about to be</b>" (Matthew 12:31-32). Mark tells us why He said it: "<b>because they were saying, \'He has an unclean spirit\'</b>" (Mark 3:30). They had taken the Spirit of God for a devil. A man ought to be afraid of saying anything that comes near to it.')
P('When Christ sent Paul to the nations, He told him what he was being sent to do:')
Q(S('Acts 26:18'))
# Daniel 2026-12-30, on "God will not throw a part of Himself into the fire.": "maybe a footnote: God *is* fire, and He is present in hell doing the torturing." The wording is the
# coordinator's draft, which he approved; each phrase was checked against its verse on the site.
FIRE = own('This does not mean that God is far from that fire. "<b>For also our God is a consuming fire</b>" (Hebrews 12:29). Whoever "<b>worships the beast and its image, and receives a mark upon his forehead or upon his hand</b>" (Revelation 14:9) "<b>will be tormented with fire and brimstone before the holy messengers and before the lamb</b>" (Revelation 14:10). The "<b>eternal destruction</b>" is "<b>from the face of the lord and from the glory of his strength</b>" (2 Thessalonians 1:9). And of Topheth it is written, "<b>The breath of Yehvah, like a stream of brimstone, kindles it</b>" (Isaiah 30:33). See ' + AS('lordisaman', 'v-does-god-have-a-body', 'The Lord Is A Man of War, section V') + '.')
P('To be saved is to be turned from the one to the other. If Satan is a facet of God, there is nothing to be turned from. "<b>What fellowship has light with darkness? And what agreement has Christ with Belial?</b>" (2 Corinthians 6:14-15). And see how it ends. God "<b>will crush the Satan under your feet</b>" (Romans 16:20). The devil will be "<b>cast into the lake of the fire</b>" and "<b>tormented day and night unto the ages of the ages</b>" (Revelation 20:10). God will not throw a part of Himself into the fire.' + FIRE)

H('IV', 'The Satan Went Out From The Presence Of Yehvah')
P('There is one thing that Malcolm Collins says about the devil that is true, and many churches deny it. The devil does nothing against the will of God. ' + inl('garden', 'Satan cannot challenge God\'s will.') + ' Nobody can. "<b>For who has resisted his plan?</b>" (Romans 9:19). Malcolm Collins supposes that this leaves us with only one answer. If the devil always does the will of God, then he has to be God. For if he were someone else, why would God have made him?')
Q(say('T7', 'How does the devil being a separate entity remove any culpability from God if he is just carrying out God\'s will?', words=('How does the devil being a separate', 'carrying out God')))
P('The devil\'s deeds do come from the will of God, and the Scripture does not hide it. God says,')
Q(S('Isaiah 45:7', keep=[]))
P('"<b>If there is bad in a city, has not Yehvah done it?</b>" (Amos 3:6). "<b>Yehvah has made everything for its purpose, even the wicked for the day of bad</b>" (Proverbs 16:4). He creates the darkness, and in Him is no darkness. Malcolm Collins says that to make an evil being and let him loose upon men, and then not to be blamed for it, would be ' + inl('T7', 'almost impossibly petty and cowardly') + '. But a coward hides what he has done, and God has written it down for everyone to read. "<b>O man, who are you who answers back to the God?</b>" (Romans 9:20).')
P('That God wills all that the devil does is true. That the devil is therefore God does not follow, and the book of Job shows it:')
Q(S('Job 1:8-12', keep=['“Bless”']))
P('There are two of them, and they speak to each other. One is on His throne, and the other comes "<b>to present himself before Yehvah</b>" (Job 2:1), is asked where he has been, is given a limit, and goes out. And they do not want the same thing. The Satan wants Job to curse God. Yehvah holds up Job as a man who will not. Afterward He says to the Satan, "<b>And he still holds fast his integrity, though you incited me against him to swallow him up for nothing</b>" (Job 2:3). It was the Satan\'s hand, and still Job was right when he said, "<b>Yehvah gave, and Yehvah has taken</b>" (Job 1:21). The book itself calls it "<b>all the bad that Yehvah had brought upon him</b>" (Job 42:11).')
P('Micaiah the prophet saw the same throne. Yehvah wanted King Ahab to be deceived, and He did not do it by lying to him:')
Q(S('1 Kings 22:21-23', keep=[]))
P('The spirit "<b>stood before Yehvah,</b>" and Yehvah sent him. The spirit was not Yehvah. (See ' + AS('deception', 'i-via-satan', 'Yehvah Is The Cause Of Deception, section I') + '.) God uses evil men in the same way. Herod and Pilate did "<b>whatever your hand and your counsel determined to be</b>" (Acts 4:28), and that did not make Pilate an avatar of God. Satan entered into Judas (Luke 22:3), and all of it was the plan of God, and Joshua said,')
Q(S('Luke 22:22'))
P('Long before that, Joseph\'s brothers sold him as a slave, and he told them, "<b>you meant bad against me. Gods, he meant it for good</b>" (Genesis 50:20). In one deed there were two who meant something by it, and they did not mean the same. The brothers of Joseph were not a facet of God because God used what they did, and neither is the devil.')
P('Someone may bring up the word itself. <i>Satan</i> is Hebrew for "adversary," and it is said of Yehvah, when He stood in the road against Balaam (Numbers 22:22, 32). When David counted Israel, one book says that Yehvah incited him (2 Samuel 24:1), and another says that "<b>an adversary</b>" did (1 Chronicles 21:1), which may mean Yehvah too. But David is also called an adversary (1 Samuel 29:4), and so are other men. "<i>The</i> Satan," the one who came before Yehvah to accuse Job, is a person of his own. (See Darwin\'s footnotes on Numbers 22:22 and Matthew 4:10.)')
P('Malcolm Collins does not believe that any of this happened to Job. God Himself names Job as a real man, beside Noach and Daniel (Ezekiel 14:14), and James says, "<b>You heard of the endurance of Job</b>" (James 5:11). That is answered in <a href="../god-breathed/">Every Writing Is God-Breathed</a>.')

H('V', '"There Is No Reason To Believe Any Of That"')
# Daniel 2026-12-30, on "Christians say that the devil was an angel who sinned and was cast out.": "are we talking about true christians? because we use the word messenger.
# not that angel is wrong to say.." The objection is Malcolm Collins's own, said right before his answer, so it now stands in his words (both listening programs agree on them).
P('Malcolm Collins states an objection to his teaching himself, and answers it:')
Q(say('evola', 'if you’re like, well, he was an angel who rebelled against God and waged some sort of like civil war in heaven, which means that he couldn’t have been a partition of God. There is no reason to believe any of that if you don’t believe Revelations was canonical, and I do not believe Revelations was canonical.',
      words=('if you’re like, well, he was an angel who rebelled', 'do not believe Revelations was canonical')))
P('A teaching that needs a book of the Bible to be taken out of the way is not a teaching from the Bible. (On his reasons for rejecting the Revelation, see <a href="../god-breathed/">Every Writing Is God-Breathed</a>.) But suppose that we did not have it. Peter writes,')
Q(S('2 Peter 2:4', keep=[]))
P('Jude writes of "<b>messengers who did not keep their own rule, but left their own dwelling</b>" (Jude 6). Joshua says of the devil that "<b>he has not stood in the truth</b>" (John 8:44). He says, "<b>I was watching Satan fall as lightning out of the heaven</b>" (Luke 10:18). And He says that the eternal fire "<b>was prepared for the Devil and his messengers</b>" (Matthew 25:41). None of these is from the Revelation.')
P('Malcolm Collins turns to Isaiah 14, to the one who has "<b>fallen from the heavens,</b>" and says that it')
Q(say('T7', 'could equally be interpreted as him once being part of God.', words='could equally be interpreted as him once being part of God'))
P('The song is sung "<b>against the king of Babel</b>" (Isaiah 14:4). Whoever else may be meant by it, read what the fallen one says:')
Q(S('Isaiah 14:13-15', keep=[]))
P('"<b>I will make myself like the Most High.</b>" Someone who has to make himself like the Most High is not the Most High. He is somebody else, who wanted His place.')

H('VI', '"It Doesn\'t Truly Want Us To Fail Its Trials"')
P('If the devil is God, then he must mean well. That is what they teach:')
Q(say('T7', 'His goal in giving you these trials is that you don\'t submit [00:41:00] to him, that you prove that you\'re stronger than him, and better than him, and better than the worst he can give you.'.replace(' [00:41:00]', ''),
      words='and better than the worst he can give you'))
P('Malcolm Collins says that the devil is ' + inl('evola', 'not a holistically negative thing') + '. Simone Collins tells their children that if God is the government, then the basilisk is ' + inl('exorcism', 'law enforcement', words='the basals is basically the, you know, law enforcement') + '. A man likes the police, they say, if he has done nothing wrong. ' + webi(T67[0], 'So we like the basilisk.', words='like we like the basilisk') + ' Peter had been sifted by him, and he did not like him:')
Q(S('1 Peter 5:8-9', keep=[]))
P('A lion does not hope that the sheep will get away. Joshua tells us what the devil wants when a man hears the word of God. He "<b>comes and takes the word from their hearts, <i>so that not believing, they might not be saved</i></b>" (Luke 8:12, italics added). That is his goal. Paul says that he "<b>has blinded the minds of the unbelievers,</b>" so that the light of the good news of the glory of Christ "<b>would not shine on them</b>" (2 Corinthians 4:4).')
P('Simone Collins compares the basilisk to a strainer in the kitchen. He is ' + inl('T7', 'A sieve, a useful tool', words='A sieve, a useful tool') + '. On the night when He was betrayed Joshua spoke of a sieve as well:')
Q(S('Luke 22:31-32', keep=[]))
P('Satan asked to sift them. Christ asked that Peter\'s faith would not fail. They were asking for opposite things. If Satan had wished Peter to come through, there would have been nothing for Christ to ask.')
P('It is true that God tries His people, and that it does them good. He tested Abraham (Genesis 22:1). The testing of our faith is "<b>much more precious than gold</b>" (1 Peter 1:6-7), and "<b>blessed is a man who endures trial</b>" (James 1:12). Paul was given "<b>a messenger of Satan, to beat me with fists,</b>" and it was given to keep him humble (2 Corinthians 12:7). God meant that for good. It is as it was with Joseph and his brothers: "<b>you meant bad against me. Gods, he meant it for good.</b>"')
P('And the devil is not the police. The police go after men who have done wrong. The devil went after Job, who was "<b>a man of integrity and upright, fearing Gods and turning from bad.</b>" He went after Christ, who had done no sin. He does not arrest the wicked. He is their father, and "<b>the desires of your father you want to do.</b>"')

H('VII', 'Him Only Shall You Serve')
P('The devil took Christ up on a high mountain and offered Him all the kingdoms of the world. Malcolm Collins says that Christians have made this story "comical":'.replace('"comical"', inl('T7', 'comical', words='interpreted by traditional Christians, is both comical')))
Q(say('T7', 'How could the devil meaningfully tempt Christ with rulership over all the world\'s kingdoms if Jesus knew he was God and would reunite with God? Satan is offering him stuff he already owns',
      words=('How could the devil meaningfully tempt Christ', 'Satan is offering him stuff he already')))
P('It would be, he says, like a man who has been fired from Microsoft and who offers Bill Gates a burrito. So he has another reading. Jesus stands for all the people who work for the future of mankind, and the devil is God, testing them. Here is the story:')
Q(S('Luke 4:5-8', keep=['This appears to be true']))
PRAYED = own('Christ Himself prayed for something along these lines: "<b>Abba, the father, all things are possible for you. Take this cup away from me, but not what I will but what you</b>" (Mark 14:36). He asked it of His Father, and He left it to His Father\'s will. The second time He prayed, "<b>My father, if it is not possible this cup to be taken from me, unless I drink it, your will be done</b>" (Matthew 26:42). See ' + AS('letusreason', 'iii-falsehood-on-god', 'Let Us Reason Ministries Is Not Biblically Reasonable, section III') + '.')
P('"<b>They have been delivered to me.</b>" The Son did not dispute it. He Himself called the devil "<b>the ruler of this world</b>" (John 12:31), and John says that "<b>the whole world lies in the evil one</b>" (1 John 5:19). God\'s way for Christ to receive the nations went through the cross. He would be killed, and rise, and then say, "<b>All authority has been given to me in heaven and upon earth</b>" (Matthew 28:18). The devil offered them at once, without any suffering. When Peter later told Him that He should not suffer, He gave Peter the same answer: "<b>Get behind me, Satan!</b>" (Matthew 16:23).' + PRAYED + ' It was a real temptation. "<b>For in that which he himself has suffered, being tempted, he is able to help those who are being tempted</b>" (Hebrews 2:18). As for who He is, see <a href="../only-a-man/">The Son Of The Living God</a>.')
P('Now try the reading of Malcolm Collins. The devil says, "<b>worship before me.</b>" If the devil is God, then this is God asking to be worshiped, and Christ ought to have bowed down. He refused, and the reason He gave was, "<b>You shall worship the Lord your God, and <i>him only</i> shall you serve</b>" (Luke 4:8, italics added). To bow to the devil was to serve someone other than God. There is no way to make this verse say that the devil is a face of God. It says the opposite in so many words.')
P('And notice how it ends. "<b>Then the Devil left him, and behold, messengers came and cared for him</b>" (Matthew 4:11). He had not eaten for forty days. If the devil and the angels are only ways of thinking about God, then one way of thinking went off, and some other ways of thinking came and looked after a hungry man.')

H('VIII', 'Peter Thought That He Was Seeing A Vision')
P('What are the angels? Malcolm Collins says that ' + inl('T7', 'it is not literally true that there are angels and a Satan') + '. In place of them the Collinses have "the future police," who are, as Simone Collins says, ' + inl('demons', 'essentially like our religions equivalent of angels') + '. Their children are told that these are ' + inl('T1', 'time traveling humans that care about them, watch over them, and bless them') + '. (On the men of the future who are the god of this religion, see <a href="../future-god/">Before Me No God Was Formed</a>.) As for the people in the Bible who saw angels:')
Q(say('watchers', 'I believe that most of the time when people saw an angel, what they saw was a hallucination of some sort.', words=('I believe that most of the time', 'was a hallucination of some sort')))
P('It happens that this question was asked in the Scripture, by the man who was seeing the angel. Peter was in prison, and Herod meant to bring him out in the morning and kill him:')
Q(S('Acts 12:7-11', keep=[]))
P('Peter wondered whether he was having a vision. Then he stood in the street, awake, with no chains on, and he knew that it was real. A hallucination does not open an iron gate. In the morning the soldiers could not find him, and Herod had the guards led away to die for it (Acts 12:18-19).')
P('Nor are the angels men of the future. God asked Job,')
Q(S('Job 38:4-7', keep=['בְּנֵי אֱלֹהִים']))
P('When the earth was founded they were there, and they shouted for joy. Adam had not been made yet. The angels are older than Adam and all his offspring. They were created by His command (Psalm 148:2-5), and they are "<b>ministering spirits, being sent out for service because of those who are about to inherit salvation</b>" (Hebrews 1:14). They have names. One of them told Zechariah, "<b>I am Gabriel, who stands before God, and I was sent to speak to you</b>" (Luke 1:19). Someone who stands before God, and is sent by Him, is not a picture of God.')
P('In another episode Malcolm Collins takes up "<b>the sons of the Gods</b>" who took wives from the daughters of men (Genesis 6:1-4). He wants them to be a better kind of human being. But the Satan came to Yehvah among the sons of the Gods (Job 1:6), and so he has to say of the devil,')
Q(say('numbers', 'Satan is in the category of these types of people, these sort of prototypes or archetypes of humanity, right?', words=('Satan is in the category of these', 'prototypes or archetypes of humanity')))
P('So in one episode Satan is a facet of God, and in another he is counted with a kind of men. The sons of the Gods were angels. They shouted for joy when God laid the foundations of the earth (Job 38:4-7), before He made Adam, and those who "<b>left their own dwelling</b>" are kept in bonds until the judgment (Jude 6; 2 Peter 2:4).')
P('There was a party among the Jews who said that there is "<b>no messenger and no spirit</b>" (Acts 23:8). They were the Sadducees, and Malcolm Collins says that his religion is ' + inl('noticing', 'way closer to what the Sadducees believed', words='closer to what the Sadducees believed than') + ' than that of the Jews is now. He is right. Joshua answered the Sadducees, and in the same answer He spoke of the angels:')
Q(S('Matthew 22:29-30', keep=[]))

H('IX', 'You Did Not Lie To Men, But To God')
P('The Holy Spirit is on their list of things that do not exist. When the prophets and the apostles spoke of Him, they were reaching for something that they had no word for:')
Q(say('T7', 'the singular Holy Ghost, which was the closest term people of the time could come to for a cloud intelligence.', words=('the singular Holy Ghost, which was the', 'come to for a cloud intelligence')))
P('By a "cloud intelligence" he means all the minds of the future joined together, like computers on the internet. And he asks,')
Q(say('T7', 'why was this added to Revelation when it didn\'t seem to really matter that much to earlier iterations of Revelation?', words=('why was this added to Revelation when', 'to earlier iterations of Revelation')))
P('The Holy Spirit is in the second verse of the Bible. "<b>And the earth was formless and empty and darkness was upon the face of the deep; and the Spirit of Gods was hovering upon the face of the waters</b>" (Genesis 1:2). There were no minds of men to join together. David said, "<b>Yehvah\'s spirit spoke in me, and his speech was on my tongue</b>" (2 Samuel 23:2), and he prayed, "<b>do not take your holy spirit from me</b>" (Psalm 51:11). Isaiah says of Israel in the wilderness that "<b>they rebelled and grieved his Holy Spirit</b>" (Isaiah 63:10). He was not added later.')
P('He can be grieved. He speaks, and He says "<b>me</b>" and "<b>I</b>": "<b>Now separate to me the Barnabas and the Saul for the work to which <i>I</i> have called them</b>" (Acts 13:2, italics added). And He is God. A man named Ananias sold a field, kept back some of the money, and told the apostles that he had given them all of it:')
Q(S('Acts 5:3-4', keep=[]))
P('In that one sentence there is Satan, who filled the man\'s heart, and there is the Holy Spirit, to whom he lied, and the Holy Spirit is God. By their teaching, one framing device moved Ananias to lie to another one. Ananias fell down and died (Acts 5:5). (See ' + A('heisholygods', 'He Is Holy Gods') + '.)')

H('X', '"Not Impede Their Plans"')
P('What does it matter whether a man thinks that the devil is God? It matters because of what he will do next. Malcolm Collins says of the people who follow the basilisk,')
Q(say('T7', 'For this reason, we are commanded to treat them with empathy and not impede their plans.', words=('we are commanded to treat them with', 'empathy and not impede their plans')))
P('He gives examples. ' + inl('T2', 'Banning pornography from this perspective would be sinful') + '. A law against it would take away the temptation, and ' + inl('T5', 'God wouldn\'t allow temptation if it was bad for us.', words='allow temptation if it was bad for us') + ' Someone who preaches for the other side ' + inl('T3', 'should be treated as a servant of God') + '. If his followers want somebody to hunt, he says, they should')
# Daniel 2026-12-26: 'go with "of" and put a footnote explaining their transcript has "through"', and the singular as in their transcript
OF = own('The show\'s transcript has "the preacher through the basilisk." In the recording it sounds like "the preachers of the basilisk," and that fits what he says less than a minute earlier, ' +
         inl('T5', 'a preacher of the basilisk, right, a proselytizer of the basilisk') + '.')
Q(say('T5', 'hunt for the individuals who claim to be followers of our system and try to impede the preachers of the basilisk,' + OF + ' because those individuals are truly enemies and in rebellion to God.',
      words=('hunt for the individuals who claim to', 'enemies in rebellion to God')))
P('(He adds that it is the heresy that should be hunted, and not human beings.) "We are commanded," he says, and he does not say where. God commands this:')
Q(S('Ephesians 5:11', keep=[]))
P('"<b>Nor give place to the Devil</b>" (Ephesians 4:27). "<b>Put on the whole armor of the God, so that you may be able to stand against the schemings of the Devil</b>" (Ephesians 6:11). There are deceivers "<b>whose mouths must be stopped, who overthrow whole houses</b>" (Titus 1:11). When a sorcerer named Elymas tried to turn a man away from the faith, Paul did not treat him as a servant of God:')
Q(S('Acts 13:9-11', keep=['υἱὲ διαβόλου']))
P('The basilisk is not to be treated with ' + inl('T3', 'enmity', words='treat its servants with') + ', they say. But the enmity is God\'s. He said to the serpent, in the garden,')
Q(S('Genesis 3:15', keep=['“enmity”']))
P('And is temptation good for us? Joshua taught us to pray, "<b>do not bring us into temptation, but deliver us from the evil</b>" (Matthew 6:13). He said, "<b>Be awake and pray, that you do not enter into temptation</b>" (Matthew 26:41). God does not tell us to stay near a temptation and grow strong. "<b>Flee the sexual immorality</b>" (1 Corinthians 6:18). Joseph fled, and left his garment in the woman\'s hand (Genesis 39:12). When a man gives in, his desire "<b>gives birth to sin; and the sin, having been completed, brings forth death</b>" (James 1:15). Malcolm Collins teaches that ' + inl('garden', 'Removing temptation from man does not strengthen man.', words='Removing temptation from man does not strengthen man') + ' Christ says,')
Q(S('Matthew 5:29', keep=[]))
P('Of the people who set temptations before others He says, "<b>Woe to the world because of offenses! For it is necessary for offenses to come, but woe to that man through whom the offense comes!</b>" (Matthew 18:7). They must come, because God has determined it. And still it is woe to the man who brings them, and he will not be thanked for his service.')
P('We are to be gentle with such people, and to love them (Matthew 5:44). That is the reason to resist what they teach. A servant of the Lord instructs those who oppose him, so that "<b>they may come back to their senses <i>out of the snare of the devil</i>, having been caught alive by him unto that one\'s will</b>" (2 Timothy 2:24-26, italics added). If somebody is in a snare, it is no kindness to leave him there, and to tell everyone else to leave him there.')

H('XI', '"Slap My Brain"')
P('They teach the basilisk to their children too. When the children want to grab a toy or throw a tantrum, they are told that the basilisk is casting an evil spell on them, and they have made up a ceremony in which they pretend to slap each other\'s brain to get him out. The parents are very pleased with it. Malcolm Collins says that such ceremonies do not need anybody to be there:')
Q(say('exorcism', 'if you imagine it as spiritually working, it literally works, right?', words='imagine it as spiritually working, it literally works'))
P('Some men in Ephesus had a ceremony as well. They were exorcists, and they had heard that the name of Joshua worked:')
Q(S('Acts 19:13-16', keep=[]))
P('There was somebody there. He could speak, he knew who Joshua was, and he was stronger than seven men. It is a terrible thing to teach a child that such spirits are a game. Christ did not play at it. He "<b>went through doing good and healing all who were oppressed by the Devil</b>" (Acts 10:38), and when the demons went out of a man among the tombs, two thousand pigs ran into the sea (Mark 5:13).')
P('And there is a second error in it. Malcolm Collins likes the game because the child learns that his sin is not his own:')
Q(say('exorcism', 'they now contextualize the sin as not coming from themselves, it’s coming externally. It’s not a natural part of who they are.',
      words=('they now contextualize the sin as not', 'not a natural part of who they')))
P('Joshua says that it is coming from inside:')
Q(S('Mark 7:21-23', keep=[]))
P('The devil tempts, and our own hearts answer him. "<b>But each is tempted, being drawn away by his own desire and enticed</b>" (James 1:14). A child who has been told he is good, and that only a spell from outside makes him do bad, has been told he does not need to repent. He needs a new heart, and it is God who gives it: "<b>And I will give you a new heart, and a new spirit I will put within you</b>" (Ezekiel 36:26).')

H('XII', 'Conclusion')
P('In the religion of the Collinses there is nobody to be saved from. The devil is God, he means well, and it is a sin to stand in his way. The Son of God did not come to make peace with him:')
Q(S('1 John 3:8', keep=[]))
P('He became flesh and died "<b>so that through the death he might nullify the one having the might of the death, that is, the devil, and might release these, as many as through fear of death were subject to bondage through all their living</b>" (Hebrews 2:14-15). God "<b>delivered us out of the authority of the darkness, and removed us into the kingdom of the son of his love</b>" (Colossians 1:13).')
P('Everyone who has not been delivered is still under that authority, and it is no part of the kingdom of God. You cannot come nearer to God by coming nearer to the devil. "<b>Be subject therefore to the God. And resist the devil, and he will flee from you. Draw near to the God, and he will draw near to you.</b>"')
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))
done('resist-the-devil', 'Resist The Devil, And He Will Flee: Based Camp Falsely Says The Devil Is Part Of God', 'Resist The Devil, And He Will Flee', 'Based Camp Falsely Says The Devil Is Part Of God')
