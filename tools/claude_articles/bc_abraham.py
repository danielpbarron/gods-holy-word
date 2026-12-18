# Builds docs/claude/basedcamp/abraham-isaac/index.html, answering the Based Camp episode
# "Did Abraham F* Jews Through Human Sacrifice? (Why We Needed Two Covenants)" (2026-10-22).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bclib import *

EPU = episode('did-abraham-f-jews-through-child')

Q(darwin('Genesis', 22, 12))

P('In October 2026 Malcolm and Simone Collins released an episode of <i>Based Camp</i> called "<a href="' + EPU + '">Did Abraham F* Jews Through Human Sacrifice? (Why We Needed Two Covenants)</a>." '
  'In it Malcolm Collins says the binding of Isaac was a test that Abraham passed in ' + bq('the worst possible way', 'It was the worst possible way to pass it') + ', that God learned from it that the Jews needed a religion of strict rules, '
  'that the letters of Hebrews and James are only ' + bq('hypothesis', 'It’s a hypothesis that’s being said here in Hebrews') + ', and that the death of Christ was not a sacrifice for sin at all. '
  'Each of these is contrary to the Scripture. All quotations of the episode below are from its own transcript, and each one links to the place it is found there. '
  '(For the Collinses\' religion, "Techno-Puritanism," see ' + C('technopuritanism', 'Deus Ex Machina') + '.)')

H('I', 'God Says Abraham Passed')
P('Malcolm Collins says,')
Q(bc('The way that he passed it, which he tells... The angel tells him. He doesn’t say you love God. He says you fear God. It was the worst possible way to pass it. Not the best possible way to pass it.', 'Malcolm Collins'))
P('But this is what God said:')
Q(darwin('Genesis', 22, 1, 2))
Q(darwin('Genesis', 22, 11, 12))
Q(darwin('Genesis', 22, 15, 18))
P('"The Lord tests the righteous" (see <a href="#n-3">the footnote on "tested"</a>). God did not say Abraham gave the worst answer. He said "because you did this thing," "surely, blessing I will bless you," and "because you took heed to my voice." '
  'And to fear God is not a low thing. It is "the beginning of wisdom" (' + r('Proverbs', 9, 10) + '), and it is "the whole of man" (' + r('Ecclesiastes', 12, 13) + '; see ' + A('fearofgod', 'The True Fear of God') + ').')
P('The episode also says,')
Q(bc('God’s like, I’m done with you. Like, he he never talks directly to Abraham again. He always uses an intermediary', words='God’s like, I’m done with you. Like, he he never talks directly to Abraham again'))
P('But look at the words of the messenger: "By myself I swear, says Yehvah." As Darwin\'s footnote on verse 12 says, "From the language here, it is evident the messenger of the Lord is the Lord." '
  'It was Yehvah Himself who spoke from heaven, and it was Yehvah who swore by Himself (' + r('Hebrews', 6, 13, 'Hebrews 6:13-14') + ').')

H('II', 'Hebrews And James Are Scripture, Not "Hypothesis"')
P('The New Testament speaks of this event twice, and both times it praises Abraham. Malcolm Collins sets both aside:')
Q(bc('I think that a lot of what the Bible is outside of what Jesus says is people like we are today attempting to morally understand and build a faith system around the Jewish messiah, which had just come, but not necessarily completely infallible people.', 'Malcolm Collins'))
P('Here is what those two "not necessarily completely infallible" writers say:')
Q(rendering('', 'Hebrews', 11, 17, ref='Hebrews 11:17-19'))
Q(rendering('', 'James', 2, 21, ref='James 2:21-23'))
P('Abraham offered Isaac "by faith," was "justified out of works," and "was called friend of God." Darwin\'s footnote on ' + r('Genesis', 22, 18) + ' says the same: "Abraham was justified by works (' + r('James', 2, 21, 'James 2:21-24') + ')." '
  'To call these words the guesses of fallible men is to deny that they are the word of God:')
Q(rendering('', '2 Timothy', 3, 16, ref='2 Timothy 3:16-17'))
Q(darwin('John', 10, 35))
P('Peter calls Paul\'s letters "writings" like "the rest of the writings," and he warns what happens to those who twist them:')
Q(rendering('', '2 Peter', 3, 15, ref='2 Peter 3:15-16'))

H('III', 'Christ\'s Death Was The Sacrifice')
P('The worst thing in this episode is what it says about the cross. It says the Techno-Puritan tradition does not believe ' + bq('god is the type of entity that demands human sacrifices or that is satiated by human sacrifices or anything like a human sacrifice') + ', and that the story of Isaac was a warning against the way Christians understand the death of Christ. It goes on,')
Q(bc('it is Christ’s life that is the sacrifice. It is how he chose to live that is the sacrifice. It is not specifically how or that he died.'))
Q(bc('So death couldn’t have been a meaningful sacrifice.'))
P('But Abraham\'s own words on the mountain pointed to the Lamb God would provide:')
Q(darwin('Genesis', 22, 7, 8))
Q(darwin('John', 1, 29))
P('Malcolm Collins even quotes Romans 8:32 on the episode, "He who did not spare his own son," and calls it an "allegory." It is not an allegory. God delivered up His Son to death for sinners:')
Q(darwin('Romans', 8, 32))
Q(darwin('Romans', 3, 24, 25))
Q(darwin('Romans', 5, 8, 9))
Q(darwin('Matthew', 26, 28))
Q(rendering('', 'Isaiah', 53, 10))
Q(rendering('', 'Hebrews', 9, 22))
Q(rendering('', '1 Peter', 2, 24))
P('"Justified now in his blood." "My blood ... shed for many for forgiveness of sins." "Without shedding of blood there is no forgiveness." A gospel without the death of Christ for sins is "a different good news" (' + r('Galatians', 1, 6, 'Galatians 1:6-9') + '), and it saves no one. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

H('IV', 'No Voice Today Commands A Father To Kill His Child')
P('The episode spends a long time on parents who murdered their children because they believed God told them to. That is horrible, and the Collinses are right to be horrified. '
  'But the answer is not to say Abraham failed. The answer is that God has spoken in His Word, and His Word forbids it:')
Q(darwin('Leviticus', 18, 21))
Q(rendering('', 'Isaiah', 8, 20))
P('God alone gave that command to Abraham, and God alone stopped his hand. God is the One who kills and makes alive (' + r('Deuteronomy', 32, 39) + '; see ' + A('lordkills', 'THE LORD KILLS') + '). '
  'A voice that tells a parent to murder a child contradicts "the law and the testimony," and so it is not God.')

H('V', 'Abraham Was A Sinner Justified By Faith')
P('Malcolm Collins calls Abraham ' + bq('not a good guy') + ' because he twice said Sarah was his sister (' + r('Genesis', 12, 13) + '; ' + r('Genesis', 20, 2) + '), and the episode says he made his fortune this way. '
  'Abraham did sin in this, and the Scripture does not hide it. But it was Abraham who refused to be made rich by the king of Sodom:')
Q(darwin('Genesis', 14, 22, 23))
P('And the point of Abraham is not that he was sinless. It is that God justifies the ungodly who believe Him:')
Q(darwin('Romans', 4, 3, 5))

H('VI', 'Jesus Was Not A Magician')
P('Near the end, Malcolm Collins says of Jesus\' miracles, ' + bq('Jesus did nothing that good') + ' (that is, nothing as good as a magic trick), and he calls Him ' + bq('a magician homeless guy') + '. He says the Jews ' + bq('got screwed', 'So I think the Jews got screwed') + ' because no one could be expected to believe in such a man. '
  'But Jesus said His works were works no one else had ever done, and that those who saw them and did not believe have no excuse:')
Q(darwin('John', 15, 24))
Q(darwin('John', 9, 32))
P('The Jews did not believe because God hardened them, as the prophet said He would (' + r('Romans', 11, 7, 'Romans 11:7-8') + '):')
Q(darwin('John', 12, 37, 40))
P('That is not God "screwing" anyone. It is God doing what He pleases, and He is righteous in it (' + r('Romans', 9, 18, 'Romans 9:18-20') + '; see ' + A('deception', 'Yehvah Is The Cause of Deception') + ').')

H('VII', 'Conclusion')
P('In this episode Abraham\'s faith becomes a failure, the inspired letters of Hebrews and James become guesses, the miracles of Christ become magic tricks, and His death for sins becomes "not a meaningful sacrifice." '
  'This is not a deeper reading of the Bible. It is unbelief of the Bible. God says to all who hear it:')
Q(darwin('Acts', 17, 30, 31, fix=[('ofthe', 'of the'), ('inrighteousness', 'in righteousness'), ('himfrom', 'him from')]))
P('See also ' + BC('pre-adamites', 'One Blood') + ', on another Based Camp episode.')

finish('abraham-isaac', 'Abraham Passed The Test: Based Camp on the Binding of Isaac', 'Abraham Passed The Test',
       'Based Camp Says Abraham Failed, And Christ\'s Death Was No Sacrifice')
