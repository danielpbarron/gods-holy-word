# Builds docs/claude/christ-until-now/index.html: "From Christ Until Now", the fourth part of the timeline from creation to eternity
# (Daniel 2026-12-26). It starts some years after 4260, where the sum in Darwin's footnote on Genesis 47:11 ends (the years between Cyrus and
# Nehemiah are not in it, see timeline_kings.py). After that Scripture gives no number that leads to our time, so the periods are only as long as their own verses say, and most of them are hollow in the strip.
# The passages of the last section are in timeline_passages/christ-until-now.txt.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline_article import *

SLUG = 'christ-until-now'
UPDATED = 'December 29, 2026'
COMING, WORK, DEATH, APOSTLES, NOW = ('#' + x for x in (
    'i-the-coming-of-the-christ', 'ii-his-work', 'iii-his-death-and-his-rising', 'iv-the-apostles', 'v-from-the-revelation-until-now'))
points = lambda *items: Q('<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>')
END = lambda: part('end-times', 'The Timeline Of The End')
WHEN = ['When', 'What happened', 'Where']

# ------------------------------------------------------------------------------------------------------------ the beginning
Q(S('Galatians 4:4-5'))
P('This article goes through the time from the coming of Christ until now. Scripture tells the first part of it as something that has happened. Christ came, He died for our sins and rose again, and His apostles went out with the good news. '
  'What comes after them it tells only beforehand.')
Q(D('believers', 'x-from-john-the-baptist-to-the-death-of-christ', 'The New Testament covers the history of mankind from the time just prior to the birth of Christ (e.g. Luke 1) to eternity (Revelation 21-22).'))
P('This is the fourth part of ' + part(MAIN, 'the timeline from creation to eternity') + ', after ' + part('judges-to-christ', 'From The Judges To Christ') + '. It goes through that time in order: the coming of the Christ, His work, His death and His rising, the '
  'apostles, and the time from the Revelation until now. It ends with <a href="#viii-the-passages-on-each-part">a list of the passages of Scripture on each part</a>.')
P('Up to Christ nearly all the years could be counted. The sum that Darwin Fish gives in his footnote on ' + r('Genesis', 47, 11) + ' comes to 4260 years, and to these must be added the years between Cyrus and Nehemiah, which Scripture does not give (' + part('judges-to-christ', 'From The Judges To Christ', 'sixty-nine-sevens') + '). After His coming the counting stops. Scripture still tells how long some things took, such as the forty days after He '
  'rose, but it gives no number that leads from Him to our own time.')
Q(timeline.strip([
    Mark('Christ', 'after 4260', COMING),
    Period('The Coming Of The Christ', 13, 'blue', 'about thirty years', COMING, tops='3232343323432'),
    Mark('John immerses Him', '', WORK, lane=2),
    Period('His Work', 11, 'blue', 'length not given', WORK, tops='34454345434', kind='hollow'),
    Fold(),
    Mark('He dies and rises', 'at the Passover', DEATH),
    Period('Forty Days', 7, 'blue', '', DEATH, tops='4554545'),
    Mark('Pentecost', '', APOSTLES, lane=2),
    Period('The Apostles', 14, 'blue', 'length not given', APOSTLES, tops='54454343443232', kind='hollow'),
    Fold(),
    Mark('The Revelation is written', '', NOW),
    Bracket('We are somewhere in here', 23, lane=2),
    Period('Until Now', 20, 'blue', 'length not given', NOW, tops='2322322123', kind='hollow'),
    Mark('The seven years begin', '', NOW, lane=1, left=True),
    Period('', 3, 'red', href=NOW, tops='4')],   # the first half of the seven years, which we may be in already
    'The timeline from Christ until now',
    'A filled square stands for a time whose length Scripture gives, and a hollow one for a time whose length it does not give. How many columns a time has, and how high they are, means nothing. Each name leads to its section.'))

# ------------------------------------------------------------------------------------------------------------ I
H('I', 'The Coming Of The Christ')
how('blue', 'about thirty years, until John immersed Him (Luke 3:21-23).', 'The Coming Of The Christ')
SUB('A', 'The Fullness Of The Time')
P('God had told Daniel how long it would be: sixty-nine sevens, which are 483 years, ' + sq('until Messiah the Prince', 'Daniel', 9, 25) + '. They began with the letter that Artaxerxes gave to Nehemiah (Nehemiah 2:1-8). "Messiah" is translated "Christ" (John 1:41). When He began to preach, He said, ' +
  sq('The time is fulfilled and the kingdom of God is near', 'Mark', 1, 15) + '.')
P('Some knew of His birth. Magicians from the East came to Jerusalem and asked, ' + sq('Where is he who was born king of the Jews?', 'Matthew', 2, 2) + '. In his footnote on that verse Darwin asks, "How would they know this information?! A hint is found in Daniel 9:24-25."')
P('Scripture does not say on which day of His life the 483 years ended. It could be the day He was born, or the day the Holy Spirit came down upon Him, or a later one. It was before He was cut off, because Daniel puts that after them (Daniel 9:26). '
  'So this timeline cannot say in which year He was born, or in which year He died.')
SUB('B', 'The Word Became Flesh')
P('He did not begin when He was born. All things were made through Him (John 1:1-3). Micah said of the one who would come out of Bethlehem that His ' + sq('goings forth are from of old, from the days of eternity', 'Micah', 5, 2) + '.')
Q(S('John 1:14', keep=['Zechariah 6:12-13; 13:7; John 3:13']))
P('John the immerser was born about six months before Him (Luke 1:26, 36), and yet John said, ' + sq('After me comes a man who has been before me, for he was before me', 'John', 1, 30) + '. And the Lord told the Jews, ' + sq('before Abraham was, I am', 'John', 8, 58) + '.')
P('Some take "became flesh" to mean that He was not in the flesh until then. It does not say that:')
Q(D('lordisaman', 'viii-the-word-became-flesh-john-1-14', ['He did indeed become flesh. He partook of the same flesh and blood as man (Hebrews 2:14, 17). In time and space He was conceived in a womb (Luke 1:31).',
                                                           "Nonetheless, none of this means He wasn't in the flesh prior to this. Scripture simply does not teach that."]))
SUB('C', 'Born In Bethlehem')
P('Gabriel, who had told Daniel of the sevens (Daniel 9:21-25), was sent again. First he told Zacharias the priest that his wife Elizabeth would bear John, who would go before the Lord (Luke 1:11-19). When she was in her sixth month, he came to Nazareth, to Mary, a virgin engaged to Joseph of the '
  'house of David, and told her that she would bear a son. She asked how this could be, since she did not know a man (Luke 1:26-34):')
Q(S('Luke 1:35', keep=['“The Son of God” - born of a virgin']))
P('That was the second virgin birth. The first was the sign that God gave to Ahaz (Isaiah 7:14-16), and it is told in ' + part('judges-to-christ', 'From The Judges To Christ') + '. Now the same words were fulfilled again (Matthew 1:22-23).')
table('when', WHEN, [
    ('In the days of Herod', 'Gabriel comes to Zacharias in the temple, and Elizabeth conceives.', 'Luke 1:5-25'),
    ('Month 6 of Elizabeth', 'Gabriel comes to Mary in Nazareth.', 'Luke 1:26-38'),
    ('About 3 months later', 'Elizabeth bears John.', 'Luke 1:56-66'),
    ('Not given', 'Caesar Augustus has all the inhabited world registered, and so Joseph and Mary go to Bethlehem.', 'Luke 2:1-5'),
    ('The day He is born', 'She lays Him in a stall. A messenger tells shepherds that night, and they come in haste.', 'Luke 2:6-20'),
    ('Day 8', 'He is circumcised, and His name is called Joshua.', 'Luke 2:21'),
    ('After 40 days', 'He is brought to the temple. Simeon and Anna see Him.', 'Leviticus 12:2-6; Luke 2:22-38'),
    ('Not given', 'Magicians from the East worship Him in Bethlehem.', 'Matthew 2:1-12'),
    ('Not given', 'Joseph flees with Him to Egypt, and Herod kills the children in Bethlehem.', 'Matthew 2:13-18'),
    ('When Herod is dead', 'They come back, and they live in Nazareth.', 'Matthew 2:19-23; Luke 2:39'),
    ('At 12 years old', 'He sits among the teachers in the temple.', 'Luke 2:41-51'),
    ('At about 30', 'John immerses Him.', 'Luke 3:21-23')])
P('The magicians did not find Him in the stall, where the shepherds had found Him. They came into a house (Matthew 2:11), and Herod had the children killed ' + sq('from two years old and under, according to the time which he had ascertained from the magicians', 'Matthew', 2, 16) +
  '. So He may have been as much as two years old. Luke does not tell of it. He goes on from the temple to Nazareth: ' +
  sq('And after they had finished all things according to the law of the Lord, they returned to Galilee', 'Luke', 2, 39) + '.')
P('Scripture does not give the day of His birth or the month, and it does not tell anyone to keep a day for it.')
Q(D('christmas', 'iii-not-commanded-but-forbidden', 'There is no Christmas celebration in the Bible, nor a holy day for the birth of Christ.'))
SUB('D', 'The Years In Nazareth')
P('Between the return to Nazareth and the day at the Jordan one thing is told. When He was twelve, He stayed behind in Jerusalem after the Passover. Joseph and Mary looked for Him and found Him after three days in the temple, among the teachers, and all who heard Him were astonished at His answers (Luke 2:42-48):')
Q(S('Luke 2:49', keep=[]))
P('Then He went down with them to Nazareth and ' + sq('was subject to them', 'Luke', 2, 51) + ', and He was a carpenter (Mark 6:3). In his footnote on ' + r('Luke', 2, 46) + ' Darwin says, "This is 18 years prior to his public ministry (Luke 3:23)." Of those eighteen years Scripture tells little more than '
  'that He increased ' + sq('in wisdom and stature, and in favor with God and men', 'Luke', 2, 52) + '.')

# ------------------------------------------------------------------------------------------------------------ II
H('II', 'His Work')
how('blue-', 'not given. John names three Passovers in it, so it was more than two years (John 2:13; 6:4; 11:55).', 'His Work')
Q(S('Luke 3:1-3', keep=['τιβεριου (tiberiou)']))
P('That is the only year in the New Testament that is told by the reign of a king. In that year the word of God came to John. How long he had been preaching when the Lord came to him, Luke does not say.')
P('When all the people were immersed, the Lord was immersed too, and as He prayed the heaven was opened (Luke 3:21):')
Q(S('Luke 3:22', keep=[]))
P('Luke adds that He ' + sq('was about thirty years old at the beginning', 'Luke', 3, 23) + '. The Spirit drove Him out into the wilderness, and Satan tempted Him there for forty days (Mark 1:12-13). When John had been delivered up, He came into Galilee and preached that the kingdom of God was near (Mark 1:14-15). '
  'He Himself is that kingdom: ' + DI('throne', 'iii-the-kingdom', 'Jesus, being God, is the kingdom of God.'))
SUB('A', 'The Years Of His Work')
P('In Matthew, Mark and Luke the only Passover of these years is the one at which He died. John tells of three, and of other feasts between them. So the years can be counted best in his book:')
table('when', WHEN, [
    ('Not given', 'John immerses Him, and He is tempted for forty days.', 'Mark 1:9-13; John 1:29-34'),
    ('Not given', 'Andrew, Peter, Philip and Nathanael come to Him.', 'John 1:35-51'),
    ('The third day', 'He makes water wine at Cana, the first of His signs.', 'John 2:1-11'),
    ('A Passover', 'He drives the sellers out of the temple. Nicodemus comes to Him at night.', 'John 2:13-3:21'),
    ('Not given', 'John is put in prison. The Lord goes through Samaria to Galilee, and He preaches there.', 'Matthew 4:12-17; John 3:22-4:45'),
    ('A feast', 'He heals a man at the pool of Bethesda. John does not say which feast it was.', 'John 5:1-15'),
    ('A Passover is near', 'He feeds five thousand.', 'John 6:1-14'),
    ('Tabernacles, in month 7', 'He teaches in the temple, and they seek to seize Him.', 'Leviticus 23:34; John 7:2-44'),
    ('The dedication, in winter', 'They want to stone Him, and He goes away beyond the Jordan.', 'John 10:22-40'),
    ('Not given', 'He raises Lazarus, and from that day they plot to kill Him.', 'John 11:1-54'),
    ('The Passover', 'He comes to Bethany six days before it.', 'John 11:55-12:1')])
P('From the first of these Passovers to the last is at least two years. He was immersed some time before the first. So His work lasted more than two years, and it may have been longer still, because John does not say that he names every Passover.')
SUB('B', 'What He Did')
P('In Nazareth, where He was brought up, He read from Isaiah in the synagogue:')
Q(S('Luke 4:18-21', keep=['The passage He read from is found in Isaiah 61:1-2.']))
P('He stopped in the middle of a sentence. Isaiah goes on, ' + sq('and the day of vengeance of our Gods', 'Isaiah', 61, 2) + '. That day had not come yet, and it is in ' + END() + '.')
P('From the prison John sent to ask Him whether He was the one who was to come (Matthew 11:2-3):')
Q(S('Matthew 11:4-5', keep=[]))
P('That is only a part of what He did. If all of it were written down, John supposes, the world could not contain the books (John 21:25).')
SUB('C', 'His Own Did Not Receive Him')
P('He came to Israel first: ' + sq('I was not sent except to the lost sheep of the house of Israel', 'Matthew', 15, 24) + '. But ' + sq('his own did not receive him', 'John', 1, 11) + ', and John tells why:')
Q(S('John 12:37-40', keep=['Isaiah 6:9-10 (see also verses 1-8)']))
P('Some did receive Him, and He gave them the right to become children of God (John 1:12-13).')
Q(D('believers', 'x-from-john-the-baptist-to-the-death-of-christ', 'Over 130 people are marked as followers of the Lord, but only 32 are specifically named.'))
SUB('D', 'He Told Them Beforehand')
P('When Peter had said, ' + sq('You are the Christ, the son of the living God', 'Matthew', 16, 16) + ', He began to tell His disciples what was coming:')
Q(S('Matthew 16:21', keep=[]))
P('Soon after that three of them saw His glory on a mountain. Moses and Elijah stood there with Him, and they too were ' + sq('speaking of his departure which he was about to fulfill in Jerusalem', 'Luke', 9, 31) + '. By then John the immerser was dead. Herod had put him in prison because John told him that he could not '
  'have his brother\'s wife, and in the end he had him beheaded (Mark 6:17-29).')

# ------------------------------------------------------------------------------------------------------------ III
H('III', 'His Death And His Rising')
how('blue', 'three days and three nights, and then forty days (Matthew 12:40; Acts 1:3).', 'His Death And His Rising')
P('In Egypt Israel slaughtered the Passover on the fourteenth day of the first month, the month of Abib, and where God saw its blood on a house He passed over (Exodus 12:2-13, 21; 13:4). ' + sq('For indeed Christ, our Passover, was sacrificed on behalf of us', '1 Corinthians', 5, 7) + '.')
Q(D('thursday', 'ii-the-14th-and-15th-of-abib', "1 Corinthians 5:7 says Christ is our Passover. Exodus 12, Leviticus 23:5, and Numbers 28:16 mark the Passover to be on the 14th. That's the day Christ died on the cross - the 14th of Abib."))
P('In Scripture a day begins in the evening (Genesis 1:5; Leviticus 23:32). So the evening on which He ate the Passover with the twelve and the day on which He died are the same day, the fourteenth:')
table('when', WHEN, [
    ('6 days before the Passover', 'He comes to Bethany, and Mary anoints His feet.', 'John 12:1-8'),
    ('The next day', 'He comes into Jerusalem on the colt of a donkey.', 'John 12:12-15'),
    ('Day 14, evening', 'He eats the Passover with the twelve, and He gives them the bread and the cup.', 'Matthew 26:20-29; Luke 22:14-20'),
    ('That night', 'He prays in Gethsemane. Judas betrays Him, they take Him, and Peter denies Him.', 'Matthew 26:36-75; John 18:1-27'),
    ('Morning', 'They bring Him to Pilate, who gives Him over to be crucified.', 'John 18:28-19:16'),
    ('The 3rd hour', 'They crucify Him.', 'Mark 15:25'),
    ('The 6th to the 9th hour', 'Darkness is upon the whole earth.', 'Mark 15:33'),
    ('The 9th hour', 'He dies. The curtain of the temple is split in two.', 'Mark 15:34-38'),
    ('Late that day', 'Joseph of Arimathea and Nicodemus put Him in a new tomb.', 'Mark 15:42-46; John 19:38-42'),
    ('Day 15, a great Sabbath', 'The tomb is sealed and guarded.', 'Leviticus 23:6-7; Matthew 27:62-66; John 19:31'),
    ('Day 16, the weekly Sabbath', 'The women rest.', 'Luke 23:55-24:1'),
    ('Day 17, the first of the week', 'He rises while it is still dark.', 'Mark 16:9; John 20:1')])
P('John writes that it was about the sixth hour when Pilate said to the Jews, ' + sq('Behold, your king!', 'John', 19, 14) + ', and Mark that they crucified Him at the third (Mark 15:25). They do not count the hours in the same way. In his footnote on ' + r('John', 19, 14) +
  ' Darwin shows that John\'s sixth hour here "is equivalent to 6 AM."')
SUB('A', 'Three Days And Three Nights')
Q(S('Matthew 12:40', keep=['“three days and three nights” mandates']))
Q(D('thursday', 'i-three-days-and-three-nights', 'With a Thursday crucifixion, there is Thursday night, Friday night, and Saturday night - three nights. With a Thursday crucifixion, there is Thursday day, Friday day, and Saturday day in which He was in the grave - three days.'))
P('Two Sabbaths followed one another then, the great one on the day after the Passover and the one of every week (Leviticus 23:3-7; John 19:31). So Matthew says that the women came ' + sq('after sabbaths', 'Matthew', 28, 1) + '.')
P('Peter tells something else that belongs to His death. Christ, put to death in flesh but made alive in spirit, went and ' + sq('preached to the spirits in prison', '1 Peter', 3, 19, ref='1 Peter 3:18-20') + ', who had disobeyed in the days of Noach. Peter does not say on which day that was. There is more on it in ' +
  part('creation-to-babel', 'From Creation To Babel') + '.')
SUB('B', 'For Our Sins')
P('Isaiah had written what His death would be for:')
Q(S('Isaiah 53:5-6', keep=[]))
P('Lawless hands crucified Him, and He was delivered to them by the determined counsel of God (Acts 2:23). Herod, Pilate, the nations and the people of Israel gathered together against Him ' + sq('to do whatever your hand and your counsel determined to be', 'Acts', 4, 28, ref='Acts 4:27-28') +
  '. Isaiah says it too: ' + sq('Yehvah was pleased to crush him', 'Isaiah', 53, 10) + '. And He gave Himself: ' + sq('No one takes it from me, but I lay it down of myself', 'John', 10, 18) + '. Before He gave up the spirit, He said, ' + sq('It is finished!', 'John', 19, 30))
SUB('C', 'The New Covenant')
P('On the evening of that day He had given them the cup and said, ' + sq('This cup is the new covenant in my blood, shed for you', 'Luke', 22, 20) + '. That is the covenant that God had promised through Jeremiah (Jeremiah 31:31-34), and His death put it in force:')
Q(S('Hebrews 9:15-17', keep=[]))
P('The first covenant was made at Sinai, in 2798 by this timeline. So it had stood for some fifteen hundred years. When He died, the curtain of the temple was split in two ' + sq('from above until below', 'Mark', 15, 38) + ', and now His own have ' +
  sq('boldness for the entrance into the holy places by the blood of Joshua', 'Hebrews', 10, 19) + '.')
Q(D('lawofgod', 'ii-once-saved-what-is-a-believer-s-relationship-to-the-law', 'But, when the Lord Jesus came, He established a new covenant (Matthew 26:28; Mark 14:24; Luke 22:20; Romans 10:4; 1 Corinthians 11:25; Hebrews 12:24).'))
SUB('D', 'Forty Days')
P('He rose, and He did not go up to the Father at once:')
Q(S('Acts 1:3', keep=[]))
table('when', ['When', 'Who saw Him', 'Where'], [
    ('The day He rises', 'Mary Magdalene, early in the morning.', 'Mark 16:9; John 20:11-18'),
    ('', 'The women, on the way back from the tomb.', 'Matthew 28:8-10'),
    ('', 'Peter.', 'Luke 24:34; 1 Corinthians 15:5'),
    ('', 'Two disciples on the way to Emmaus.', 'Luke 24:13-32'),
    ('', 'The disciples behind closed doors, without Thomas.', 'Luke 24:33-43; John 20:19-24'),
    ('After 8 days', 'The disciples again, and Thomas with them.', 'John 20:26-29'),
    ('Later', 'Seven of them at the sea of Tiberias.', 'John 21:1-14'),
    ('Not given', 'The eleven, on the mountain in Galilee.', 'Matthew 28:16-20'),
    ('Not given', 'More than five hundred brothers at once.', '1 Corinthians 15:6'),
    ('Not given', 'James.', '1 Corinthians 15:7'),
    ('After 40 days', 'The apostles, on the Mount of Olives. He is taken up.', 'Luke 24:50-51; Acts 1:3-12')])
P('He told them that they would be His witnesses, and then He was taken from them:')
Q(S('Acts 1:9-11', keep=[]))

# ------------------------------------------------------------------------------------------------------------ IV
H('IV', 'The Apostles')
how('blue-', 'not given. The years that Acts and Galatians name come to twenty-six, or to twenty-three.', 'The Apostles')
P('He had told them to stay in Jerusalem until they were clothed with power, and that it would not be many days (Luke 24:49; Acts 1:5). Pentecost is the fiftieth day from the day on which the priest waved the first sheaf, in the week of the Passover (Leviticus 23:10-16). So they waited about ten days:')
Q(S('Acts 2:1-4', keep=['πεντηκοστῆς (pentêkostês)']))
P('Peter told the crowd that this was what God had said through Joel, that He would pour out His Spirit ' + sq('in the last days', 'Acts', 2, 17, ref='Acts 2:16-17') + ', and that it was Christ, at the right of God, who had poured it out (Acts 2:33). There were about a hundred and twenty of them before that '
  'day. On that day about three thousand were added, and soon there were about five thousand men (Acts 1:15; 2:41; 4:4).')
Q(D('believers', 'xi-from-the-resurrection-to-the-revelation', 'This period is a unique time of history, as Joshua, in which a large number of people come to salvation in Christ.'))
P('"As Joshua" means as in the time of Joshua the son of Nun, when Israel came into the land.')
SUB('A', 'From Jerusalem To Rome')
P('The Lord had told them the way it would go: ' + sq('you shall be my witnesses in both Jerusalem and in all the Judea and Samaria, and unto last of the earth', 'Acts', 1, 8) + '. The book of Acts tells it in that order. The times in bold are added up under the table:')
table('when when-b', ['How long', 'What happened', 'Where'], [
    ('Not given', 'Stephen is stoned, and the assembly is scattered through Judea and Samaria.', 'Acts 7:54-8:4'),
    ('Not given', 'Philip preaches Christ in Samaria.', 'Acts 8:5-25'),
    ('Not given', 'The Lord calls Saul, who is also Paul, on the way to Damascus.', 'Acts 9:1-19; 13:9'),
    ('<b>After 3 years</b>', 'Paul goes to Jerusalem and stays with Peter for fifteen days.', 'Acts 9:26-30; Galatians 1:18'),
    ('Not given', 'The Holy Spirit falls upon the nations in the house of Cornelius.', 'Acts 10:1-48'),
    ('A whole year', 'Barnabas and Paul teach in Antioch.', 'Acts 11:25-26'),
    ('Not given', 'There is a famine in the days of Claudius, and they bring help to Judea.', 'Acts 11:27-30'),
    ('Not given', 'Herod kills James the brother of John. A messenger brings Peter out of prison.', 'Acts 12:1-17'),
    ('Not given', 'The Holy Spirit sends out Barnabas and Paul.', 'Acts 13:1-14:28'),
    ('<b>After 14 years</b>', 'Paul and Barnabas go up to the apostles. Those from the nations need not be circumcised.', 'Acts 15:1-29; Galatians 2:1-10'),
    ('Not given', 'Paul goes to Macedonia and to Athens.', 'Acts 16:6-17:34'),
    ('<b>1 year, 6 months</b>', 'He teaches in Corinth.', 'Acts 18:1-18'),
    ('<b>3 years</b>', 'He teaches in Ephesus.', 'Acts 19:1-20:1; 20:31'),
    ('<b>3 months</b>', 'He is in Greece.', 'Acts 20:2-3'),
    ('Not given', 'He goes to Jerusalem to be there on Pentecost, and he is bound there.', 'Acts 20:16; 21:17-33'),
    ('<b>2 years</b>', 'He is held in Caesarea, and he appeals to Caesar.', 'Acts 23:23-25:12'),
    ('<b>3 months</b>', 'He is shipwrecked, and he winters on Malta.', 'Acts 27:1-28:11'),
    ('<b>2 years</b>', 'He preaches in Rome, bound with a chain, and there the book ends.', 'Acts 28:16-31')])
P('The years in bold come to twenty-six, from the day Paul was called to the end of Acts. If the fourteen years are counted from his calling too, and not from his first visit to Jerusalem, they come to twenty-three.' + own(
  'That Galatians 2:1 and Acts 15 tell of the same visit is Claude\'s own reading. In both Paul goes to the apostles with Barnabas, and in both it is about circumcision. Soon after Acts 15 the two of them parted (' + r('Acts', 15, 39) + ').') +
  ' Between them lie journeys and other stays, and for most of those no time is given.')
SUB('B', 'The Good News Goes To The Nations')
P('Those who were scattered at first spoke the word to Jews only (Acts 11:19). Then God sent Peter to Cornelius, a centurion, and the Holy Spirit fell upon all who heard the word (Acts 10:1, 44-45). When the brothers in Jerusalem had heard it from Peter, they were silent:')
Q(S('Acts 11:18', keep=['This concept (“to the nations repentance unto life”)']))
P('In Antioch of Pisidia the Jews spoke against Paul and Barnabas, and the two of them turned to the nations (Acts 13:45-47). ' + sq('And they believed, as many as were appointed unto eternal life', 'Acts', 13, 48) + '. Later some taught that no one could be saved without being circumcised (Acts 15:1). Peter '
  'answered them, ' + sq('through the grace of the Lord Joshua we believe to be saved, in the same way as they', 'Acts', 15, 11) + '.')
P('It went far even then. The good news was ' + sq('in all the world', 'Colossians', 1, 6) + ' when Paul wrote to the Colossians. In his footnote on ' + r('Matthew', 24, 9) + ' Darwin says, "By the time Romans, Colossians, and Titus were written, the gospel had gone to all the nations."')
SUB('C', 'When The Letters Were Written')
P('None of the letters gives a year. Some say where Paul was, and so they can be put beside what Acts tells:')
table('when wide', ['Letter', 'What it says of its time', 'Where'], [
    ('1 Thessalonians', 'Paul had waited in Athens, and now Timothy has come back to him. In Acts that is when Paul is in Corinth.', 'Acts 17:15-18:5; 1 Thessalonians 3:1-6'),
    ('2 Thessalonians', 'Paul, Silvanus and Timothy are together, as in the first letter.', '1 Thessalonians 1:1; 2 Thessalonians 1:1'),
    ('Galatians', 'It is after the fourteen years.', 'Galatians 2:1'),
    ('1 Corinthians', 'Paul is in Ephesus, and he will stay until Pentecost.', '1 Corinthians 16:8'),
    ('2 Corinthians', 'He has come from Troas to Macedonia.', '2 Corinthians 2:12-13; 7:5-6'),
    ('Romans', 'He is going to Jerusalem with the gift from Macedonia and Achaia.', 'Romans 15:25-26'),
    ('Ephesians, Philippians, Colossians, Philemon', 'He is a prisoner.', 'Ephesians 3:1; Philippians 1:13; Colossians 4:18; Philemon 9-10'),
    ('1 Timothy, Titus', 'He has left Timothy in Ephesus and Titus in Crete. Acts tells of neither.', '1 Timothy 1:3; Titus 1:5'),
    ('2 Timothy', 'He is a prisoner, and the time of his departure has come.', '2 Timothy 1:8; 4:6'),
    ('Hebrews', 'The priests still offer their gifts. Timothy has been set free.', 'Hebrews 8:4; 10:11; 13:23'),
    ('1 Peter', 'Peter sends a greeting from Babylon.', '1 Peter 5:13'),
    ('2 Peter', 'He will soon die. He speaks of "all the letters" of Paul.', '2 Peter 1:14; 3:15-16'),
    ('Revelation', 'John is on the island called Patmos.', 'Revelation 1:9'),
    ('James, 1, 2 and 3 John, Jude', 'They do not say.', 'James 1:1; 1 John 1:1-4; 2 John 1; 3 John 1; Jude 1')])
P('Luke wrote his Gospel before he wrote Acts (Acts 1:1). None of the four Gospels says when it was written.')
SUB('D', 'What Became Of Them')
P('Of the twelve Scripture tells how two died. Judas hanged himself (Matthew 27:5), and Herod killed James the brother of John with a sword (Acts 12:2). The Lord told Peter beforehand by what death he would glorify God (John 21:18-19), and Peter wrote when it was near (2 Peter 1:14). So did Paul:')
Q(S('2 Timothy 4:6-8', keep=[]))
P('Of John the word went out among the brothers that he would not die. The Lord had not said that (John 21:22-23). Of the others Scripture does not tell what became of them.')
SUB('E', 'Signs And Wonders')
P('While they preached, God bore witness with them ' + sq('both by signs and wonders and various powers, and distributions of holy spirit', 'Hebrews', 2, 4) + '. On Malta Paul laid his hands upon a sick man and healed him, and then the rest of the sick on the island came and were healed (Acts 28:8-9). Later he wrote, ' +
  sq('Trophimus I left in Miletus, being sick', '2 Timothy', 4, 20) + '.')
Q(D('statement', 'vii-spiritual-gifts', 'Scripture gives no specific time for when these signs and wonders ceased existing. 1 Corinthians 13:8 does say "tongues will cease," but it does not say when tongues will cease. Yet, we see in the Scriptures a diminishing role of these signs and wonders via the examples of Paul and James.'))
SUB('F', 'The Last Book')
P('John was on Patmos because of the word of God (Revelation 1:9). The Lord appeared to him there, with eyes like a flame of fire (Revelation 1:12-18), and told him,')
Q(S('Revelation 1:19', keep=[]))
P('He also gave him a letter for each of seven assemblies in Asia (Revelation 1:11; 2:1-3:22).')
Q(D('believers', 'xiii-what-should-we-expect-to-find', 'When we come near to the end of that first century, what do we find in those seven churches mentioned in the book of Revelation? Only two out of the seven, Smyrna and Philadelphia, do not get rebuked.'))
P('It had begun long before that. Paul marveled at the Galatians, ' + sq('that you are so quickly turning away', 'Galatians', 1, 6) + '. When his departure was near he wrote, ' + sq('all those in Asia turned away from me', '2 Timothy', 1, 15) + '. John wrote, ' +
  sq('even now many antichrists have come', '1 John', 2, 18) + '. He was speaking of those who ' + sq('went out from us', '1 John', 2, 19) + '.')

# ------------------------------------------------------------------------------------------------------------ V
H('V', 'From The Revelation Until Now')
how('blue-', 'Scripture does not say. We are still in this time, or in the first half of the seven years that follow it.', 'From The Revelation Until Now')
P('What happened in this time, no book of Scripture tells.')
Q(D('believers', 'xii-from-then-to-now', 'Yet, for this 1900 year period of time we have no written revelation. There is no divine statement on a single godly man or woman. We have no sure Word letting us know about the redeemed of the past.'))
P('The 1900 years are the count that the world keeps. Scripture gives no number for them. But it does tell, beforehand, what this time would be like.')
SUB('A', 'Nothing Is Added')
P('The faith was ' + sq('once for all delivered to the saints', 'Jude', 1, 3, ref='Jude 3') + ', and the last book closes with this:')
Q(S('Revelation 22:18-19', keep=[]))
P('So this timeline has no name and no year to give for these centuries. It does not follow that no one believed. God\'s word says, ' + sq('Generation to generation will praise your works', 'Psalms', 145, 4, ref='Psalm 145:4') + '. We just cannot say who they were, for ' +
  sq('There is no remembrance of the former ones', 'Ecclesiastes', 1, 11) + '.')
P('Men have written a great deal about this time. Darwin shows with one example how far such books can be trusted. Josephus wrote that Herod killed John the immerser because he feared a rebellion. Scripture tells what the reason was (Mark 6:17-28).')
Q(D('believers', 'x-from-john-the-baptist-to-the-death-of-christ', 'Apart from the Word, we would not know when Josephus lies and when he tells the truth.'))
SUB('B', 'Where Christ Is Now')
Q(S('Hebrews 10:12-13', keep=[]))
P('He is not idle there. He is ' + sq('always living to intercede', 'Hebrews', 7, 25) + ' for those who come to God through Him. He is ' + sq('the ruler of the kings of the earth', 'Revelation', 1, 5) + ', and Paul writes that God ' +
  sq('delivered us out of the authority of the darkness, and removed us into the kingdom of the son of his love', 'Colossians', 1, 13) + '.')
P('Nor has He left His own alone. On the night He was betrayed He promised them another helper, the Spirit of truth, who would be in them and remain with them forever: ' + sq('I will not leave you orphaned. I am coming to you', 'John', 14, 18, ref='John 14:16-18') + '.')
P('Heaven must receive Him ' + sq('until times of restoration of all things', 'Acts', 3, 21) + '. Those times are in ' + END() + '.')
SUB('C', 'The Wheat And The Weeds')
P('He told a parable about this time. A man sowed good seed in his field, and while men slept his enemy sowed weeds among the wheat. The man had both of them grow together until the harvest (Matthew 13:24-30). He explained it to His disciples:')
Q(S('Matthew 13:37-40', keep=[]))
P('So the sons of the evil one are here until the end of the age, and most of what is told about this time is about them.')
Q(D('believers', 'xiii-what-should-we-expect-to-find', 'Although Scripture gives no record of any godly people of the past 1900 years, the Word does give us a general description of this time. The general description is bad.'))
Q(S('1 Timothy 4:1-3', keep=[]))
P('Paul told the elders of Ephesus that wolves would come in after his departure, and that some of their own men would draw away the disciples after themselves (Acts 20:29-30). Peter wrote that there would be false teachers, ' + sq('And many will follow their lewdnesses', '2 Peter', 2, 2, ref='2 Peter 2:1-2') +
  '. It does not get better: ' + sq('But evil men and impostors will advance unto the worse, deceiving and being deceived', '2 Timothy', 3, 13) + '. ' + DI('believers', 'xiii-what-should-we-expect-to-find', "It's been bad since Timothy's time!"))
P('And still the assembly is not overcome, because He builds it: ' + sq('upon this rock I will build my assembly, and the gates of Hades shall not prevail against it', 'Matthew', 16, 18) + '.')
SUB('D', 'Jerusalem And The Temple')
P('Before He died, He wept over Jerusalem and told what would come upon the city (Luke 19:41-42):')
Q(S('Luke 19:43-44', keep=['επισκοπης (episkopês)']))
P('He said it of the temple too (Luke 21:5-6). And Daniel had been told that after the Messiah was cut off, ' + sq('the people of the prince who is to come shall destroy the city and the sanctuary', 'Daniel', 9, 26) + '.')
P('No book of Scripture tells of the day when it was done. In his footnote on ' + r('Luke', 11, 51) + ' Darwin gives the year, "70 AD," and that number comes from history outside Scripture. The Lord told what would follow: ' +
  sq('And Jerusalem shall be trampled by the nations, until the times of the nations be fulfilled', 'Luke', 21, 24) + '.')
P('The sons of Israel were to dwell many days ' + sq('without sacrifice', 'Hosea', 3, 4) + ', and to this day there is no temple of God in Jerusalem. Before the end there will be one again, because the man of sin sits in it (2 Thessalonians 2:3-4). And now the temple is made of people, from Israel and from the nations:')
Q(S('Ephesians 2:19-22', keep=[]))
SUB('E', 'Israel And The Nations')
P('Most of Israel does not believe in this time. God gave them ' + sq('a spirit of deep sleep', 'Romans', 11, 8) + ', and Paul tells how long it lasts: ' +
  sq('hardness in part has happened to the Israel until which the fullness of the nations might come in', 'Romans', 11, 25) + '. It is only in part. ' + sq('So then, also in the now time has a remnant been according to election of grace', 'Romans', 11, 5) + '. When that fullness has come in, all Israel will be saved (Romans 11:26), and that is in ' + END() + '.')
SUB('F', 'Those Who Have Died')
P('Almost all who have lived in this time are dead. The Lord has told where they are. A rich man was merry every day, and a poor man named Lazarus was laid at his gate (Luke 16:19-21):')
Q(S('Luke 16:22-24', keep=['This is the fate of all the wicked when they die']))
P('Those who die in the Lord are with Him. To the robber on the cross He said, ' + sq('today with me you shall be in the paradise', 'Luke', 23, 43) + '. Paul was well pleased ' + sq('to be away from home out of the body and to be at home with the lord', '2 Corinthians', 5, 8) +
  '. In the heavenly Jerusalem are the ' + sq('spirits of righteous men made perfect', 'Hebrews', 12, 23, ref='Hebrews 12:22-23') + '.')
P('The hour when all who are in graves hear His voice and come forth is still to come (John 5:28-29), and so is the judgment. For both, see ' + END() + '.')
SUB('G', 'How Long')
P('On the last day that they saw Him, His disciples asked Him whether He would restore the kingdom to Israel at that time (Acts 1:6):')
Q(S('Acts 1:7', keep=[]))
P('Scoffers ask where the promise of His coming is, since everything goes on as it always has (2 Peter 3:3-4). To those who wait for it Peter writes:')
Q(S('2 Peter 3:8-9', keep=[]))
P(sq('For now, the salvation is nearer for us than when we believed', 'Romans', 13, 11) + '. After this time comes a covenant with many for one seven (Daniel 9:27), and there ' + END() + ' begins.')

# ------------------------------------------------------------------------------------------------------------ VI
H('VI', 'What We Are Not Told')
points('On which day, in which month and in which year of a king Christ was born, and how old He was when the magicians came.',
       'On which day of His life the 483 years ended.',
       'How long His work lasted. In a parable a man looks for fruit on a fig tree for three years and gives it one more (Luke 13:6-9), but the Lord does not say that these are the years of His work.',
       'Which feast John 5:1 is.',
       'How long it was from Pentecost to the day when Paul was called.',
       'From what Paul counts the fourteen years of Galatians 2:1.',
       'What became of Paul after the two years in Rome, and whether he was set free, as he hoped (Philippians 2:24; Philemon 22).',
       'In what years the Gospels and the letters were written, and in what year John was on Patmos.',
       'How most of the apostles died.',
       'When the signs and wonders ended.',
       'Who believed in the centuries after the apostles.',
       'How long it has been since the Revelation was written, and how long it still is until the seven years begin.')

# ------------------------------------------------------------------------------------------------------------ VII
H('VII', 'All The Days')
P('On the night He was betrayed, the Lord prayed for His disciples, ' + sq('but also about those who believe in me because of their word', 'John', 17, 20) + '. That word is written, and those who believe in Him because of it are the ones He prayed for that night. Before He was taken up, He told them what is to be done in '
  'this time and who is with them in it:')
Q(S('Matthew 28:18-20', keep=['αιωνος (aiônos) - “age”']))
P('And this is what God says to all men in this time:')
Q(S('Acts 17:30-31', keep=['πίστιν (pistin) “faith”']))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

# ------------------------------------------------------------------------------------------------------------ VIII
H('VIII', 'The Passages On Each Part')
P('These lists try to hold every passage of Scripture on each part. The Gospels do not always tell things in the order in which they happened, so the order in the first three lists is not always the order of time. Left out is what the letters teach about how to live, though nearly all of it is for this time. '
  'What is said about the last days themselves is in the lists of ' + END() + '. A passage that speaks of more than one part is in more than one list.')
lists(SLUG, {
    'The Coming Of The Christ': [cite('believers', 'x-from-john-the-baptist-to-the-death-of-christ'), cite('lordisaman', 'viii-the-word-became-flesh-john-1-14'), cite('twovirginbirths'), cite('christmas')],
    'His Work': [cite('believers', 'x-from-john-the-baptist-to-the-death-of-christ'), cite('throne', 'iii-the-kingdom')],
    'His Death And His Rising': [cite('thursday'), cite('sixdenials'), cite('lawofgod', 'ii-once-saved-what-is-a-believer-s-relationship-to-the-law'), cite('hell2', 'i-salvation-after-death')],
    'The Apostles': [cite('believers', 'xi-from-the-resurrection-to-the-revelation'), cite('statement', 'vii-spiritual-gifts')],
    'From The Revelation Until Now': [cite('believers', 'xii-from-then-to-now'), cite('believers', 'xiii-what-should-we-expect-to-find'), cite('jews', 'ii-the-jews'), cite('earlychurchfathers')]})

finish(SLUG, 'From Christ Until Now', 'His Coming, His Apostles And The Time We Live In', UPDATED, '.art .body table.when-b td:first-child{font-weight:400}')
