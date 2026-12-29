# Builds docs/claude/cbn/index.html, "The False Teaching Of CBN", at Daniel's request (2026-12-26): the tract names CBN
# under BEWARE and there was no article on the network. Darwin's article on its founder is atc/patrobertson/; what is
# quoted here are pages CBN itself has on cbn.com, on points that article does not take up.
from teachlib import *

C = 'https://cbn.com/article/'
MIRACLE, KINGDOM, FIVE = C + 'prayer/how-do-i-pray-miracle', C + 'salvation/pats-perspective-kingdom-power', C + 'obedience/five-secrets-unleashing-gods-miracle-power'
LOSE, EVIL, DIE = C + 'miracles/can-healings-and-other-miracles-be-lost-after-they-are-received', C + 'evil/why-there-evil-world', C + 'afterlife/where-do-people-go-when-they-die'
NEVER, ORIGINAL, FREE = C + 'hell/does-god-send-people-who-have-never-heard-christ-hell', C + 'sin/what-original-sin', C + 'christian-life/how-can-i-have-free-will-if-god-knows-everything-advance'
QGOD, QSAL = C + 'sin/theology-qa-god', C + 'sin/theology-qa-salvation'
DEBT, SECRET, GIVING = C + 'goals/how-do-i-get-out-poverty-and-debt', C + 'tithing/secret-financial-prosperity', C + 'tithing/giving-and-tithing'
PAT = 'Pat Robertson, '

V('Jeremiah', 23, 16, 17)
P('The Christian Broadcasting Network (CBN) was founded by Pat Robertson, who for decades hosted its program <i>The 700 Club</i>. He died in 2023, and his son Gordon Robertson leads the network. '
  'But the father still teaches there. When a reader brings CBN\'s website a question about God, evil, hell or prayer, the answer is very often Pat Robertson\'s.' + own_note(
  'Sources for this article: pages on CBN\'s own website, <a href="https://cbn.com/">cbn.com</a>, as they stood in December 2026. Most are by Pat Robertson, and most of those are taken from his book '
  '<i>Answers to 200 of Life\'s Most Probing Questions</i> (1984). Two are "Theology Q&amp;A" pages by J. Rodman Williams, who taught theology at Regent University, the school Robertson founded. One has no author but CBN.'))
P('Darwin Fish has answered a later book of his in ' + A('patrobertson', 'Pat Robertson: Tough Questions, Bad Answers') + '. This article takes up other things, things the network is teaching now.')

H('I', 'If The Lord Wills')
P('CBN\'s page on praying for a miracle warns against a prayer:')
said('Be careful not to start or end a prayer by saying blindly, "If it be Thy will."', MIRACLE, PAT + '"How Do I Pray For a Miracle?"')
P('Instead, it says, find out in advance what God will do, and then ask Him for the miracle you know He wants. The Lord Joshua, who knew the Father as no one else does, prayed this way on the night He was betrayed:')
V('Matthew', 26, 39)
P('He began His prayer with "if" and ended it with His Father\'s will, the very thing Robertson says to be careful of, and He taught us to pray, ' + sq('Let your will be', 'Matthew', 6, 10) + '. James commands such words, because we do not know what tomorrow holds:')
V('James', 4, 13, 16)
P('The brethren who could not persuade Paul to stay away from Jerusalem did not go on asking until they had an answer in advance. They said, ' + sq('Let the will of the Lord be', 'Acts', 21, 14) + '. '
  'And where we do not know what to pray, that is no fault to be cured. It is why the spirit helps us (' + r('Romans', 8, 26) + ').')

H('II', '"Command The Money To Come To Us"')
P('The same page goes on:')
said('We continue to ask God to act, when, in fact, He has given us the authority to act with divinely empowered speech. We are to declare that authority in Jesus\' name. '
     'We are to command the money to come to us, command the storm to be stilled, command the demon to come out, command the leg to grow, command the cancer to leave.', MIRACLE, PAT + '"How Do I Pray For a Miracle?"')
P('In another piece on the site he says of man under God,')
said('there can be control over the natural world. Winds, storms, disease, sickness, death, finances, even demons must obey.', KINGDOM, PAT + '"Pat\'s Perspective: Kingdom Power"')
P('Christ gave His twelve authority over unclean spirits and diseases (' + r('Matthew', 10, 1) + '). No verse gives anyone authority to call money to himself. And where the Lord speaks of saying to a mountain, ' + sq('Be taken up', 'Mark', 11, 23)[:-1] + ', which Robertson quotes), He does not tell us to stop asking God. His next words are, ' + sq('when you pray, whatever things you ask', 'Mark', 11, 24) + '. '
  'When He Himself commanded the storm, those who saw it did not learn that they could do it too. They were afraid, and asked who He was:')
V('Mark', 4, 41)
P('Paul worked miracles. When he had a thorn in the flesh, he did not command it to leave. He asked, three times, and was told no:')
V('2 Corinthians', 12, 7, 9)
P('No word of man brings a thing about unless God has commanded it:')
V('Lamentations', 3, 37, 38)

H('III', '"In God, There Is No Suffering, No Sorrow"')
P('Robertson\'s first secret for "unleashing" miracles is to know this about God:')
said('In God, there is no suffering, no sorrow, no defeat, and no want.', FIVE, PAT + '"Five Secrets to Unleashing God\'s Miracle Power"')
P('God is never defeated and He lacks nothing. But of sorrow and suffering His word says otherwise:')
V('Genesis', 6, 6)
V('Isaiah', 53, 3)
P('That is Yehvah grieved in His heart, and Yehvah the son, a man of sorrows, who said, ' + sq('My soul is very sad unto death', 'Matthew', 26, 38) + '. A god without sorrow is not the God who wept (' + r('John', 11, 35) + ').')
P('From this comes a rule about what Christians may say:')
said('Not understanding the power in the tongue, we say negative things like, "I feel terrible," which is almost a command for our bodies to hurt.', KINGDOM, PAT + '"Pat\'s Perspective: Kingdom Power"')
said('We make negative confessions constantly, thus assuring our failure.', KINGDOM, PAT + '"Pat\'s Perspective: Kingdom Power"')
P('Then David, Job, Paul and Christ assured their own failure, for they all said such things. A psalm given by God to be sung says,')
V('Psalms', 88, 3)
P('And Paul wanted the Corinthians to know how bad it had been. He did not hide it as a "negative confession." He said what God meant by it:')
V('2 Corinthians', 1, 8, 9)
P('We will give an account of every idle word (' + r('Matthew', 12, 36) + '). But it is God who wounds and heals, not our saying so (' + r('Deuteronomy', 32, 39) + ').')

H('IV', '"It Is Possible To Lose A Healing"')
P('Robertson tells of praying for a girl who was almost blind. She saw, he says, but then thought to herself that she was not supposed to see:')
said('Her healing went away. There was no way we could get it back. It just left.', LOSE, PAT + '"Can Healings and Other Miracles Be Lost after They Are Received?"')
P('Look at whom Christ healed. The man born blind could not answer everything the Pharisees asked him, and they threw him out. But he did not go blind again:')
V('John', 9, 25)
V('Mark', 7, 37)
P('Christ did warn a man He had healed that something worse might come to him. The danger was sin, not a doubtful thought: ' + sq('No longer sin, lest a worse thing happen to you', 'John', 5, 14) + '. '
  'If God gives sight, it does not hang on what the girl thinks of it. If He takes it away, He has done that too (' + r('Exodus', 4, 11) + '). Robertson leaves God out and puts the blame on a blind girl.')
P('Worse, he tells the sick whose voice it is that sends them back to their medicine:')
said('The devil has a way of coming to people and saying, "You are not really healed. You still have that disease, and you had better go back and take your medicine and put your braces on."', LOSE, PAT + '"Can Healings and Other Miracles Be Lost after They Are Received?"')
P('A man who is healed can put his braces away and everyone will see it, as they saw the lame man at the temple (' + r('Acts', 3, 16) + '). '
  'A man who still has the disease is not hearing the devil when he admits it. ' + sq('Those who are healthy have no need of a physician, but those having it badly', 'Luke', 5, 31) + ', said the Lord. '
  'Isaiah had figs put on Hezekiah\'s boil after God had promised to heal him (' + r('Isaiah', 38, 21) + '), and Paul told Timothy to take wine for his stomach (' + r('1 Timothy', 5, 23) + '). '
  'See ' + A('fredprice', 'Fred Price Is A False Teacher', '#xiv-sickness') + ', XIV. Sickness.')

H('V', '"God Is Not A Dictator"')
P('CBN\'s answer to why there is evil begins, ' + il('First of all, God does not cause evil.', EVIL) + ' J. Rodman Williams says the same on another page: God ' + il('is in no way responsible for sin', QGOD) + '. Yehvah says,')
V('Isaiah', 45, 7)
V('Amos', 3, 6)
P('Robertson\'s reason is that God would not rule by fear:')
said('What would happen if every time a man cursed God his tongue rotted out? God could do that, but then He would be ruling the universe through fear. God is not a dictator.', EVIL, PAT + '"Why is There Evil in the World?"')
P('It is an unhappy example, because it is what God has said He will do, to the peoples who fight against Jerusalem:')
V('Zechariah', 14, 12)
P('He does rule through fear. He commands the kings of the earth to serve Him that way, and tells them what will happen if they do not:')
V('Psalms', 2, 9, 12)
V('Jeremiah', 10, 7)
P('And no one can strike His hand or call Him to account:')
V('Daniel', 4, 35)
P('See Darwin Fish\'s ' + A('fearofgod', 'The True Fear of God') + ' and ' + A('deception', 'Yehvah Is The Cause of Deception') + '.')

H('VI', '"The Fire May Be Symbolic"')
P('Of the rich man in Hades, Robertson writes,')
said('Since fire does not hurt spirits, it is possible that the fire may be symbolic (see Daniel 3:25-27). It could be the fire of remorse, of thinking what could have been, yet was missed.', DIE, PAT + '"Where Do People Go When They Die?"')
P('The rich man did not ask for relief from remorse. He asked for water:')
V('Luke', 16, 23, 24)
P('That fire does not hurt spirits is an invention. The eternal fire was prepared for the devil and his messengers, and messengers are spirits (' + r('Hebrews', 1, 14) + '):')
V('Matthew', 25, 41)
V('Revelation', 20, 10)
P('In Daniel the fire did not hurt three men of flesh, because God was with them in it. In hell God destroys the soul and the body both (' + r('Matthew', 10, 28) + '), and He says three times over that the fire is not put out:')
V('Mark', 9, 43, 48)
P('To tell a sinner that the fire may only be regret is to take away the warning Christ gave him. See Darwin Fish\'s ' + A('hell', 'Hell', '#ii-the-pain') + ', II. The Pain.')

H('VII', '"God Does Not Judge People For Failure To Believe In Jesus"')
P('Asked about those who have never heard of Christ, Robertson says,')
said('God does not judge people for failure to believe in Jesus, but because they are sinners.', NEVER, PAT + '"Does God Send People Who Have Never Heard of Christ to Hell?"')
P('They are sinners, and this is the sin for which Joshua says a man is condemned already:')
V('John', 3, 18)
V('2 Thessalonians', 1, 7, 9)
P('Nor will anyone be able to say that he did not hear. ' + sq('But I say, did they not hear? Yes indeed', 'Romans', 10, 18) + '. God has made Himself known to all in what He made, so that they are without excuse (' + r('Romans', 1, 19) + '-20). '
  'Robertson adds that God will not condemn people ' + il('if their own consciences excuse them', NEVER) + ', though he grants that every one has sinned against his conscience. Paul\'s own conscience had nothing against him, and he did not rest on it:')
V('1 Corinthians', 4, 4)
V('Proverbs', 16, 25)
P('Of infants he writes that they ' + il('are not guilty of anything', NEVER) + ', and on another page,')
said('There is no such thing as "original guilt." God does not punish people for tendencies, only for what they do in light of what they know.', ORIGINAL, PAT + '"What is Original Sin?"')
P('Paul says that one man\'s trespass brought condemnation to all men, and made them sinners:')
V('Romans', 5, 18, 19)
P('What God does with each child who dies, Scripture does not tell us, and we should not say more than it says. He filled one with the holy spirit in his mother\'s womb (' + r('Luke', 1, 15) + '), '
  'and He hated another before he was born or had done anything bad (' + r('Romans', 9, 11) + '-13). If any are saved, it is because Christ saved them, and not because they had nothing to be saved from.')

H('VIII', '"Not Some Timeless, Immutable Decree"')
P('Does God work it all out in advance? Robertson answers no. He compares life to a basketball game in which God\'s spirit, angels and demons are invisible players who whisper directions to the visible ones, and concludes,')
said('There is not some timeless, immutable decree from God that governs man, but constant, loving help and direction from Him as well as hindrance from the enemy.', FREE, PAT + '"How Can I Have Free Will if God Knows Everything in Advance?"')
P('God is not one player on the court. He says,')
V('Isaiah', 46, 10)
V('Ephesians', 1, 11)
P('Even the men who killed His son did what He had decided beforehand:')
V('Acts', 4, 27, 28)
P('Williams carries the same thought into salvation:')
said('The elect are those who believe. God surely has the priority, but there must be the response of faith. We are elected by God as believers. Without faith there is no election.', QSAL, 'J. Rodman Williams, "Theology Q&amp;A: Salvation"')
P('He has it backward. Men are not appointed because they believe. They believe because they were appointed:')
V('Acts', 13, 48)
V('John', 15, 16)
P('See ' + A('calvinarmin', 'Calvinism &amp; Arminianism, Neither Are In The Truth', '#ii-unconditional-election-or-conditional-election-john-calvi') + ', II. Unconditional Election.')

H('IX', '"A Law Of Cause And Effect"')
P('To people "in debt or in poverty" Robertson teaches what he calls the Law of Reciprocity:')
said('This is a law of cause and effect, of action and reaction.', DEBT, PAT + '"How Do I Get Out of Poverty and Debt?"')
said('Regardless of the debt burden, a person should give a very minimum of 10 percent of his income to the Lord.', DEBT, PAT + '"How Do I Get Out of Poverty and Debt?"')
P('A man in debt owes what he has to someone else. Paul does not tell him to give a tenth of it away first:')
V('Romans', 13, 8)
P('Darwin Fish tells the one who already has debt, "Pay it off, if you can" (' + A('debt', 'Debt', '#viii-what-if-i-already-have-debt') + ', VIII. What If I Already Have Debt?). '
  'There might be a time, he says, to take on debt for mercy\'s sake, such as medical bills or a life in danger, as Paul was willing to take on what Onesimus owed (' + r('Philemon', 1, 18) + '-19). '
  'But of the one who ' + sq('makes himself rich, yet has nothing', 'Proverbs', 13, 7) + ' he writes,')
Q('<blockquote class="tp"><p>The human heart (' + r('Jeremiah', 17, 9) + ') desires to be rich (' + r('1 Timothy', 6, 9) + '), and this is one way it can manifest itself - giving away money that is not your own. ('
  + A('debt', 'Darwin Fish, Debt', '#vi-debt-for-someone-else') + ', VI. Debt For Someone Else?)</p></blockquote>')
P('Robertson makes no such distinction. He gives the debtor a rule, and tells him also to ' + il('Say out loud that you are going to be free from debt', DEBT) + ' every day. And the return is promised in numbers:')
said('If you give to God, He gives back thirty, sixty, and one hundredfold (see Matthew 13:23).', SECRET, PAT + '"The Secret of Financial Prosperity"')
P('Open that verse and there is no money in it. The seed is the word of God, and the fruit is what it does in the one who understands it. The one place where wealth comes into the parable is as a thorn:')
V('Matthew', 13, 22, 23)
P('God does bless the giver (' + r('2 Corinthians', 9, 6) + '-8). But no one gives to God first, as if giving worked like the physical world, where, CBN\'s page on tithing says, ' + il('for every action, there is an equal and opposite reaction', GIVING) + '. '
  'Paul asks, ' + sq('who gave to him first and he shall repay him?', 'Romans', 11, 35) + ' He warns Timothy about men who think godliness is a way to gain, and tells him to withdraw from them (' + r('1 Timothy', 6, 5) + ') and what the gain really is:')
V('1 Timothy', 6, 6, 10)
P('On tithing see ' + A('fredprice', 'Fred Price Is A False Teacher', '#viii-tithing') + ', VIII. Tithing.')

H('X', 'Conclusion')
P('CBN tells people that they can command money and storms, that God has no sorrow and causes no evil, that He does not rule by fear, that the fire of hell may be a feeling, that unbelief is not what men are judged for, '
  'that God has decreed nothing that governs them, and that giving is a law that pays. Its founder is dead and knows better now. His network goes on repeating him:')
V('2 Peter', 2, 1, 3)
P('See ' + A('savednot', 'You Think You\'re Saved, But You\'re Not!') + ' and ' + A('whatmustido', 'What Must I Do To Be Saved?'))

publish('cbn', 'The False Teaching Of CBN', 'December 26, 2026', "Each quotation was copied from CBN's website in December 2026 and links to its page.")
