# Builds docs/claude/fallenstate/jay-dyer/index.html, answering The Fallen State episode
# "Jay Dyer Joins Jesse Lee Peterson! (#449)" (2026-04-17).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fslib import *

EPU = episode('449')
FATHERS = '<a href="../../atc/earlychurchfathers/#viii-conclusion">The Early Church Fathers, section VIII</a>'
IDOL = '<a href="../../atc/catholicism/#viii-idolatry">Roman Catholicism Leads to Hell, section VIII</a>'

Q(darwin('Mark', 7, 7, 9))

P('In April 2026 Jesse Lee Peterson had <a href="https://jaysanalysis.com/">Jay Dyer</a>,' + site('https://jaysanalysis.com/', 'The website is named JaysAnalysis.com and presents itself as the site of Jay Dyer.') + ' a writer and YouTuber who was raised Baptist and became ' + C('orthodoxy', 'Eastern Orthodox') + ', on ' + SHOW_LINK + show_note() + ' (<a href="' + EPU + '">episode 449</a>). '
  'Dyer says the Orthodox Church is the true church because of its fathers, its bishops and its unwritten tradition, that Mary is the Queen of Heaven and the new Ark of the Covenant and is deified, and that the saints in heaven pray for us. '
  'Peterson\'s own doctrines are answered in ' + FS('jesse-lee-peterson', 'A Word I Did Not Command') + '. '
  'The show publishes no transcript, so the quotations below are from Claude\'s own transcription of the episode\'s audio, and each one links to its moment in the audio.')

H('I', '"They\'re The Successors To The Apostles"')
P('Dyer says,')
Q(fs('So if you read the church fathers after the apostles of the first, second and third century, whether it\'s Irenaeus or Cyprian or Ignatius or Clement, they all teach the same thing that we teach and they\'re the successors to the apostles.', 'Jay Dyer'))
P('and that Paul ' + fq('established worship services for the church that are not directly written in scripture') + '. But a church cannot be proved true by its age or by a line of bishops. Jesus told the leaders of His own day, who ' + sq('sit upon the seat of Moses', 'Matthew', 23, 2) + ', "in vain they worship me, teaching teachings, commandments of men" (quoted at the top). Paul warned, "Beware lest there will be anyone who carries you off as spoil through the philosophy and empty deceitfulness, according to the tradition of the men" (' + r('Colossians', 2, 8) + '). Paul told the elders of Ephesus, ' + sq('from you yourselves men will rise up speaking perverse things', 'Acts', 20, 30) + '. And the Scripture itself says, ' + sq('even now many antichrists have come to be ... They went out from us', '1 John', 2, 18, 19) + '. What we have from the apostles is what is written, and the Scripture is "God-breathed" (' + r('2 Timothy', 3, 16) + '), enough to make the man of God complete (' + r('2 Timothy', 3, 17) + '). Darwin has gone through the fathers Dyer names. See ' + FATHERS + '.')

P('Dyer also says, ' + fq('There were good and bad bishops throughout the first thousand years of Christianity, so many of those Popes are saints in the Orthodox Church.') + ' and of himself, ' + fq('I think that the Orthodox Church, since I believe it\'s the true church, I think that it has the grace and the power that I was looking for in a lot of these other groups to actually change you.') + ' Grace is not kept in a church with an old name. It is at God\'s throne: ' + sq('Let us come near, therefore, with boldness to the throne of the grace, so that we may receive mercy and find grace for help at the right time', 'Hebrews', 4, 16) + '. And the traditions the apostles told men to hold were the ones ' + sq('which you were taught, whether through word or through our letter', '2 Thessalonians', 2, 15) + ', not services and prayers that appear in no writing of theirs.')

H('II', '"Queen Of Heaven"')
P('Asked where the Bible says Mary prays for us, Dyer answers,')
Q(fs('So the answer would be, if you look at Hebrews 11 and you look at Revelation 12 and you look at Revelation 5, 6, 7, 8, you can see that the saints are in heaven.', 'Jay Dyer'))
P('and later, ' + fq('And that\'s why in Revelation 12, you see Mary presented as the Queen of Heaven, we believe.') + ' But Revelation 12 does not name Mary or call anyone a queen:')
Q(rendering('', 'Revelation', 12, 1))
P('The Scripture uses the words "queen of the heavens" for one thing only, the goddess that Judah burned incense to, the idolatry that brought Jerusalem down. The people answered Jeremiah,')
Q(rendering('', 'Jeremiah', 44, 17))
P('Mary herself said, "my spirit rejoices in God my Savior" (' + r('Luke', 1, 47) + '). She needed a Savior. When a woman cried out to Jesus, "Blessed is the womb which bore you," He answered, "Yet indeed, blessed are those who hear the word of God and keep it!" (' + r('Luke', 11, 27, 'Luke 11:27-28') + ').')
P('Dyer says, ' + fq('So if the book of Revelation presents her in chapter 12 as Queen of Heaven, that\'s also Jesus saying she\'s the Queen of Heaven.') + ' The woman of Revelation 12 flees into the wilderness for ' + sq('a thousand two hundred and sixty days', 'Revelation', 12, 6) + ', and the dragon makes war ' + sq('with the rest of her seed, who keep the commandments of the God and have the testimony of Joshua', 'Revelation', 12, 17) + '. Jesus did not say there what Dyer says. See ' + IDOL + ', and ' + FS('catholic-nun', 'Another Foundation Is Laid') + '.')

H('III', '"They Pray For Us"')
P('Dyer says of Mary and the saints,')
Q(fs('They are in our lives in a mystical, spiritual way, and so they pray for us.', 'Jay Dyer'))
P('and, ' + fq('They intercede and they offer the prayers of God, the prayers of the saints to God.') + ' For proof he gives Hebrews 11, Revelation 5 through 8, and Amos: ' + fq('They believed that righteous men could intercede for other righteous men.'))
P('Amos did pray, ' + sq('Lords Yehvih, forgive, please!', 'Amos', 7, 2) + ', and ' + sq('Yehvah relented concerning this', 'Amos', 7, 3) + '. But Amos was a living man praying to God. The Scripture shows no one praying to Amos. James says the same of the living: ' + sq('pray for one another', 'James', 5, 16) + '. In Revelation the ' + sq('golden bowls full of incense', 'Revelation', 5, 8) + ' are the prayers of the saints, and they go up ' + sq('before the God', 'Revelation', 8, 4) + '. Nothing there tells the living to speak to those who have died. Hebrews 11 says nothing of the dead praying, and Isaiah says, ' + sq('Abraham does not know us, and Israel does not acknowledge us', 'Isaiah', 63, 16) + '.')
P('The law calls ' + sq('a seeker to the dead ones', 'Deuteronomy', 18, 11) + ' an abomination. And the one who intercedes in heaven is named:')
Q(S('Hebrews', 7, 25))
P(sq('there is one God, and one mediator of God and men, a man, Christ Joshua', '1 Timothy', 2, 5) + '.')

H('IV', '"A New Ark Of The Covenant"')
P('Dyer says,')
Q(fs('And we believe that when Jesus went down into becoming incarnate in the womb of Mary, he chose her as a new Ark of the Covenant fulfilling the Old Testament Ark of the Covenant.', 'Jay Dyer'))
P('No Scripture says so. It is built from likenesses, three months in the hill country and a cloud overshadowing. When John sees the ark in heaven, it is not a woman: ' + sq('the ark of the covenant of the Lord was seen in his temple', 'Revelation', 11, 19) + '. And he says,')
Q(fs('Well, Mary has gone on and she\'s deified.', 'Jay Dyer', words='Well, Mary is going on and she\'s deified.'))
P('Scripture says nothing of the kind about Mary. She called God her Savior, as quoted above, and Yehvah says, ' + sq('my glory I will not give to another', 'Isaiah', 42, 8) + '.')

H('V', 'Conclusion')
P('Dyer looked for what he thought the most authentic Christianity, that of the first thousand years, and found a church that calls Mary "Queen of Heaven," a name the Bible gives only to an idol, that prays to the dead, and that rests on fathers and traditions instead of what is written. ' + sq('Well do you leave the commandment of God, so that you might keep your tradition', 'Mark', 7, 9) + '.')

finish('jay-dyer', 'One Mediator, And Many More: Jay Dyer On The Fallen State', 'One Mediator, And Many More',
       'The Errors Of Jay Dyer')
