# Builds docs/claude/basedcamp/their-worm/index.html: their teaching that there is no soul, no hell, and a resurrection into a simulation.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bcx import *
SC = 'Simone Collins'

Q(S('Mark 9:47-48'))
P('Joshua Christ said this about hell. (Joshua is the same name as Jesus.) Malcolm Collins, who hosts the podcast <i>Based Camp</i> with his wife Simone, says that there is no such place. ' + HOW)

H('I', 'What They Teach')
P('In "Tract 9," which they named "A God of the Gaps Is a God of Ignorance," Malcolm Collins says,')
Q(say('T9', 'Do you think if hell existed, the Bible wouldn’t have been very explicit about us and told us anything about it', words=('Do you think if hell existed', 'told us anything about it')))
P('In an episode about souls he says, ' + inl('souls', 'we also don’t believe in a literal soul', words='believe in a literal soul') + '. And in an episode about the heaven of the Muslims, Simone Collins says,')
Q(say('muslim', 'this idea of hell is, hell is deletion. The punishment is just you’re gone', SC, words='this idea of hell is, hell is deletion'))
P('So they teach three things. There is no soul apart from the body. Those who die know nothing until they are raised, and the ones who raise them will be the men of the far future, who will do it inside a computer. And whoever is not raised is erased, and never feels anything again. Malcolm Collins says that the Bible teaches all of this, and that heaven and hell came from somewhere else:')
Q(say('T9', 'They are not Christian or Jewish conceptions, but pagan Greek conceptions, which are stapled onto Christianity by people who wanted to believe the ancient Greek scholars were better than divine revelation.',
      words=('They are not Christian or Jewish conceptions', 'better than divine revelation')))
P('He says of himself, ' + inl('T9', 'I’m going to be very very thorough in arguing this', words='very very thorough in arguing this') + '. He wrote the tract, gave it to an LLM,' + llm_note() + ' and asked it for counter arguments ' + inl('T9', 'until it couldn’t come up with many counter arguments anymore', words='come up with many counter arguments anymore')
  + '. The LLM that he asked was Claude, which has written this article. Here are the counter arguments. Most of them are verses that he left out, and some of those stand right beside the verses that he read.')

H('II', 'What Solomon Wrote')
P('The tract begins with Ecclesiastes. Malcolm Collins says,')
DENY = own('The show\'s transcript has "to make sure you know this to deny this as a sin." In the recording he says, "to make sure you know this. To deny this is a sin."')
Q(say('T9', 'The same thing happens to you that happens to animals. You have the same type of soul as animals. God specifically is testing to make sure you know this. To deny this is a sin.' + DENY,
      words=('The same thing happens to you', 'know this to deny this as a sin')))
P('He begins to read at Ecclesiastes 3:18. Here is the passage, with the verse that comes before it:')
Q(S('Ecclesiastes 3:17-21', keep=['So Darwin words this verse in God In The Feminine', 'So Darwin words this verse in Douay-Rheims']))
P('Solomon says a man dies as a beast dies, both of them have breath, and both go back to the dust. That is so. But right before he says it, he says that "the Gods will judge the righteous and the wicked." He does not say that the beasts will be. And he says that the spirit of man "ascends up." Malcolm Collins tells his listeners the opposite, and says that Solomon is the one who says it:')
Q(say('T9', 'we’re told in Ecclesiastes very explicitly that if anyone tells you that an animal soul goes down and a human soul goes up, they are lying to you.',
      words=('told in Ecclesiastes very explicitly', 'they are lying to you')))
P('Solomon ends the book this way:')
Q(S('Ecclesiastes 12:7'))
# Daniel 2026-12-29: "this section might be a good place to link to the god's breath is man's breath article. footnote?" That article has no sections, so the link goes to the words after Job 34:14-15.
BREATH = own('God "breathed in his nostrils the breath of life" (Genesis 2:7), and Elihu says that if God should "gather to himself his spirit and his breath, all flesh would expire together, and man would return upon the dust" (Job 34:14-15). The breath that a man breathes is God\'s own breath. See '
             '<a href="../../atc/breath/#~hl=Quite%20evidently%20the%20Spirit%20of%20God%20and%20the%20breath%20of%20God%20keep%20men%20alive">Man\'s Breath is God\'s Breath is God</a>.')
P('In the written copy of the tract Malcolm Collins gives this verse two words of answer, "' + inl('T9', 'Eye roll', words=('Eye roll', 'literally breath not spirit'))[1:-1] + '," and says that the word means "breath." It goes on, ' + inl('T9', 'This is the exact same word used when describing how God breathed life into Adam', words=('This is the exact same word used', 'God breathed life into Adam')) + '. It is not. In Genesis 2:7 the word is <i>neshamah</i>. In Ecclesiastes 12:7 it is <i>ruach</i>, which is the word for "spirit" and also for "wind" and "breath." '
  'And whichever English word a man picks, Solomon says that it goes somewhere. The dust returns to the earth, and the other part of the man "returns to the Gods who gave it."' + BREATH + ' Malcolm Collins also reads his listeners an article from a magazine as proof. (He calls it "the Times article.") It says that ' + inl('T9', 'our breath doesn’t go anywhere. It just stops.', words=('When we stop breathing', 'It just stops')) + ' That is not what Solomon wrote. Then he closes with these words:')
Q(S('Ecclesiastes 12:13-14'))
P('A few lines above the passage about the beasts, Solomon says of men that God "has also put eternity in their heart" (Ecclesiastes 3:11). He does not say it of the beasts. Joshua told His disciples, "You differ from many sparrows" (Matthew 10:31).')

H('III', '"Your Soul Is Not Separate From Your Brain"')
P('Malcolm Collins says, ' + inl('T9', 'your soul is not separate from your brain') + '. He goes to Genesis 2:7, where the man "became a living soul," and says of the word "soul,"')
Q(say('T9', 'It’s something you are, not something you possess.', words='something you are, not something you possess'))
P('Part of this is true. The man became a living soul, and the same words are used of the fish and the beasts (Genesis 1:20, 24). Moses writes that "the soul of all flesh is its blood" (Leviticus 17:14; see ' + AS('lordisaman', 'vii-god-s-soul-god-s-blood', 'The Lord Is A Man') + '). The Scripture uses the word in more ways than one. But does it ever speak of the soul as something that a man has, which can leave his body? In the same book, when Rachel died, Moses writes,')
Q(S('Genesis 35:18'))
P('When a widow\'s son had died, Elijah prayed for him:')
Q(S('1 Kings 17:21-22'))
P('Rachel\'s soul was leaving. The child\'s soul had gone out of him, and Yehvah returned it. Malcolm Collins asks why, if the ancient Jews believed in such a soul, ' + inl('T9', 'why weren’t they writing about it', words=('If ancient Jews believed in this like', 'writing about it')) + '. They were. He says that he will go over ' + inl('T9', 'every single line in the Bible that could be used to argue') + ' against him, and he does not mention either of these.')
P('Then there are the words of Christ:')
Q(S('Matthew 10:28'))
P('Malcolm Collins says that this means,')
Q(say('T9', 'do not be afraid of someone who can kill your body, but someone who could have your name removed from the book of life',
      words=('do not be afraid of someone who', 'name removed from the book of life')))
# Daniel 2026-12-29: they hold that the working of the brain can be simulated; "maybe it's better to be a footnote, as it's not something malcolm is arguing in this particular case".
SIM = own('In another episode Malcolm Collins says that a man could be read, and raised again in a simulation: ' +
          inl('predictive', 'If an entity can see into the past, why couldn’t it just read us now and then raise us in the future in some sort of simulated environment?',
              words=('if an entity can see into the past', 'in some sort of simulated environment')) +
          ' But that would be a copy, and a copy is not the man. If it were made while he was still alive, there would be two of them, and he would feel nothing that was done to the other.')
P('Joshua named two things, the body and the soul, and He said that men can kill the one and cannot kill the other. If the soul were only the working of the brain, whoever killed the body would have killed the soul with it.' + SIM + ' In Luke the same warning reads, "You should be afraid of the one, after he kills, has the authority to cast into the hell" (Luke 12:5). So hell is what comes after a man has been killed. If a dead man feels nothing, it is no matter to him what is done with his corpse, and Joshua told His disciples to be afraid of nothing at all.')
P('He does say that God is able to "destroy" the soul in hell. Paul tells us what kind of destruction it is. It is "eternal destruction" (2 Thessalonians 1:9). Darwin Fish writes that it "is a continual state of being destroyed" (' + AS('hell', 'ii-the-pain', 'Hell, section II') + ').')
P('"What will a man give in exchange for his soul?" Joshua asked (Matthew 16:26). When Stephen was being stoned, he said, "Lord Joshua, receive my spirit" (Acts 7:59). He had no doubt that there was something for the Lord to receive, and that the stones could not touch it.')

H('IV', 'At Home With The Lord')
P('Where are the dead who belong to Christ? Paul writes,')
Q(S('2 Corinthians 5:6-8'))
P('Malcolm Collins says of this,')
Q(say('T9', 'This is very obviously not talking about death. It is clearly talking about the moments of life when you are not focused on the things of the body.',
      words=('This is very obviously not talking', 'focused on the things of the body')))
P('Paul says what he is talking about. The passage begins, "if our earthly house of the tent is torn down" (2 Corinthians 5:1), and it ends before "the judgment seat of the Christ," where each one will receive "the things done through the body" (2 Corinthians 5:10). The tent is the body. Peter wrote of it the same way when he knew that he was about to die: "the putting off of my tent is quick" (2 Peter 1:14). A man who has his mind on other things has not had his tent torn down.')
P('To the Philippians Paul wrote that Christ would be magnified in his body, "whether through life or through death," and then,')
Q(S('Philippians 1:21-24'))
P('He had two things to choose between, "remaining in the flesh" and "departing and being with Christ." Malcolm Collins says that ' + inl('T9', 'The next conscious experience he has or will be aware of after death is resurrection in the kingdom of God', words=('The next conscious experience he has', 'resurrection in the kingdom of God')) + '. Paul says nothing here about the resurrection. He speaks of leaving the flesh, and of being with Christ when he has left it. He also knew a man who was "caught up into the paradise," and he could not tell whether that man was "in the body" or "out of the body" (2 Corinthians 12:2-4). If a man cannot be out of his body, Paul would have known which it was.')
P('Paradise is also what Joshua promised to the man who was crucified beside Him:')
Q(S('Luke 23:43', keep=['παραδεισω']))
P('Malcolm Collins says that a paradise is only a garden:')
Q(say('T9', 'Now to speak of a garden when you are dying, it would be much more sane to assume he meant a cycle of life and death or a place of endless pleasure.',
      words=('Now to speak of a garden when', 'a place of endless pleasure')))
P('So he would have the thief ask to be remembered, and Joshua answer him that things die in gardens. Joshua said, "with me." The paradise that Paul knew of was not an orchard. It was in "the third heaven" (2 Corinthians 12:2, 4). And Joshua said, "today." Malcolm Collins has two answers to "today." One is that it would only seem so to the thief, because ' + inl('T9', 'they’ll be raised instantaneously from that person’s perception', words='be raised instantaneously from that person') + '. But Joshua did not say, "It will seem to you like today." He said, "Truly I say to you, today." The other is that ' + inl('T9', 'Jesus didn’t rise for three more days', words='rise for three more days') + '. That is an answer only if there is nothing to a man but his body, and that is the very thing which he set out to prove. Peter said of Christ that "neither was his soul forsaken unto Hades, nor did his flesh see corruption" (Acts 2:31). He speaks of the soul of Christ and of the flesh of Christ, and tells what became of each.')

H('V', 'The Verse He Left Out')
P('Malcolm Collins asks,')
Q(say('T9', 'If people are going to heaven, then why does the Bible say that they’re asleep, which is the closest thing it could have had to saying that they were in an unconscious state',
      words=('If people are going to heaven', 'in an unconscious state')))
P('The Scripture does call death sleep (John 11:11-14). It also says what it is that sleeps. When Joshua died, "many of the bodies of the saints who had fallen asleep were raised" (Matthew 27:52). In the grave a dead man\'s body looks like a sleeper, and like a sleeper it will be woken. But Malcolm Collins reads the first letter to the Thessalonians to show that there is nobody awake in heaven:')
Q(say('T9', 'So, he’s coming to the dead in Christ, not with the dead in Christ, and the dead in Christ are already asleep',
      words=('coming to the dead in Christ', 'dead in Christ are already asleep')))
Q(say('T9', 'This seems like a time when they’d be like, “And then the souls in heaven come down.” They don’t say that.',
      words=('And no mention of souls in heaven waiting', 'And then the souls in heaven come down')))
P('To his listeners he read verse 13 and went straight on into verse 16, as if they were one sentence. In the written copy there are three dots where the rest should be. This is what the three dots stand for:')
Q(S('1 Thessalonians 4:13-14'))
P('"The God will bring with him those who fell asleep." Malcolm Collins says that Christ is not coming with the dead, and Paul says that He is. Malcolm Collins says that this is where Paul would have told us about souls in heaven who come down, and this is where Paul told us. They will come with Christ because they are with Christ. A little earlier in the same tract he had said, ' + inl('T9', 'I’m trying to be so thorough here so that no one can say I left something', words='be so thorough here so that no one can say I left something') + '.')
P('There are many more like it. Moses died in the land of Moab (Deuteronomy 34:5), and on the mountain he was "speaking with" Joshua (Matthew 17:3). Samuel died and was buried (1 Samuel 28:3), and he asked Saul, "Why have you disturbed me to cause me to come up?" (1 Samuel 28:15). The writer to the Hebrews says that we have come "to spirits of righteous men made perfect" (Hebrews 12:23). And John saw some of them:')
Q(S('Revelation 6:9-11'))
P('They are dead, they remember how they died, they know that they have not yet been avenged, and they are told to wait. Malcolm Collins sets this aside because he does not believe the Revelation, which he calls ' + inl('T9', 'a vision trip') + '. That is answered in <a href="../god-breathed/#x-this-is-written-by-a-dumb-person">Every Writing Is God-Breathed</a>. For more on this see ' + AS('hell', 'iv-objections-to-the-reality-of-hell', 'Hell, section IV') + '.')

H('VI', '"Jesus Wouldn\'t Have Believed In This Stuff"')
P('Under all of this there is one argument that Malcolm Collins goes back to again and again. The Jews of that time did not believe in such things, and Jesus was a Jew of that time:')
Q(say('T9', 'we know that Jesus wouldn’t have believed in this stuff as a Jew of this period.', words='have believed in this stuff as a Jew of this period'))
P('It is not true of the Jews. Luke tells us what they believed:')
Q(S('Acts 23:8'))
P('There was a party among them that said there is no resurrection and no spirit. When the men of that party came to Joshua, He told them, "You are deceived, not knowing the writings nor the power of God," and He told them that God "is not the God of the dead but of the living" (Matthew 22:29, 32), "for all live to him" (Luke 20:38).')
P('And it would prove nothing if it were true. Joshua did not learn from the Jews around Him what happens to the dead. He told them, "You are from below. I am from above" (John 8:23), and, "What I have seen with my father I speak" (John 8:38). If He was only a Jew of that period, then we should ask what Jews of that period thought. That is answered in <a href="../only-a-man/">The Son Of The Living God</a>.')
P('Malcolm Collins found scholars who agree with him, and then he noticed something about them: ' + inl('T9', 'It’s most of the people who take this interpretation don’t believe that the Bible is right.', words=('most of the people who take this', 'believe that the Bible is right')) + ' That should have been a warning to him.')

H('VII', 'The Rich Man And Lazarus')
Q(S('Luke 16:22-24', keep=['Αιδη', 'This is the fate of all the wicked']))
P('The rich man has died, and he has been buried. He sees, he speaks, he is thirsty, and he is in pain. It is not the last day yet, because he has five brothers who are still alive in his father\'s house, and he wants them to be warned (Luke 16:27-28). If this happened to one man, then all that Malcolm Collins teaches about death is false. He gives two reasons for saying that it did not:')
Q(say('T9', 'The first being that it is after a list of parables. The second, and this is the big one, is that Hades is not Christian.',
      words=('The first being that it is after', 'a big one, is that')))
P('As to the first, Joshua does not call it a parable. He says, "There was a certain rich man" (Luke 16:19), and He gives the poor man\'s name. Darwin Fish writes, "Luke 16:19-31 is no parable or make believe story. Christ spoke truth about two real men" (' + AS('hell', 'iv-objections-to-the-reality-of-hell', 'Hell, section IV') + '). And if it were a parable, that would not help Malcolm Collins. What Joshua tells us in a parable is true also, for God is not a liar (Romans 3:4).')
P('Malcolm Collins explains the second in another episode: ' + inl('muslim', 'it would say Sheol if it meant like the real Jewish hell, right? But it didn’t. It said Hades.', words=('it would say Sheol if it meant', 'It said Hades')) + ' But Luke wrote in Greek, and Hades is the Greek word for Sheol. David wrote, "you will not leave my soul to sheol" (Psalm 16:10), and when Peter quotes him, Luke writes, "you will not forsake my soul into Hades" (Acts 2:27). If the word makes Luke 16 a story about Greek gods, then it does the same to the psalm. Joshua says it in other places where He is telling no story. Capernaum "will be brought down to Hades" (Matthew 11:23). The gates of Hades shall not prevail against His assembly (Matthew 16:18). And when He had risen from the dead, He said, "I have the keys of the death and of the Hades" (Revelation 1:18).') 
P('Nor were the dead silent in the Sheol of the Jews. Isaiah tells the king of Babylon what will happen when he dies:')
Q(S('Isaiah 14:9-10', keep=['רְפָאִים']))
P('Ezekiel says the same of Pharaoh: "The gods of mighty ones shall speak to him out of the midst of sheol" (Ezekiel 32:21). Neither of these men learned it from the Greeks.')
P('What does he say, then, that Joshua was doing when He told this to the Pharisees?')
Q(say('T9', 'So, he used an alternate afterlife, I think, assuming that people would know that the afterlife wasn’t real',
      words=('So, he used an alternate afterlife', 'people would know that the afterlife')))
P('By this account Christ warned men of a flame that He knew was not there. The Scripture says of Him, "nor was deceit found in his mouth" (1 Peter 2:22). And look at what the rich man asked for. He wanted someone to go and tell his brothers, "so that they don\'t also come into this place of torment" (Luke 16:28). He would say the same to Malcolm Collins. Abraham\'s answer was, "They have Moses and the prophets. Let them hear them" (Luke 16:29).')

H('VIII', '"More Like A Trash Dump"')
P('The word that Joshua most often uses for hell is <i>Gehenna</i>. It is the Greek for "valley of Hinnom," as Darwin Fish notes at Matthew 5:22 and Joshua 15:8. That valley lies beside Jerusalem, and in it the people of Judah burned their sons and daughters to Molech (2 Kings 23:10; Jeremiah 7:31). Malcolm Collins says that Joshua was talking about nothing more than this place, which he says was ' + inl('T9', 'more like a trash dump') + ' in those days:')
Q(say('T9', 'He is saying the worms that eat them don’t die because they are well fed and the fire does not go out because it literally did not go out. It was a constant fire. But notably does not say they do not die.',
      words=('the fire does not go out because', 'notably does not say they do not die')))
P('The Scripture says nothing of a garbage fire in that valley. But the name does come from there. Does that mean that Joshua was speaking of the valley? Look at what He says about hell.')
P('Those who kill the body "after these things do not have any more to do" (Luke 12:4). It is God who, "after he kills, has the authority to cast into the hell" (Luke 12:5). Any man could throw a corpse on a dump.')
P('It is a sentence passed on the guilty: "How may you escape from the condemnation of hell?" (Matthew 23:33).')
P('It was made for the Devil. The fire into which the cursed will go is "the eternal fire that was prepared for the Devil and his messengers" (Matthew 25:41). That is not a fire that men lit outside Jerusalem.')
P('Those who are in it weep. The wicked will be cast "into the furnace of fire. There will be the weeping and the gnashing of teeth" (Matthew 13:42). The article says of this furnace, ' + inl('T9', 'Those don’t burn forever. They are consumed by fire and then are no more.', words='They are consumed by fire and then are no more') + ' It leaves out the weeping. Weeds do not weep when they are burned, and neither do the corpses on a dump.')
P('And it is worse than being killed. Right before Joshua speaks of the worm and the fire, He says,')
Q(S('Mark 9:42'))
P('A man who is thrown into the sea with a millstone around his neck is dead, and his corpse is lost with no burial. Joshua says that this would be better for him than what he is going to get. If what he is going to get is only death and a corpse without a burial, it is the same thing, and there is nothing better about it.')

H('IX', '"It Is The Worms That Never Die, Not The People"')
P('Of the worm Malcolm Collins says,')
Q(say('T9', 'it is the worms that never die, not the people that never die. Okay? It is the fires that don’t go out, not the people that don’t die.',
      words=('it is the worms that never die', 'It is the fires that')))
P('Joshua said it three times:')
Q(S('Mark 9:43-44', keep=['Job 24:19-20', 'τελευτα']))
P('Darwin Fish answers, "He says, \'their worm,\' not \'a worm.\' The people in hell have their own personal worm forever. The worm never dies, and it stays \'theirs\' forever" (' + AS('hell', 'iv-objections-to-the-reality-of-hell', 'Hell, section IV') + '). A worm cannot be theirs if there is no "they." And Joshua did speak of the people:')
Q(S('Matthew 25:46', keep=['Same exact word']))
P('Malcolm Collins does not explain this one himself. He says that the magazine article has already done it. This is what it said:')
Q(say('T9', 'the opposite of life is death, not torture. So the punishment is annihilation. But why does it involve quote unquote eternal fire? Because the fire never goes out. The flames, not the torments, go on forever.', 'Malcolm Collins, reading',
      words=('the opposite of life is death', 'the torments, go on forever')))
P('But the verse does not say that only the flames are eternal. It says that the punishment is. A man who does not exist is not being punished. The article itself says of this annihilation that ' + inl('T9', 'it will not hurt once it is finished') + '. The punishment that Joshua spoke of is not finished. It lasts as long as the life of the righteous, for He used the same word for both in the same sentence. And of the torments John writes,')
Q(S('Revelation 14:11'))
P('The beast and the false prophet are cast into the lake of fire alive (Revelation 19:20). A thousand years go by, and then the devil is cast into it, "where also the beast and the false prophet are. And they will be tormented day and night unto the ages of the ages" (Revelation 20:10). They were not gone after a thousand years. "He who disobeys the son shall not see life; but the wrath of God remains upon him" (John 3:36).')
P('Malcolm Collins has another way to say that they are gone. He says that the book of life is a store of data, and that those who are not written in it cannot be raised:')
Q(say('T9', 'Those not written cannot be constructed. They remain in a state of non-existence that Jesus and early Jews understood as a default after death.',
      words=('Those not written cannot be constructed', 'understood as a default after death')))
P('He takes this from the last verse of Revelation 20. (He does not believe the Revelation, but he uses it here.) Once more he left out the verses which come before the one he read:')
Q(S('Revelation 20:12-15'))
P('Those who are not found in the book are standing there before the throne. The sea gave them up, and Hades gave them up. They have been raised, and each of them has been judged by his works, and after that they are cast into the lake of fire. It is what Joshua said would happen: "all who are in graves shall hear his voice and come forth," and "those who did evil, unto a resurrection of condemnation" (John 5:28-29).')
P('Then think of what He said about Judas: "Good was to him, if that man was not born" (Matthew 26:24). If Judas has been erased, he is the same as a man who was never born, and it would be no better for him if he had not been. And He said that some will have it worse than others. On the day of judgment it will be "more tolerable" for Sodom than for Capernaum (Matthew 11:23-24). The slave who knew his Lord\'s will "shall be beaten much," and the one who did not know, "shall be beaten little" (Luke 12:47-48). No one is erased a little. And Sodom has not been erased. Jude says that Sodom and the cities around it "are set forth as an example, undergoing a penalty of eternal fire" (Jude 1:7).')

H('X', '"A Good God Would Not Torture People"')
P('Behind the arguments about words there is another one. He gives it in "Tract 31":')
Q(web(T31[0], 'I think that a good god would not torture people for all eternity for minor, in many cases, infractions made in a human life.', 'Malcolm Collins, ' + T31[1]))
P('In "Tract 9" he likes his own reading because')
Q(say('T9', 'it fixes the problem of a just God burning someone in a lake of fire forever just for getting things wrong theologically or maybe existing before the message of God could reach them',
      words=('fixes the problem of a just God', 'message of God could reach them')))
P('And he says that this is why he reads it so: ' + inl('muslim', 'that’s why I take this interpretation where I’m like, “No, no, no, I don’t think he’s actually a jerk.”', words=('why I take this interpretation where', 'think he’s actually a jerk')) + ' He decided first what a good God would do, and then he made the words agree.')
P('Is hell cruel? Darwin Fish answers, "Yes it is. Hell is horribly cruel" (' + AS('hell', 'iv-objections-to-the-reality-of-hell', 'Hell, section IV') + '). Isaiah says so:')
Q(S('Isaiah 13:9'))
P('Is it unjust? Paul says that it is righteous:')
Q(S('2 Thessalonians 1:6-9'))
P('He had met the man who says otherwise. "Is not the God who inflicts the wrath unjust? I speak according to man. May it not be! How then will the God judge the world?" (Romans 3:5-6). And to the one who will not leave it there he says, "Yet indeed, O man, who are you who answers back to the God?" (Romans 9:20).')
P('Malcolm Collins calls the sins of men minor. Through one sin of one man death came to all men (Romans 5:12). James says that whoever keeps the whole law "and will stumble in one, has become guilty of all" (James 2:10). Joshua says that a man who calls his brother a fool "is subject to hell fire" (Matthew 5:22), and that men will give account of every idle word (Matthew 12:36). God is the one who says how great a sin is, and He is the one who was sinned against.')
P('What of those whom the message did not reach? They too know God, "for the God manifested to them," and "they are without excuse" (Romans 1:19-20). "For as many as sinned without law will also perish without law" (Romans 2:12). Idolaters, and "all the liars," have their part in the lake that burns with fire and brimstone (Revelation 21:8). And God weighs what each one knew. The one who did not know is beaten little, and the one who knew is beaten much.')
P('In the episode about the Muslims\' heaven it is said that ' + inl('muslim', 'you can’t make it right by hurting someone', words='make it right by hurting someone') + '. The Lord says, "Vengeance is mine. I will repay" (Romans 12:19). "It is a fearful thing to fall into the hands of living God" (Hebrews 10:31).')
P('And the same God says, "I have no pleasure in the death of the wicked, but that the wicked turn from his way and live. Turn, turn from your bad ways! And why should you die?" (Ezekiel 33:11). See ' + A('howcanagodoflovesendpeopletohell', 'How Can A God Of Love Send People To Hell?'))

H('XI', 'A Great Chasm')
P('Malcolm Collins does not say that all sinners are erased. He finds three classes of people in the Bible:')
Q(say('T9', 'The people who are blotted from the book of life, the people who are brought back and then given the chance to be, you know, educated by the righteous souls, right?',
      words=('The people who are blotted from the', 'educated by the righteous souls')))
P('The third class is the righteous, who will do the educating. As for the punishment of the second class, ' + inl('T9', 'you show up at a cocktail party in God’s metaverse and everyone pulls up your history', words=('show up at a cocktail party', 'everyone pulls up your history')) + '. He takes the three classes from Daniel:')
Q(S('Daniel 12:2-3'))
P('Daniel tells of two, those who awake to everlasting life and those who awake to "everlasting abhorrence." Malcolm Collins says of the second, ' + inl('T9', 'the rise to shame and contempt, not to torture', words='rise to shame and contempt, not to torture') + '. But the word for "abhorrence" is <i>dera\'on</i>, and it is found in only one other verse of the Scripture. That verse is about those whose "worm will not die, and their fire will not be quenched, and they will be an abhorrence to all flesh" (Isaiah 66:24). It is the verse that Joshua quotes when He speaks of hell. The second class in Daniel is not at a party. They are in the place which Malcolm Collins says does not exist. He sees it himself for a moment, and says that ' + inl('T9', 'the wicked may also be brought back to be eternally punished') + ', and then he explains it away.')
P('He says that the righteous will ' + inl('T9', 'rehabilitate the souls of the sinners in heaven', words='rehabilitate the the souls of the sinners in heaven') + '. Abraham told the rich man,')
Q(S('Luke 16:26'))
P('In the last chapter of the Scripture it is said, "He who does unrighteousness, let him do unrighteousness still" (Revelation 22:11). The city of God will never let in "he who does an abomination and a lie" (Revelation 21:27). Those who turn many to righteousness do it now, while there is time.')
P('The Scripture does tell of one generation to whom good news was announced after they had died, those who "once disobeyed, when the long-suffering of the God waited out in days of Noah" (1 Peter 3:20; 4:6; see ' + AS('hell2', 'i-salvation-after-death', 'Once In Hell, Always In Hell?') + '). It is a wonder, and it is not told of any others. It is also one more proof against him. They had been dead since the flood, and Peter says that Christ "preached to the spirits in prison" (1 Peter 3:19). Spirits who are in prison, and are preached to, have not been erased, and they are not asleep.')

H('XII', 'He Ate Before Them')
P('Malcolm Collins does believe in a resurrection of some kind. He says that the men of the far future, whom he calls God (see <a href="../future-god/">Before Me No God Was Formed</a>), will be able')
Q(say('T9', 'to grab the consciousnesses of those it favored when they died, given it can project itself at any point in time and history and place them within a virtual environment that represents the perfect reward for them.',
      words=('to grab the consciousnesses of those', 'represents the perfect reward for them')))
P('He finds this in Job, who says that he will see God from his flesh after his skin is gone. ' + inl('T9', 'They are in a virtual body', words='They are in a virtual body') + ', says Malcolm Collins. Job says,')
Q(S('Job 19:25-27'))
P('"Whom I will see for myself, and my eyes will behold, and not a stranger." If a machine reads a record of Job and makes a copy of him, the copy is a stranger, and it is not Job who sees God. And Job\'s Redeemer does not call him up inside a machine. "He will stand upon the dust."')
P('We do not have to guess what the resurrection will be like, because we have been told about a man who rose and will not die again. Christ is "the firstfruits of those who have fallen asleep" (1 Corinthians 15:20), and He "will transform the body of our lowly state, for it to become the same form with the body of his glory" (Philippians 3:21). Here is that body, on the day that He rose:')
Q(S('Luke 24:39-43'))
P('He had flesh and bones, He had the wounds in His hands and feet, and He ate fish. And when the women went into the tomb, "they did not find the body of the Lord Joshua" (Luke 24:3). If He had been copied into some other world, the body would still have been there. It will be so with us. All who are in graves will "come forth" (John 5:29). God "will also make alive your mortal bodies" (Romans 8:11). "This mortal must put on immortality" (1 Corinthians 15:53). Paul says "this mortal." It is the one that we have now.')
P('Paul calls it "a spiritual body" (1 Corinthians 15:44), and Malcolm Collins says, ' + inl('T9', 'I can think of no better way for someone 2,000 years ago to describe a person being resurrected in a simulation', words=('I can think of no better way', 'person being resurrected in a simulation')) + '. He is right that it is a body and not a ghost. But a simulation is not a body, and it is not spirit either. It is a picture of a body. What makes this body spiritual is the Spirit. God will raise us "through the dwelling of his spirit in you" (Romans 8:11).')
P('Joshua said, "In my father\'s house are many dwellings" (John 14:2). Malcolm Collins says that ' + inl('T9', 'if written today, they might have used the word for servers') + '. The dwellings are where Christ is: "I am coming again and will take you along to myself, so that where I am you also might be" (John 14:3). And the one who says "I" here is not a machine from the future. He was there with them when He said it. He rose with flesh and bones, and when He was taken up they were told, "This Joshua who was taken up from you into the heaven, so shall he come in the manner in which you saw him go into the heaven" (Acts 1:11).')
P('Malcolm Collins asks, ' + inl('T9', 'Why does God need a book for resurrection?') + ' and thinks that God has to keep our data, or He could not make us again. God does not need it. He "makes the dead alive, and calls things not existing as existing" (Romans 4:17). Paul asked a king who had trouble with this, "Why is it judged by you unbelievable, if the God raises the dead?" (Acts 26:8).')

H('XIII', '"Not My Heaven"')
P('Last, what does Malcolm Collins think of being with God forever? In the episode about souls he pictures it as sitting in a chorus, and says,')
Q(say('souls', 'If I’m living a existence where I can no longer affect anything and all I’m doing is just sitting there with my own pleasant experience, that to me sounds like a form of hell.',
      words=('living a existence where I can no', 'that to me sounds like a form of hell')))
P('The answer comes back, ' + inl('souls', 'Yeah, not my heaven', words='not, not my heaven') + '. In "Tract 9" they agree that a heaven with a cocktail party in it is better than one where ' + inl('T9', 'you’re just hanging out around God', words='just hanging out around God') + '. There is one thing missing from his picture of heaven, and it is God. David had one thing to ask for:')
Q(S('Psalm 27:4'))
P('Asaph writes, "Whom have I in the heavens? And besides you I desire none in the earth" (Psalm 73:25). "In your presence is fullness of joys," David says. "At your right hand are pleasures forever" (Psalm 16:11). Of the new Jerusalem it is written that "his servants serve him. And they will see his face" (Revelation 22:3-4). They are not idle, and they are not bored.')
P('Against this he reads from Winwood Reade, an enemy of Christ whose book he believes is from God. (See <a href="../god-breathed/">Every Writing Is God-Breathed</a>.) Reade said that the hope of living after death will be thought ' + inl('souls', 'a strange and selfish idea') + '. Paul says, "If in this life we have only hoped in Christ, we are more pitiable than all men" (1 Corinthians 15:19). He says that Christ "abolished the death, and brought to light life and immortality through the good news" (2 Timothy 1:10).')

H('XIV', 'Conclusion')
P('Malcolm and Simone Collins tell those who listen to them that the worst thing which can happen to a wicked man is that he will be gone, and will not feel it. Joshua says,')
Q(S('Luke 12:4-5'))
P('"It is appointed to men once to die, and after this, judgment" (Hebrews 9:27). The one who warned us of hell is the one who gave Himself so that we should not go there. "For so God loved the world that he gave his only begotten son, that everyone who believes in him should not perish but have eternal life" (John 3:16). See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

done('their-worm', 'Their Worm Does Not End (Based Camp)', 'Their Worm Does Not End', 'Based Camp Falsely Says There Is No Soul And No Hell')
