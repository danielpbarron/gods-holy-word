# Builds docs/claude/basedcamp/only-a-man/index.html: their teaching that Jesus is a human Messiah and not the Son of God.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bcx import *
MC = 'Malcolm Collins, '

Q(S('Matthew 16:16-17'))
P('Malcolm and Simone Collins, who host the podcast <i>Based Camp</i>, call their religion Techno-Puritanism, and they say that it keeps faith in Jesus as the Messiah. '
  'But the Messiah they mean is Joseph\'s son, a man and nothing more. This article answers that from the Scripture, which calls Him Joshua, the same name. ' + HOW +
  ' Two of the episodes are for paying subscribers, so those quotations come from the transcripts on their website and have no button.')

H('I', 'What They Teach')
P('Their website asks whether they believe "that Jesus is God\'s literal son," and it answers no:')
Q(web('faq/', 'Jesus is held to be the human Messiah of the house of David, a son of God only in the sense that God chose to relate to him as a son, as he adopts all believers through him.', 'technopuritan.com'))
P('Malcolm Collins says in "Tract 10,"')
Q(say('T10', 'the Messiah, as he\'s written in the Old Testament, is very clearly a man, which is the way that we or our branch of techno-puritanism, relates to Jesus. I think that he as we\'ve argued, did not claim to be literally the Son of God.', words='the Messiah, as he\'s written in the Old Testament, is very clearly a man, which is the way that we or our branch of technopuritanism, relates to Jesus. I think that he as we\'ve argued, did not claim to be literally the Son of God.'))   # Daniel 2026-12-29: "techno-puritanism"
P('And in "Tract 27,"')
Q(web(T27[0], 'I will never buy that Jesus is God.', MC + T27[1]))
P('He adds there that this is "not a part of techno puritanism necessarily." But it is what they teach, over and over, in at least twenty-seven episodes and on the website.')
P('Joshua is a man. "There is one God, and one mediator of God and men, a man, Christ Joshua" (1 Timothy 2:5). But He was a Man before there were any men on the earth, for "the second man is the lord out of heaven" (1 Corinthians 15:47), and He is God. Of whether this matters, He said,')
Q(S('John 8:24', keep=['εγω ειμι (egô eimi)']))

H('II', '"He Is Not Literally God\'s Son"')
P('"Tract 10" says that Jesus Himself denied it:')
Q(say('T10', 'But, more importantly, Jesus tells us he is not literally God\'s son on each of the three occasions he has pressed on the subject.'))
P('These are the three.')
SUB('A', 'Before the high priest')
P('The high priest asked Him, "Are you the Christ, the son of the blessed one?" (Mark 14:61). Malcolm Collins says this was two questions, and that Jesus said yes to the first and no to the second:')
Q(say('T10', 'He literally inverts their phrase. Are you the Son of God? No, I am the Son of Man.', words=('He literally inverts their phrase.', 'Are you the Son of God?')))
P('There is no "No" in the verse. He was asked one question, and He said, "I am":')
Q(S('Mark 14:62-64'))
P('If He had only said that He was a human Messiah, where was the blasphemy? The high priest heard more than that, and tore his clothes. And "the son of the man" does not take anything back. It is from Daniel, who saw "one like a son of man" coming with the clouds of the heavens, whom "all peoples, nations, and tongues should serve," and whose dominion does not pass away (Daniel 7:13-14). '
  'Luke tells what came next, when they heard Him call Himself the son of the man:')
Q(S('Luke 22:70-71'))
SUB('B', 'In the temple, when they took up stones')
P('When Joshua said, "I and the father are one" (John 10:30), the Jews took up stones, "because you, being a man, make yourself God" (John 10:33). "Tract 10" says that He was ' +
  inl('T10', 'correcting them here, pointing out there is no blasphemy in what he is saying') + '. There was no blasphemy because it was true. Read what He answered:')
Q(S('John 10:34-36', keep=['Psalm 82:6 (see also verses 1-7)']))
# Daniel 2026-12-27: Scripture does not say that the word of God coming to them is why they are called gods. "man's creator is a god. man is made in the
# image of a god. therefore, man is also a god." And: "just as the statue isn't the living thing it looks like, man is not immortal or from everlasting as his Creator is."
GODS = own('Man\'s Creator is a God, and He made man in His own image (Genesis 1:26-27), and so man is a god. In the same way, Adam "begot in his own likeness, as his own image" (Genesis 5:3), and his son Seth was a man, as he was. '
  '(The same reasoning shows that God is a Man; see ' + AS('lordisaman', 'ii-two-men', 'The Lord Is A Man, section II') + '.) But man is not God as his Creator is God. A statue looks like a man, but it is not alive as the man is. So too man is not immortal or from everlasting, as the One is who made him. '
  'God says to those whom He calls gods, "Nevertheless you will die like man" (Psalm 82:7). But He is "the only one having immortality" (1 Timothy 6:16), and of Him it is said, "from everlasting to everlasting you are God" (Psalm 90:2). '
  'There are "many gods and many lords, yet to us there is one God, the father, out of whom are all things" (1 Corinthians 8:5-6).')
P('He says there in so many words that He said it: "Son of God I am." His argument is from the less to the greater. God called men gods, "and the writing is not able to be destroyed" (John 10:35), so it means what it says (see ' + AS('hermeneutics', 'i-literal', 'Our Hermeneutics, section I') + ').' + GODS + ' If it is no blasphemy for the Scripture to call men gods, how much less is it blasphemy when He whom the Father sanctified and <i>sent into the world</i> says that He is the Son of God? '
  'He did not tell them that they had misheard Him, and they did not take it so. "Therefore, they sought again to seize him" (John 10:39). And just before this He had said of His sheep, "I give them eternal life, and they shall by no means perish forever; and no one will snatch them out of my hand" (John 10:28). No mere man can say that.')
SUB('C', 'With His disciples')
P('The third is where He says, "I am in the father and the father is in me" (John 14:11). They answer that He is in believers too, and so,')
Q(say('T10', 'Whenever Jesus says the Father is in him, he means it in the same way he believes the Father is in all believers.'))
P('But no believer may say what He said to Philip: "He who has seen me has seen the father" (John 14:9). No believer may say, "No one comes to the father except through me" (John 14:6). Malcolm Collins sees where that leads, and says that ' +
  inl('T10', 'The him here could be any believer') + '. Then there would be as many ways to the Father as there are believers. There is "one mediator" (1 Timothy 2:5). '
  'God dwells in those who love Christ because Christ comes to them with His Father: "and we will come to him and make a dwelling with him" (John 14:23).')
P('After He rose, one of those disciples told Him who He was:')
Q(S('John 20:28-29'))
P('In their cartoon for children they say that some would naturally ' + inl('cartoon', 'mistake him for a god') + ', as the crowd at Lystra took Paul and Barnabas for gods. See what Paul and Barnabas did. They tore their clothes and cried out, "Men, why are you doing these things? We also are like nature to you" (Acts 14:15). Peter would not let Cornelius worship him either (Acts 10:25-26). '
  'When Thomas said, "My Lord and My God!" Joshua did not stop him. He called all those blessed who believe it.')

H('III', '"If Jesus Is Literally God\'s Son, He Cannot Be The Messiah"')
P('They say that God cannot be His Father, because the Messiah had to come from David:')
Q(say('T10', 'It was Joseph\'s. The prophesied Messiah had to come from the paternal line of David. If Jesus is literally God\'s son, he cannot be the Messiah.'))
P('"It" is what they call His Y chromosome. They say the seed was Joseph\'s, and that God only helped. Matthew says otherwise:')
Q(S('Matthew 1:18-20'))
P('The angel calls Joseph "son of David" and tells him in the same breath that the child is not his. "Tract 27" argues that since Matthew and Luke give Joseph\'s forefathers, ' +
  webi(T27[0], 'they thought that Joseph was at least biologically the father') + '. But both of them take care to say that he was not. Matthew writes that each man "begot" the next, all the way down to Joseph, and there he stops: "Jacob begot Joseph the husband of Mary of whom was born Joshua" (Matthew 1:16). '
  'In the Greek "whom" is feminine. It means Mary only. And Luke writes, "being (as was supposed the son of Joseph)" (Luke 3:23). Men supposed it. The Collinses still do.')
P('As for David, Gabriel gave Mary both things at once. He did not think that one ruled out the other:')
Q(S('Luke 1:32-35', keep=['“The Son of God” - born of a virgin']))
P('He is God\'s Son, and David is His father. Paul says both as well: "concerning his son, the one who is from David\'s seed according to flesh" (Romans 1:3). Joshua put this very question to the Pharisees, who also looked for a Christ who was David\'s son and no more:')
Q(S('Matthew 22:42-45', keep=['He is His son, Romans 1:3']))

H('IV', 'The Virgin Will Conceive')
P('Tract 31 says that this came from the pagans:')
Q(web(T31[0], 'So where do you get gods literally impregnating women? Oh, that’s Greek pagan tradition.', T31[1]))
P('Zeus lay with women. Mary said, "How shall this be, since I do not know a man?" and the angel did not tell her that God would lie with her. He told her that the power of the Highest would overshadow her, "Because with God nothing shall be impossible" (Luke 1:34-37). '
  'Joseph "did not know her until she bore her firstborn son" (Matthew 1:25). It is as far from Zeus as the making of Adam is, who also had no mortal man for a father.')
P('They also say that God helped Sarah, Rachel and Hannah to conceive, and no one calls their sons the Son of God. That is so, because those women had husbands who knew them: "And the man knew Eve" is how such births are told (Genesis 4:1), and so it is with Hannah (1 Samuel 1:19). Of Mary it is told that no man had.')
P('Then they turn to Isaiah 7:14. Tract 31 says it is not about Jesus, since the sign was for king Ahaz, and that')
Q(web(T31[0], 'the prophecy didn’t actually say virgin. It said young woman who you would have assumed was a virgin because it meant, like, an unmarried young woman, but it doesn’t actually claim that she’s a virgin.', MC + T31[1]))
P('It is true that the sign was given to Ahaz, and that a child was born in his day (see ' + A('twovirginbirths', 'Two Virgin Births') + '). But look at what God had offered him:')
Q(S('Isaiah 7:11'))
P('A young woman having a baby is not a sign as deep as sheol or as high as above. It happens every day. A virgin bearing a son is a sign. And what God did in the days of Ahaz, He did again. Matthew says so, and he says what the word means:')
Q(S('Matthew 1:22-23', keep=['μεθ ημων ο θεος']))

H('V', '"Just Not In Most Of The Stories"')
P('The cartoon tells the children that only John says such things, because he wrote last:')
Q(say('cartoon', 'If Jesus was literally God, that seems like a pretty important thing to mention, yet it’s just not in most of the stories.', who=''))
P('It is in all of them.')
P('<b>Matthew</b> says that His name is "The God is with us" (Matthew 1:23). He records Joshua saying, "The Lord your God you shall worship and him only shall you serve" (Matthew 4:10), and then he records men worshiping Joshua, over and over: the wise men (Matthew 2:11), the disciples in the boat, who said, "Truly, you are the son of God!" (Matthew 14:33), and the eleven after He rose (Matthew 28:17). '
  'In none of these places does He tell them to stop.')
P('<b>Mark</b> begins, "The beginning of the good news of Joshua Christ, son of God" (Mark 1:1). Then he quotes Isaiah, "prepare the way of the Lord" (Mark 1:3). In Isaiah it is "the way of Yehvah" and "a highway for our Gods" (Isaiah 40:3), and the One who came on that way was Joshua. '
  'In the next chapter He forgives a man\'s sins, and the scribes ask, "Who is able to forgive sins except God alone?" (Mark 2:7). They were right about that.')
P('<b>Luke</b> tells of the man whom Joshua set free from the demons and sent home:')
Q(S('Luke 8:39'))
P('And the Father Himself said it out loud, in Matthew, Mark and Luke: "This is my beloved son, in him I am well pleased. Listen to him!" (Matthew 17:5). It was not said of Moses or Elijah, who were standing there.')

H('VI', '"More Than A Man, And So Show Their True Nature"')
P('The worst of it is what the cartoon does with 1 John 4. It quotes the verse that says that a spirit from God confesses Christ come in flesh, and then it tells the children,')
Q(say('cartoon', 'Many Christians today will tell you that Jesus was more than a man, and so show their true nature.', who=''))
P('So the children are taught that those who confess the Son of God have the spirit of the antichrist. Read on in the same chapter:')
Q(S('1 John 4:15'))
P('John wrote against men who denied that Christ came in flesh. He did not write in favor of men who say that flesh is all that came. He says "come" because Christ was somewhere before: "I have come down out of heaven" (John 6:38). "The word became flesh" (John 1:14), and "God was the word" (John 1:1). And John says plainly who the antichrist is:')
Q(S('1 John 2:22-23'))

H('VII', 'My Father Is Greater Than I')
P('They have some true things to say here. Joshua prayed to His Father. He said, "my father is greater than I" (John 14:28), and He called Him "the only true God" (John 17:3). They are right that the Trinity, as the churches\' creeds have it, is not found in the Bible. The Athanasian creed says that the Father, the Son and the Spirit "are not three Gods," and that none of them is greater than another. The Scripture says neither.')
P('But they go wrong in what they put in its place. From "greater than I" they conclude,')
Q(web(T31[0], 'clearly, it says that Jesus is lesser than God in some way at least. And so he said, so that means he was a man.', MC + T31[1], words=('clearly, it says that Jesus is lesser than God', 'so that means he was a man')))
P('A son is less than his father, and he is still what his father is. The Father Himself calls the Son God: "But to the son, \'Your throne, the God, is forever and ever\'" (Hebrews 1:8). He was "existing in God\'s form," and "considered it not a robbery to be equal to God" (Philippians 2:6).')
P('They also say that if He is God there are many gods, which the Old Testament forbids. It forbids other gods. It does not say that God is only one person. "He is holy Gods" (Joshua 24:19), and He said, "Let <i>us</i> make man in our image" (Genesis 1:26, italics added). See ' + A('heisholygods', 'He Is Holy Gods') + ' and ' + AS('lordisaman', 'iii-distinctions-between-the-father-and-the-son', 'The Lord Is A Man') + '.')

H('VIII', '"At The Same Scale As Jesus"')
P('Once He is only a man, He can be put on a list with other men. In "Tract 1" Malcolm Collins says of the Protestant reformers,')
Q(say('T1', 'They are prophets to me at the same scale, you know, whether it\'s, you know, Martin Luther or John Calvin at the same scale as Jesus or Mohammed.'))
P('And in "Tract 10" he says it would not matter if Jesus had been out of His mind:')
Q(say('T10', 'So even if Jesus was just a crazy person, okay, just hearing voices, he still served the role within prophecy of the Messiah through the way that his message changed the world'))
P('A madman who changed the world could not save anyone. God makes the difference between the prophets and Christ the first thing He says in the letter to the Hebrews:')
Q(S('Hebrews 1:1-3'))
P('Moses was a prophet, and "faithful in all his house as a servant," but Christ "as a son over his house" (Hebrews 3:5-6). Joshua told a story about this. A man sent servants to his vineyard, one after another, and they beat some and killed some. "Then having yet one beloved son of his, he sent him also to them last, saying that, \'They will respect my son\'" (Mark 12:6). The tenants knew very well that he was not one more servant.')

H('IX', 'Conclusion')
P('When Joshua said that He came down out of heaven, the men of His own country said, "Is this not Joshua the son of Joseph, whose father and mother we know?" (John 6:42). That is all that the Collinses have to say about Him. Peter said, "the son of the living God," and he was told that flesh and blood had not shown it to him (quoted at the top).')
P('In "Tract 31" Malcolm Collins tells those who call Jesus God\'s Son, ' + webi(T31[0], 'You aren’t claiming anything meaningful') + ', unless they only mean that God chose to think of Him so. God says that it is the difference between life and death:')
Q(S('1 John 5:10-12'))
P('He was not made God\'s Son by our believing it, and He does not stop being so because they do not. "He who does not honor the son does not honor the father who sent him" (John 5:23). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

done('only-a-man', 'The Son Of The Living God: Based Camp On Jesus', 'The Son Of The Living God', 'Based Camp Falsely Says Jesus Is Only A Man')
