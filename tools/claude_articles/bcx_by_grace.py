# Builds docs/claude/basedcamp/by-grace/index.html: that their religion is "works based", that faith means working for human flourishing, and that repenting does not undo what a man was (Tract 31).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bcx import *
GOD = 'Their transcript has "god," but he is clearly talking about God.'   # Daniel 2026-12-28; one note, the same marker at both places
SC = 'Simone Collins'; MC = 'Malcolm Collins, '

Q(S('Ephesians 2:8-10', keep=[]))
P('A man who has done evil all his life can be saved today, and it will not be by anything that he has done or ever will do. God saves him. He is saved by grace, through faith, and then he does good works, because that is what God made him new for. This is the good news of Joshua Christ (Joshua is the same name as Jesus). Malcolm and Simone Collins, who teach their own religion on the podcast <i>Based Camp</i>, do not believe it. In the tract that explains why, Malcolm Collins says,')
Q(web(T31[0], 'This is also why we’re a works based religion.', MC + T31[1]))
P('This article answers what they teach about faith, about works, and about what becomes of a man\'s past when he turns to God. ' + HOW + ' (Tract 31 was published for paying listeners only. It has no free audio, so its quotations link to the transcript on their website and have no button.)')

H('I', 'What They Teach')
P('Their website gives the question and the answer:')
Q(web('faq/', 'No. Tract 31 reads faith as allegiance to God, so a meaningful faith always produces works (James 2: faith without works is dead, and the demons also believe). Paul’s faith lines are read as being about works of the law, and the works that count are doing God’s will, which means working for the human flourishing God loves.', 'technopuritan.com',
      words=('No. Tract 31 reads faith as allegiance', 'for the human flourishing God loves')))
P('So a man is right with God if he means to be useful to mankind, and he is condemned if he does not mean to:')
Q(web('faq/', 'What condemns a person is not a broken rule or private doubt but a lack of intention to align with God’s goal of long-term human flourishing.', 'technopuritan.com',
      words=('What condemns a person is not a', 'goal of long-term human flourishing')))
P('In an earlier tract he read the words of James about faith and works aloud, and then he said,')
Q(say('T24', 'I think it’s a good argument for deeds mattering in addition to faith, and the faith alone interpretation is not one that techno-puritans or our tradition believes',
      words=('a good argument for deeds mattering in', 'interpretation is not one that techno puritans')))
P('And they say that the other teaching is wicked. Malcolm Collins says of salvation by faith alone that it ' + webi(T31[0], 'will cause, I think, most people of good moral character to deconvert, because it’s just obviously evil', words=('will cause, I think, most people of', 'because it’s just obviously evil')) + '.')

H('II', 'The Faith Without The Works Is Dead')
# Daniel 2026-12-30 (on resist-the-devil): where one of them reads a verse, it stands in his words, with a footnote naming the translation
JAMES = own('He reads James as the New International Version has it, except that it has "faith by itself, if it is not accompanied by action, is dead" and "I will show you my faith by my deeds." The show\'s transcript has "face" for "faith" in two places, and "god" for "God."')
P('They lean upon James, and we will not take James away from them. Malcolm Collins reads him aloud: ' + inl('T24', 'In the same way, faith by itself is not accompanied by action. It is dead. But someone will say, you have faith. I have deeds. Show me your faith without deeds, and I will show you my faith with deeds. You believe that there is one God. Good. Even the demons believe that and shudder', words=('In the same way, faith by itself is', 'Even the demons believe that and shudder')) + ' (James 2:17-19).' + JAMES + ' They are right to ask how anybody can get around him. The word that he reads as "action" and "deeds" is "works": "So also the faith, if it does not have works, is dead by itself" (James 2:17).')
P('A few verses later James says, "You see then that out of works a man is justified, and not out of faith only" (James 2:24). That is Scripture, and it means what it says. A faith that never does anything will not save anyone. Joshua turns away men who call Him "Lord, Lord" and do not do the will of His father (Matthew 7:21). Paul writes that the unrighteous "will not inherit God\'s kingdom," and he adds, "Do not be deceived" (1 Corinthians 6:9). God "will render each according to his work" (Romans 2:6). The Collinses speak of people who think that they may do whatever wicked thing they like as long as they believe. There are many such people, and there are teachers who tell them so, and they are on their way to hell.')
P('So the difference between us is not whether a saved man does good works. He does. The question is where his works come from, and what they are, and whether they are the reason that God received him. Look again at the verses at the top. We are saved "not out of works," and we are created "upon good works." The works are there, and they come after. "Every good tree makes good fruit" (Matthew 7:17), and no tree was ever made good by hanging fruit on it.')
P('See ' + A('notbyworks', 'Not By Works') + '.')

H('III', 'What Abraham And Rahab Did')
P('What are the good works, then? They say that they are whatever helps mankind to flourish. James gives two examples, and they are the last ones that the Collinses would have chosen:')
Q(S('James 2:21-22', keep=[]))
P('Abraham bound his only son and took the knife in his hand. It is hard to think of a deed that did less for "long-term human flourishing." The promise of all his descendants was lying on that altar. And Malcolm Collins, who quotes James to prove that works are needed, does not believe that this was a good one. As soon as he has finished reading, he says,')
Q(say('T24', 'And I wouldn’t be raising Abraham doing attempting child sacrifice because a voice told him to at the height of moral clarity', words='child sacrifice because a voice told him to at the height of moral clarity'))
P('(We have answered this in <a href="../being-tested/">By Faith Abraham, Being Tested</a>.) But it is the work that James picked, and it was good for one reason. God had spoken, and Abraham believed Him and did it. James asks, "Do you see that the faith was working together with his works, and out of the works the faith was made perfect?" (James 2:22). The other example is Rahab (Rachab in our translation), who hid the spies. It did nothing for the flourishing of her city. She did it because she believed: "for Yehvah your Gods, he is Gods in the heavens above and on the earth beneath" (Joshua 2:11). "By faith Rachab the prostitute did not perish with those who disobeyed" (Hebrews 11:31).')
P('So you cannot take the faith out of James and leave the works. Without the faith these two works would have been a murder and a treason. And if you ask what God wants most of all to have done, they asked Joshua that very question:')
Q(S('John 6:28-29', keep=[]))
P('The Collinses quote Him where He says that a man must do "the will of my father" to enter the kingdom, and they tell us that this will is the good of mankind. He told us Himself what it is: "And this is the will of him who sent me, that all who see the son and believe in him should have eternal life" (John 6:40). See also who is turned away in the verses that they quote. They are not people without any works. They come with a long list of them, "in your name do many miracles," and they plead it before Him at the door (Matthew 7:22). He says, "I never knew you!" A man may even give away everything that he owns:')
Q(S('1 Corinthians 13:3', keep=[]))
P('And when they say that we love God by caring for mankind, they have put the second commandment in the place of the first. "Love the Lord your God in your whole heart and in your whole soul and in your whole mind.\' This is the first and greatest commandment" (Matthew 22:37-38). Love for your neighbor comes after it, and does not replace it.')

H('IV', '"He’s Talking About Jewish Law"')
P('Paul says over and over that we are not saved by works. Malcolm Collins answers that he only meant the ceremonies of the Jews:')
Q(web(T31[0], 'So this is not works in terms of being a good person or likely the law in which Jesus meant it, you know, loving other humans.', MC + T31[1],
      words=('So this is not works in terms', 'meant it, you know, loving other humans')))
P('Circumcision and feast days were certainly part of what he was arguing about. But listen to the reason that he gives:')
Q(S('Romans 3:19-20', keep=[]))
P('"Through law is knowledge of sin." Which law showed Paul his sin? He tells us, and it was not a rule about washing cups. "For I also had not known the desire, except the law was saying, \'You shall not desire\'" (Romans 7:7). That is one of the ten commandments. It is about the heart, and it was the very one that condemned him. It is not only the Jew who is shut up by this law. Every mouth is stopped, "and all the world."')
P('And Paul does not always say "works of law." Often he simply says "works," and he means the good ones:')
Q(S('Titus 3:4-5', keep=[]))
P('"Works which are in righteousness." He could not have said it more plainly. God called us "not according to our works, but according to his own purpose and grace which was given to us in Christ Joshua before eternal times" (2 Timothy 1:9). He chose Jacob when the boys had not been born yet, "not having done anything good or bad," so that His purpose would stand "not from works, but from the one who calls" (Romans 9:11). There was no Jewish law for Jacob to keep, and no circumcision for Abraham when it was counted to him as righteousness that he believed (Romans 4:10). And see what the opposite of works is:')
Q(S('Romans 4:4-5', keep=[]))
P('If a man works for a thing, then it is owed to him. God owes nobody. He "justifies the ungodly." In a religion that is "works based" that sentence cannot be said at all, because by that rule the ungodly are the ones who are left out. Malcolm Collins grants, when he comes to the words at the top of this page, that works come from faith, and faith from grace, ' + webi(T31[0], 'so it all comes down to God', words='so it all comes down to god') + '.' + own(GOD) + ' That is true. But then the religion is not based upon works, and he should stop saying that it is. "And if by grace, it is no longer from works, otherwise the grace is no longer grace" (Romans 11:6).')

H('V', '"That’s Just Like Paul Stuff"')
P('In the end they do not mind very much what Paul says. When people quote Ephesians to him, Malcolm Collins answers, ' + webi(T31[0], 'That’s just like Paul stuff, which I take seriously.') + ' And his wife says,')
Q(web(T31[0], 'That’s why I have a big issue with Paul because he said you can be saved by faith alone, whereas Jesus was really clear it’s your works.', SC + ', ' + T31[1],
      words=('That’s why I have a big issue', 'Jesus was really clear it’s your works')))
P('Was He? A woman who was known in the whole city as a sinner came in and wept on His feet. She had done nothing yet but weep, and love Him. This is what He said to her:')
Q(S('Luke 7:48-50', keep=[]))
P('"Your faith has saved you." He said to Nicodemus that everyone who believes in Him "should not perish but have eternal life" (John 3:16). He said, "he who hears my word and believes the one who sent me, has eternal life, and does not come into judgment, but has passed out of death into life" (John 5:24). Paul did not invent this. It was given to him, and it was Joshua who gave it. When He stopped him on the road to Damascus, He told him what he was to go and preach:')
Q(S('Acts 26:17-18', keep=[]))
P('"Forgiveness of sins," and a portion among those who are "sanctified by faith in me." Malcolm Collins says, ' + webi(T31[0], 'It’s important to note that Paul never even met Jesus.') + ' Paul says, "Have I not seen Joshua Christ our lord?" (1 Corinthians 9:1).')
P('They also set James and Peter against him, as the two who had known Joshua in life and did not teach this. But we have what Peter said when all of them were together in one room in Jerusalem, with James there to hear it:')
Q(S('Acts 15:10-11', keep=[]))
P('James stood up after him and agreed (Acts 15:13-19). Then James and Peter and John "gave right hands of fellowship" to Paul (Galatians 2:9), and Peter called his letters "writings," along with the rest of the Scripture, and said that unstable men twist them "unto their own destruction" (2 Peter 3:16). (See <a href="../god-breathed/">Every Writing Is God-Breathed</a>.)')
P('Why did Paul teach it, if it was not true? They have two answers. One is that his ideas were ' + webi(T31[0], 'around making it easier to be a Christian') + ', and so they spread. He could have had it easier than he did. "If I still preach circumcision, why am I still persecuted?" (Galatians 5:11). He told the new disciples that "through many tribulations we must come into the kingdom of the God" (Acts 14:22), and they had just seen him stoned and dragged out of a city. The other answer is that he had a bad conscience. He used to persecute the saints, and so he did not want to be measured by works. In Simone Collins\'s words, which her husband repeats after her,')
Q(web(T31[0], 'he’s a little concerned about the bad boy tokens here.', SC + ', ' + T31[1]))
P('Paul was not hiding it. He put it into his letters for everyone to read:')
Q(S('1 Timothy 1:15-16', keep=[]))
P('He says that this is why he was shown mercy. God took the first of sinners and saved him, so that nobody after him could think himself too bad. As for the good things that he had done, he says, "If any other thinks to have confidence in flesh, I more" (Philippians 3:4). "According to righteousness that is in law, having become blameless" (Philippians 3:6). He counted it all "to be dung, so that I may gain Christ, and be found in him, not having my own righteousness" (Philippians 3:8-9). A man who is worried about his score does not throw away his good marks.')

H('VI', '"That Repent On Your Deathbed Thing Doesn’t Work"')
P('Speaking about the religions that say a man may repent and be forgiven, Malcolm Collins says that theirs is different:')
# Daniel 2026-12-27: 'this word ["No"] is simone talking over malcom. does their transcript say this?' It does.
OVER = own('The show\'s transcript has "That repent on your- No ... deathbed thing doesn’t work." The "No" is Simone Collins, talking over him.')
Q(say('muslim', 'That repent on your deathbed' + OVER + ' thing doesn’t work.', words='deathbed thing doesn’t work'))
P('He goes on to say that it might work after all if it were a real repentance, because after death a machine will test the man, to see whether his soul has improved enough. Simone Collins says that what counts is what you have done. And when somebody says that we are saved through Christ alone and by faith alone, they say,')
Q(say('muslim', 'And I don’t think that sounds moral to me at all. No. It’s not a religion I wanna be a part of.', 'Malcolm and Simone Collins', words=('that sounds moral to me at all', 'not a religion I wanna be')))
P('We should say who it is that they are talking about. There was a man who really did repent on his deathbed, and we have the whole account of it. He was a criminal, and at first he reviled Joshua, as the other one did (Matthew 27:44). Then he repented:')
Q(S('Luke 23:40-43', keep=[]))
# Daniel 2026-12-27, on "He could not do one good work": 'he did do good works: he repented, and he warned the other condemned man'
P('His hands were nailed, and he had only hours to live, and still he did good works. He repented. He warned the other condemned man to fear God. He confessed that he was getting what he deserved. When others were mocking Joshua, he said that Joshua had done nothing wrong, and he called Him Lord. Paul preached that men should repent, "doing works worthy of the repentance" (Acts 26:20), and this man did them at once. But he did not hold them up to Joshua as the reason to receive him. He asked to be remembered. Even repentance is something that Joshua gives, along with "forgiveness of sins" (Acts 5:31).')
P('That is the religion that they do not want to be a part of. "Today with me." Nobody tested him to see how far he had improved.')
P('They give the hardest case that they can think of, somebody who ' + inl('muslim', 'tortured a kid or something like that') + ', and they say that there should be no grace for that. The Scripture has gone further. There was a king in Jerusalem named Manasseh. "He caused his son to pass through in the fire" (2 Kings 21:6), and he "shed very much innocent blood, until where he filled Jerusalem from mouth to mouth" (2 Kings 21:16). He did it for many years. Then he was led off to Babel with hooks in him:')
Q(S('2 Chronicles 33:12-13', keep=[]))
P('God heard Manasseh. If we do not like that, then we do not like God, "because he delights in kindness" (Micah 7:18). The workers who had been out in the heat all day did not like it either, when the ones who came at the eleventh hour were paid the same. The master said to one of them,')
Q(S('Matthew 20:13-15', keep=[]))
P('It does not mean that the evil goes unpunished. "He was pierced for our transgressions" (Isaiah 53:5). God did not wave Manasseh\'s sins away. He laid them on His own son. This too the Collinses reject, and we have answered them in <a href="../our-sins/">Without Shedding Of Blood There Is No Forgiveness</a>. But if you take away the cross, as they do, then of course forgiveness looks immoral. It would be.')
P('And let no one hear this and put it off. The other criminal was just as near to Joshua, and was dying just as soon, and he was blaspheming Him (Luke 23:39). "Today, if you will hear his voice, do not harden your hearts" (Hebrews 3:15).')

H('VII', '"The Evil Iterations Of You"')
P('Then what do they do with a man\'s past? For they say that it is true, in a way, that he can turn around and be received. They have found an explanation that suits them better than forgiveness. A man is not one person. He is a great many, one after another, a new one in every moment:')
Q(say('T7', 'yes, the you that is repenting is fully forgiven, but all of the previous iterations of you that were sinning are still completely damned.',
      words=('yes, the you that is repenting is', 'that were sinning are still completely damned')))
P('In Tract 31 he says it of a man who has lived his entire life "as evil as possible" and then becomes a Techno-Puritan:')
Q(web(T31[0], 'it is that that iteration of you which goes to heaven and the evil iterations of you which are destroyed.', MC + T31[1],
      words=('it is that that iteration of you', 'evil iterations of you which are destroyed')))
# Daniel 2026-12-27 asked for a footnote here on "the old man", then saw that the last paragraph of this section says it: no footnote.
P('Look at what has happened to forgiveness. The one who sinned is damned, and the one who is saved did not do it. So nobody has been forgiven anything. There is no longer any sinner who can say, "Thank you." It is a comfortable thought, for it means that the wicked things I have done were done by somebody else, and he says as much: ' + inl('T7', 'those don\'t matter because those aren\'t you anymore', words='matter because those aren') + '. A man who can say that has not looked very long at his sins.')
P('The Scripture holds the same man to answer for all that he has done. "Each of us shall give a word about himself to the God" (Romans 14:12). We must all appear before Christ, "so that each one may receive the things done through the body, according to what he practiced, whether good or bad" (2 Corinthians 5:10). When David repented he did not say that another David had taken Uriah\'s wife. He said, "my sin is continually before me" (Psalm 51:3). Paul did not say that some other man had hunted down the saints. He said, "I persecuted the assembly of the God" (1 Corinthians 15:9). When he wrote to Timothy, years after he had believed, he did not say that he used to be the first of sinners. He said, "of whom I am first." And to the Corinthians he writes,')
Q(S('1 Corinthians 6:9-11', keep=[]))
P('"These things some of <i>you</i> were. But <i>you</i> were washed" (italics added). It is the same people. The adulterer himself is washed, and he himself will be in the kingdom of God. That is why the woman wept and kissed His feet. "Her sins, which are many, have been forgiven, because she loved much. And to whom little is forgiven, loves little" (Luke 7:47).')
P('It is true that whoever is in Christ is "a new creation. The old things have passed away" (2 Corinthians 5:17). But he did not become new by deciding to change his ways, and the old man was not simply left behind in the past. He was put to death with Christ: "our old man was crucified with" Him (Romans 6:6). And of his sins God says, not that they are still standing there damned, but "none of his transgressions which he has done shall be remembered against him" (Ezekiel 18:22):')
Q(S('Micah 7:18-19', keep=[]))

H('VIII', '"Would God Punish One Of Those People?"')
P('If the thing that counts is a useful life, then it cannot matter very much whether a man believes. Malcolm Collins imagines two men. Both of them spend their lives trying to do what God wants, but one of them has doubts in his heart:')
Q(web(T31[0], 'Would God' + own(GOD) + ' punish one of those people? That to me seems absurd', MC + T31[1], words='That to me seems absurd because the doubt that they have'))
P('He says that a man cannot help his doubts. A doubt is ' + webi(T31[0], 'something that God has allowed to exist in their head') + ', and a God who judged him for it would be immoral. It is true that God rules over a man\'s heart. But Paul had heard this objection already. "You will say then to me, \'Why does he still find fault? For who has resisted his plan?\'" And he answers, "Yet indeed, O man, who are you who answers back to the God?" (Romans 9:19-20).')
P('Doubt is not a small and innocent thing. When God has spoken, to doubt Him is to say that He may not be telling the truth:')
Q(S('1 John 5:10', keep=[]))
P('"But without faith it is impossible to be well pleasing" (Hebrews 11:6). Not hard, but impossible. "He who does not believe has already been condemned, because he has not believed in the name of the only begotten son of God" (John 3:18). That is what condemns a person, and it is a different thing from what their website says.')
P('There is mercy for a man who doubts, and he does not get it by being useful. There was a father once who had brought his son to be healed, and he was not sure. "But if you are able to do something, help us." He did not defend his doubt, or say that God must have put it there. He cried out with tears:')
Q(S('Mark 9:23-24', keep=[]))
P('"Help my unbelief." And Joshua healed the boy.')

H('IX', '"If You Have The Hubris"')
P('Can a man know that he is saved? In a religion of works he cannot, because he can never know that he has done enough. Malcolm Collins once spoke of the early Puritans, whom they admire, and of how they used to torment themselves with the question:')
Q(say('determinists', 'if you have the hubris to believe that you are redeemed, you are saved, maybe that means that you\'re depraved and that you\'re not saved because what kind of holy person would believe that they\'re superior and actually good, right?',
      words=('if you have the hubris to believe', 'that they\'re superior and actually good')))
P('That would follow, if being saved meant being superior. But a man who is saved by grace does not believe that he is "actually good." He believes that God is. There is no pride in saying that you have been pulled out of the water. John wrote to such people so that they would be sure of it:')
Q(S('1 John 5:13', keep=[]))
P('"That you may know." It is the other man who boasts, the one who has something to show. Joshua told a story about the two of them "to some who trusted upon themselves that they are righteous":')
Q(S('Luke 18:10-14', keep=[]))
P('By the reckoning of a "works based religion," the Pharisee ought to have gone home justified. He gave more, and he harmed fewer people. The tax collector had nothing to offer, and he knew it, and he asked for mercy. "Where then is the boasting? It is excluded. Through what law? The works? No, but through a law of faith" (Romans 3:27).')

H('X', 'Conclusion')
# Daniel 2026-12-27: 'the traditional christian understanding is in many cases a tradition of men, but what malcom is referring to here is actually the truth. a footnote might be required here'
# He says it "on any of these points," the three of Tract 31: the Trinity, Christ as God's son, and faith alone.
TRAD = own('Much of what is called the traditional Christian understanding is the tradition of men. Joshua said to the Pharisees and scribes, "For leaving the commandment of God, you hold the tradition of men" (Mark 7:8). Malcolm Collins is speaking here of three points. One is the Trinity, and he is right that the Trinity, as the churches\' creeds have it, is not in the Bible (see <a href="../only-a-man/">The Son Of The Living God</a>, section VII). But that Joshua is the son of God, and that a man is saved by grace and "not out of works" (Ephesians 2:9), did not come from men. God has said it. When Malcolm Collins turns that down, he is not leaving a tradition of men, but the Scripture.')
P('Malcolm Collins says of all this that he ' + webi(T31[0], 'cannot come to a traditional Christian understanding') + '.' + TRAD + ' It seems moral to him that a man should be weighed. Then let him think about what is in the scale. "If you, Yah, should keep iniquities, my Lords, who could stand?" (Psalm 130:3). Isaiah weighed the good works of his whole nation, and his own with them, and he told us what they came to:')
Q(S('Isaiah 64:6', keep=['כְבֶגֶד']))
P('That was not said of our sins. It was said of our "righteousnesses." No one has ever been saved by them, and no one is going to be. But "Christ Joshua came into the world to save sinners," and He has never turned one away: "he who comes to me I will certainly not cast out" (John 6:37). A jailer in Philippi, who had just been about to kill himself, asked Paul what he had to do to be saved. Paul did not tell him to work for the flourishing of mankind. He said,')
Q(S('Acts 16:31', keep=[]))
P('That same night he washed their wounds, and gave them food, and rejoiced (Acts 16:33-34). There are his good works, and see when he did them.')
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))
done('by-grace', 'By Grace You Have Been Saved: Based Camp Falsely Says We Are Saved By Works', 'By Grace You Have Been Saved', 'Based Camp Falsely Says We Are Saved By Works')
