# Builds docs/claude/fallenstate/in-passing/index.html: one article collecting claims about the Bible
# made in passing in episodes of The Fallen State whose main topic is something else.
import os, sys, re, json, html as _h
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *
import common

EPS = {}
for x in json.load(open('/home/user/tfs/eps.json')):
    m = re.search(r'#(\d+)\)', x['t'])
    if m: EPS[m.group(1)] = x
def ep(num):
    """Switches quotations to episode num and returns a link to it with its date."""
    u = episode(num); x = EPS[num]
    t = re.sub(r'\s*\(#\d+\)\s*$', '', x['t']).replace('\xa0', ' ')
    d = datetime.strptime(x['d'][5:16], '%d %b %Y').strftime('%B %Y')
    return f'episode {num}, <a href="{u}">{_h.escape(t)}</a> ({d})'

ATC = lambda page, anchor, name: f'<a href="../../atc/{page}/#{anchor}">{name}</a>'

Q(rendering('', 'Hosea', 4, 6))

P('Besides the episodes of <i>The Fallen State</i> answered in their own articles (see <a href="#xii-the-other-articles">the list at the end</a>), many episodes about other subjects say something about the Bible in passing. Jesse Lee Peterson puts the same few questions to nearly every guest: whether they have anger, whether they have forgiven their mother, whether their wife obeys them, whether women should lead. Those themes are answered in the other articles. This article collects the other claims, from Peterson and from his guests, that are contrary to the Scripture, each with the Scripture that answers it. '
  'The show publishes no transcripts, so the quotations below are from Claude\'s own transcription of each episode\'s audio, and each one links to its moment in the audio.')

H('I', '"God Said, Let No Man Teach You"')
P('In ' + ep('337') + ', Peterson asks his guest, a pastor,')
Q(fs('Um, why do you teach people the Bible? Because it shows them who God is. It shows them the will of God and it sets them free. But God said, let no man teach you.', 'Jesse Lee Peterson and Jerone Davison'))
P('and in ' + ep('253') + ' he says, ' + fq('And we have to erase all the knowledge that we know about him so we can discover the spirit of the Father.') + ' The words "you have no need that anyone teach you" are John\'s, and he said why he wrote them:')
Q(rendering('', '1 John', 2, 26, ref='1 John 2:26-27'))
P('John was warning against "those who deceive you," and he was teaching them as he wrote. Christ "gave some apostles, and some prophets, and some evangelists, and some shepherds and teachers" (' + r('Ephesians', 4, 11) + '), and Paul told Timothy to entrust what he had heard "to faithful men, who will be competent to teach others also" (' + r('2 Timothy', 2, 2) + '). Knowledge is not the enemy of God. "My people are destroyed for lack of knowledge" (quoted at the top). Jesus told the Sadducees, "You are deceived, not knowing the writings nor the power of God" (' + r('Matthew', 22, 29) + ').')

H('II', 'Sayings Peterson Puts In God\'s Mouth')
P('In ' + ep('372') + ', Peterson says, ' + fq('If you notice, every time the man listened to the woman, he suffers.') + ' and in ' + ep('401') + ', ' + fq('That\'s why God said every time you listen to the woman, you suffer, right?') + ' God said no such thing. What He said to Adam was,')
Q(darwin('Genesis', 3, 17))
P('Adam was cursed for listening to his woman against God\'s command, not for listening to her at all. Abraham was told, "All that Sarah said to you, listen to her voice" (' + r('Genesis', 21, 12) + ').')
P('In ' + ep('403') + ', Peterson says God said ' + fq('that you should not trust an angry person, that an angry person is a murderer') + '. Solomon wrote, "Do not make friends with an owner of anger" (' + r('Proverbs', 22, 24) + '), and John wrote, "Everyone who hates his brother is a murderer" (' + r('1 John', 3, 15) + '). Neither says that anger is murder, and God Himself is angry (section III below).')
P('In ' + ep('336') + ', after his guest names the sins of Romans 1, Peterson says, ' + fq('God doesn\'t call any of those things sins.') + ' But the law says,')
Q(darwin('Leviticus', 18, 22))
P('and Paul, "Do not be deceived. Neither sexually immoral ones, nor idolaters, nor adulterers, nor soft ones, nor men who lie with males ... will inherit God\'s kingdom" (' + r('1 Corinthians', 6, 9, '1 Corinthians 6:9-10') + '). See ' + FS('krissy-miles', 'The Sin Is The Lawlessness') + '.')

H('III', 'God Is Angry')
P('Peterson teaches that all anger is of the devil, and several guests try to meet him halfway. In ' + ep('299') + ', a pastor says of God, ' + fq('I believe he has righteous, righteous indignation, not anger.') + ' In ' + ep('383') + ', a Christian speaker says, ' + fq('And so anger does not come from God if you\'re looking at scripture.') + ' In ' + ep('438') + ', John Fugelsang says of Jesus in the temple, ' + fq('even he had moments of outrage. But he wasn\'t angry.') + ' But the Scripture says plainly,')
Q(darwin('Exodus', 4, 14))
P('"Gods is a righteous judge, and a God who is indignant every day" (' + r('Psalms', 7, 11) + '). Of Jesus in the synagogue it says, "And looking around at them with anger, being grieved by the hardness of their hearts" (' + r('Mark', 3, 5) + '). And Paul commands, "Be angry, and do not sin" (' + r('Ephesians', 4, 26) + '). Anger is not on the list of the fruit of the Spirit, but neither is it of the devil when it is anger at what God is angry at.')

H('IV', 'Saved By A Decision')
P('In ' + ep('455') + ', Che Ahn tells how he led his four-year-old son to the Lord: ' + fq('And so then I asked him, would you like to give your life to Jesus? He said yes.') + ' In ' + ep('336') + ', Aaron Edwards says, ' + fq('They just started praying the sinner\'s prayer and then I sort of accidentally prayed after them and then I got saved without really intending to.') + ' In ' + ep('447') + ', Tommy Quick says, ' + fq('The first gift that God gave you was the ability to make a moral decision') + ', and in ' + ep('181') + ', James Rumph says of the fall,')
Q(fs('We\'re in a fallen state I think that\'s a good thing because it gives us an opportunity to Utilize the gifts and grace that God has given us individually', 'James Arthur Rumph'))
P('But no one is born again by saying yes to a question or by repeating a prayer:')
Q(darwin('John', 1, 12, 13))
P('"So then, it is not of the one who wills, nor of the one who runs, but of God who has mercy" (' + r('Romans', 9, 16) + '). And the fall is no opportunity: "through one man the sin entered into the world, and the death because of the sin" (' + r('Romans', 5, 12) + '). See ' + ATC('calvinarmin', 'i-total-depravity-or-free-will-calvinists-contend', 'Calvinism &amp; Arminianism, section I') + '.')

H('V', 'Women')
P('Several guests have wives or are women who preach. In ' + ep('477') + ', Pastor Shyrone Richardson says of his wife, ' + fq('That girl can preach, doc.') + ' In ' + ep('201') + ', Pastor Deborah Manns says, ' + fq('I think that a female pastor running a church needs to have a husband or have a male pastor.') + ' In ' + ep('218') + ', Pastor Deidre Jones says, ' + fq('The order as far as church leadership is gender neutral in the passages in Ephesians chapter four.') + ' But Paul wrote,')
Q(rendering('', '1 Timothy', 2, 12))
P('and, "Let your women be silent in the assemblies, for it has not been permitted to them to speak, but to be in subjection, just as also the law says" (' + r('1 Corinthians', 14, 34) + '). A husband does not make it lawful. See ' + FS('jory-micah', 'Just As Also The Law Says') + ' and ' + FS('garland-hunt', 'Let A Woman Learn In Quietness') + '.')
P('Peterson errs the other way. In ' + ep('337') + ' he says that on the day of Pentecost the Spirit ' + fq('came upon the men') + ', and that Mary ' + fq('didn\'t even know who Jesus really was') + '. But before Pentecost the disciples were praying "with the women and Mary the mother of Joshua" (' + r('Acts', 1, 14) + '), and Peter said that day that God had poured out His Spirit so that "your sons and your daughters shall prophesy" (' + r('Acts', 2, 17) + '). Mary was told by the messenger that her son "shall be called the son of the Highest" (' + r('Luke', 1, 32) + '), and she "kept all these things, pondering it in her heart" (' + r('Luke', 2, 19) + ').')
P('In ' + ep('371') + ', Kali Fontanilla says of her husband, ' + fq('I would say I obey him when he\'s obeying God.') + ' But Paul says, "so also the wives to their own husbands in everything" (' + r('Ephesians', 5, 24) + '), and Peter says the same of husbands who "disobey the word" (' + r('1 Peter', 3, 1) + '). In ' + ep('367') + ', Jason Palmer rejects God\'s order because ' + fq('Quakers believe that all human beings are created equal.') + ' But "the head of every man is the Christ, and head of a woman is the man, and Christ\'s head is the God" (' + r('1 Corinthians', 11, 3) + '). See ' + ATC('women', 'iii-submission', 'Women, section III') + '.')

H('VI', '"There Is No Hate In God"')
P('In ' + ep('327') + ', Peterson says, ' + fq('There is no hate in God.') + ' His guest, Pastor Etienne Graves, says of God, ' + fq('He loves all people as do I.', words='He loves all people as do I.') + ' That God loves all is true. He so loved the world that He gave His son (' + r('John', 3, 16) + '), and He loves His enemies (' + r('Romans', 5, 8) + '). But He also hates. The Scripture says to God, "You hate all workers of iniquity" (' + r('Psalms', 5, 5) + '), and,')
Q(rendering('', 'Psalms', 11, 5))
P('He loves those whom He hates. See ' + ATC('godhateseveryone', 'i-god-hates-sinners', 'God Hates Everyone, section I') + ', ' + A('godislove', 'God Is Love') + ', and ' + FS('damon-garcia', 'You Shall Not Favor The Poor') + '.')

H('VII', 'Mary')
P('In ' + ep('226') + ', asked whether the Bible teaches praying to Mary, Joe Melendrez answers, ' + fq('There\'s nothing in the Catholic Bible.') + ' and that ' + fq('I believe that it stemmed from the Pope.') + ' In ' + ep('390') + ', Shayne Smith, who says Mary appeared to him and healed him, says, ' + fq('God is good and so is his mother') + '. Mary called God "my Savior" (' + r('Luke', 1, 47) + '), and "there is one God, and one mediator of God and men, a man, Christ Joshua" (' + r('1 Timothy', 2, 5) + '). See ' + FS('jay-dyer', 'Queen Of The Heavens') + '.')

H('VIII', '"God Made A Queer"')
P('In ' + ep('248') + ', Dylan Burns, asked whether God made queers, says, ' + fq('Yes. God made a queer.') + ' In ' + ep('153') + ', Father Tom Carey, an Episcopal priest, says, ' + fq('And he probably made zebras to make, so that\'s why he made gay people.') + ' God did give men over to those passions, as judgment: "the God delivered them into dishonorable passions" (' + r('Romans', 1, 26) + '). See ' + FS('damon-garcia', 'You Shall Not Favor The Poor') + ', section IV. Carey also says, ' + fq('Well, Original Sin really began with St. Augustine, which is about 400 years after the New Testament was written.') + ' But David wrote a thousand years before Augustine,')
Q(rendering('', 'Psalms', 51, 5))
P('and Paul wrote that "through one man the sin entered into the world" (' + r('Romans', 5, 12) + ').')

H('IX', 'Who Jesus Is')
P('In ' + ep('379') + ', Pastor Artur Pawlowski says, ' + fq('You gotta understand that Jesus gives up his being God when he came and dwelled among us') + '. But "in him dwells all the fullness of the Godhead bodily" (' + r('Colossians', 2, 9) + '), and "the word became flesh" (' + r('John', 1, 14) + '). He did not stop being what He was. See ' + ATC('lordisaman', 'viii-the-word-became-flesh-john-1-14', 'The LORD is a Man, section VIII') + '.')
P('In ' + ep('293') + ', Pastor Seymour Helligar says Jesus\' "I am" ' + fq('statement goes back to Genesis chapter three', words='that I am statement goes back to Genesis chapter three') + '. It goes back to Exodus 3:')
Q(darwin('Exodus', 3, 14))
P('In ' + ep('382') + ', Peterson presses his guests, ' + fq('you say God told you you can do greater work than God') + '. Jesus said nothing of the kind:')
Q(darwin('John', 14, 12))
P('"Greater than these," the works His disciples had seen, "because I go to my father." Not greater than God. On Peterson\'s claim that Jesus never said He is God, see ' + FS('theo-kousouli', 'Before Abraham Was, I Am') + '.')

H('X', 'The Kingdom And Religion')
P('In ' + ep('455') + ', Che Ahn says, ' + fq('Jesus is not just king over the church and over the family, he\'s king over the government, education, media, arts and entertainment.') + ' Jesus is King of all, but He told Pilate, "My kingdom is not out of this world" (' + r('John', 18, 36) + '), and the day when "The kingdom of the world has become our Lord\'s and his Christ\'s" comes with the seventh trumpet (' + r('Revelation', 11, 15) + '), not by Christians taking over the "spheres" of society now.')
P('In ' + ep('479') + ', Peterson says, ' + fq('No, God is not a part of any religion at all.') + ' But James wrote, "Religion pure and undefiled before God and father is this" (' + r('James', 1, 27) + '). The problem is false religion, not religion.')

H('XI', 'Other Errors')
P('In ' + ep('296') + ', Pastor Mark Burns says, ' + fq('like David said, in my house we shall serve the Lord') + '. It was Joshua: "And me, and my house, we will serve Yehvah" (' + r('Joshua', 24, 15) + ').')
P('In ' + ep('476') + ', Peterson says of the thief on the cross, ' + fq('He sinned all his life according to the Bible. And then at the very last minute, he was like, you know what, I\'m sorry, Christ. And Christ said, pretty cool, I\'ll see you in heaven.') + ' Here is what the Bible says:')
Q(darwin('Luke', 23, 40, 43))
P('In ' + ep('96') + ', Peterson says, ' + fq('Once he believed a lie of Eve, Eve became his mother.') + ' But "Adam was not deceived, but the woman, being deceived, came to be in transgression" (' + r('1 Timothy', 2, 14) + '). Adam sinned with his eyes open, by listening to his woman\'s voice (' + r('Genesis', 3, 17) + ').')
P('In ' + ep('274') + ', the atheist Aron Ra says, ' + fq('So it was impossible for me to read Genesis as if it\'s talking about an actual talking snake and cursed trees') + '. But Paul wrote, "as the serpent deceived Eve by his craftiness" (' + r('2 Corinthians', 11, 3) + '), and John names him: "the ancient snake, who is called Devil and Satan" (' + r('Revelation', 12, 9) + ').')

H('XII', 'The Other Articles')
P('These episodes are answered in their own articles: '
  + ', '.join(FS(n, t) for n, t in [
      ('kirt-schneider', 'The Blood Of The Covenant'), ('christian-democrats', 'Born From Above'), ('steve-wohlberg', 'So Shall He Come'),
      ('tovia-singer', 'Pierced For Our Transgressions'), ('satanist', 'The Fool Has Said'), ('garland-hunt', 'Let A Woman Learn In Quietness'),
      ('male-witch', 'Gods That Are Demons'), ('john-west', 'The Head Of The Woman'), ('miguel-martinez', 'Through One Man'),
      ('krissy-miles', 'The Sin Is The Lawlessness'), ('david-silverman', 'Without Excuse'), ('calvin-robinson', 'Make Yourself God'),
      ('stephen-gadberry', 'He Has Fixed A Day'), ('gerson', 'He Wrote Concerning Me'), ('gerald-johnson', 'The Straw And The Wheat'),
      ('exorcist', 'With A Word'), ('buddhist-priest', 'No Other Name'), ('catholic-nun', 'Another Foundation'),
      ('dinesh-dsouza', 'All The High Mountains'), ('daniel-brandenburg', 'I Became Dead'), ('michael-lee', 'Soul For Soul'),
      ('theo-kousouli', 'Before Abraham Was, I Am'), ('psychic', 'Appointed Once To Die'), ('gino-jennings', 'A Spirit Does Not Have Flesh And Bones'),
      ('rizza-islam', 'The Only Begotten Son'), ('aziza', 'Death Is Not Just A Word'), ('ray-comfort', 'Not As A Word Of Men'),
      ('jory-micah', 'Just As Also The Law Says'), ('curt-thomas', 'A Man Of War'), ('arik-greenberg', 'Grafted In Again'),
      ('hebrew-israelite', 'Children Of The Promise'), ('muslim-lantern', 'Today I Have Begotten You'), ('michael-shermer', 'I Make Peace And Create Evil'),
      ('damon-garcia', 'You Shall Not Favor The Poor'), ('jay-dyer', 'Queen Of The Heavens')]) + '.')
P('Whatever the subject, the answer to every error is the same Scripture, and the same gospel. See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

finish('in-passing', 'In Passing: The Fallen State on the Bible', 'In Passing',
       'Claims About The Bible Made In Passing On The Fallen State')
p = f'{common.ROOT}/claude/fallenstate/in-passing/index.html'
s = open(p, encoding='utf-8').read()
s = re.sub(r'Quotations of the episode are from Claude\\?\'s own transcription of <a href="[^"]+">its audio</a> \(the show publishes no transcript\), each linked to its moment in the audio\.',
           'Quotations of each episode are from Claude\'s own transcription of its audio (the show publishes no transcripts), each linked to its moment in the audio.', s)
open(p, 'w', encoding='utf-8').write(s)
