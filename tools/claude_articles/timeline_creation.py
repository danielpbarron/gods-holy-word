# Builds docs/claude/creation-to-babel/index.html: "From Creation To Babel", the first part of the timeline from creation to eternity
# (Daniel 2026-12-26). The years are Darwin's own, from the footnotes of his translation (Genesis 1:1; 5; 7:11-8:14; 9:29; 11).
# The passages of the last section are in timeline_passages/creation-to-babel.txt.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline_article import *

SLUG = 'creation-to-babel'
UPDATED = 'December 29, 2026'
BEFORE, DAYS, ADAM, NOACH, FLOOD, BABEL, ABRAM = ('#' + x for x in (
    'i-before-the-beginning', 'ii-the-six-days-and-the-seventh', 'iii-adam-and-his-woman-and-the-first-sin', 'iv-from-adam-to-noach', 'v-the-flood', 'vi-from-the-flood-to-babel', 'vii-from-babel-to-abram'))
points = lambda *items: Q('<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>')

# ------------------------------------------------------------------------------------------------------------ the beginning
Q(S('Acts 17:24-27', keep=['ἑνὸς αἵματος (henos haimatos)']))
P('God made the world, and He determined its times. Scripture tells the first two thousand years of it in eleven chapters, and it counts the years as it goes. From Adam to Abram it says how old each father was when his son was born, and so the '
  'years can be added up.')
P('This article is the first part of ' + part(MAIN, 'the timeline from creation to eternity') + '. It goes through that time in order: the eternity before it, the six days, the first sin, the ten generations to Noach, the flood, Babel, and the generations to Abram. It ends with '
  '<a href="#x-the-passages-on-each-part">a list of the passages of Scripture on each part</a>.')
P('The years are counted from creation, and they are Darwin Fish\'s, from the footnotes of his translation.' + own(
  'Darwin gives most years three ways there: SC, since creation; AF, after the flood; and BCL, lunar years before Christ. By that count God created the heavens and the earth in 4260 BCL. The sum in his articles (' + cite('blog4', None, 'When one calculates the 1656 years of genealogies up to the flood') + ', for one) is about 130 years shorter, because it adds up the Hebrew text of Genesis 11, without the 130 years of Cainan (' + r('Luke', 3, 36) + '). '
  + part(MAIN, 'The main page', 'vi-how-the-years-are-counted') + ' tells how the number is reached, and which years are not in it.')
  + ' As he writes, ' + DI('blog4', None, 'Scripture years are lunar') + '.')
Q(timeline.strip([
    Period('Eternity', 6, 'aqua', 'no beginning', BEFORE, tops='54', ever=True),
    Mark('In the beginning'),
    Period('The Seven Days', 7, 'green', href=DAYS, tops='3'),
    Mark('The first sin', 'before the year 130', ADAM),
    Period('From Adam To Noach', 15, 'violet', '1656 years', NOACH, tops='34344334'),
    Fold(),
    Period('From Adam To Noach', 18, 'violet', '1656 years', NOACH, tops='43443343'),
    Mark('Hanoch taken', 'year 987', NOACH, off=-13, lane=2),
    Mark('The flood', 'year 1656', FLOOD, left=True),
    Period('', 1, 'navy', tops='6', kind='flood'),
    Period('To Babel', 5, 'orange', '231 years', BABEL, tops='34'),
    Mark('Babel', 'about 1887', BABEL, lane=2, left=True),
    Period('To Abram', 4, 'orange', '191 years', ABRAM, tops='43'),
    Mark('Abram', 'year 2078', ABRAM, left=True)],
    'The timeline from creation to Babel and Abram',
    'Eternity goes on past the edge. Each of the seven green columns is a day, and after them a column is about fifty years. How high the columns are means nothing. Each name leads to its section.'))

# ------------------------------------------------------------------------------------------------------------ I
H('I', 'Before The Beginning')
how('aqua', 'eternity. It has no beginning, and there were no years in it.', 'Before The Beginning')
Q(S('Psalm 90:2'))
P('Darwin says of this verse,')
Q(D('mormonism', 'i-like-corruptible-man', '"From everlasting to everlasting," or in other words, "from eternity past to eternity future" He is God.'))
P('The world has a beginning, and so does time. God has none. He ' + sq('inhabits eternity', 'Isaiah', 57, 15) + '. Paul speaks twice of what was before "eternal times" (2 Timothy 1:9; Titus 1:2), and Darwin writes,')
Q(D('mcgee', 'iv-additions', 'Paul speaks of "before time began" (2 Timothy 1:9; Titus 1:2). When did time begin? It began "In the beginning" (Genesis 1:1).'))
P('Scripture tells us some of what there was before that day:')
points('The Son was with the Father. He says to Him, ' + sq('you loved me before the foundation of the world', 'John', 17, 24) + ', and He speaks of the glory ' + sq('which I was having with you before the world was', 'John', 17, 5) + '.',
       'Wisdom was there. She says, ' + sq('From everlasting I was set up, from the beginning, before the earth was', 'Proverbs', 8, 23) + '.',
       'God had chosen His own in Christ ' + sq('before foundation of world', 'Ephesians', 1, 4) + '.',
       'The lamb was ' + sq('foreknown indeed before foundation of world', '1 Peter', 1, 20) + '.')
P('So the end was settled before the first day began. He is the God who is ' + sq('declaring the end from the beginning', 'Isaiah', 46, 10) + '.')

# ------------------------------------------------------------------------------------------------------------ II
H('II', 'The Six Days And The Seventh')
how('green', f'seven days ({passages.html("Genesis 1:1-2:3; Exodus 20:11")}).', 'The Six Days And The Seventh')
Q(S('Genesis 1:1', keep=['Before the beginning, wisdom existed', 'Mathematically, this is the year of 4260 BCL', 'In the beginning, God already existed']))
P('Here the years begin. From Mount Sinai God said again how long He took:')
Q(S('Exodus 20:11'))
table('when', ['Day', 'What God made', 'Where'], [
    ('1', 'The heavens and the earth, and light. He separated the light and the darkness.', 'Genesis 1:1-5'),
    ('2', 'The extended surface, which He called heavens. It separates the waters under it and the waters above it.', 'Genesis 1:6-8'),
    ('3', 'The dry, which He called earth, and the seas. Grass, herbs and fruit trees.', 'Genesis 1:9-13'),
    ('4', 'The greater light, the lesser light and the stars, for signs and for times and for days and years.', 'Genesis 1:14-19'),
    ('5', 'The great serpents, every living soul with which the waters swarm, and every winged flying creature.', 'Genesis 1:20-23'),
    ('6', 'The animals of the earth, and man in His image, male and female.', 'Genesis 1:24-31'),
    ('7', 'He rested. He blessed the seventh day and sanctified it.', 'Genesis 2:1-3')])
SUB('A', 'A Day Is A Day')
P('Genesis closes each of the six with an evening and a morning (Genesis 1:5, 8, 13, 19, 23, 31). Darwin writes about Exodus 20:11,')
Q(D('driscoll', 'iv-through-ecumenical-creationism', 'This statement is made in the context of six literal twenty four hour days (Exodus 20:9-10), and if that wasn\'t enough, Genesis 1 describes every day of creation as a literal twenty four hour day '
    'with the words, more literally, "and it was evening and it was morning, one day" (Genesis 1:5).'))
P('The first three of them had light without a sun (Genesis 1:3, 14-19). At the other end of the timeline is a city that ' +
  sq('has no need of the Sun nor of the Moon, that they should shine, for the glory of the God itself lit her', 'Revelation', 21, 23) + '.')
SUB('B', 'No Time Is Left Out')
P('Some put millions or billions of years between the first verse of the Bible and the second. Scripture has no such years.')
Q(D('feldick', 'i-creation', 'Genesis 1:2 is simply describing the state of the earth in the very beginning of the creation of God on that first day (Genesis 1:5).'))
Q(D('mcgee', 'iv-additions', 'By the time God finishes His creation it is only 7 days into the existence of time.'))
SUB('C', 'It Was Made Full Grown')
P('Adam was a man on the day he was made, and three days after the trees were made their fruit was given to him for food (Genesis 1:12, 29). So the world looked older than it was:')
Q(D('blog4', None, 'God created a mature creation. Within six days, He completed a mature heavens and earth with animals, birds, sea creatures, etc., and a man and a woman (not babies). Even though the man and woman were only a few minutes or '
    'hours old on that 6th day, they would have appeared to be years old. So it is with the earth and the heavens (and the stars, sun and moon).'))
SUB('D', 'The Seventh Day')
Q(S('Genesis 2:2-3', keep=['See Hebrews 4:3. This', 'Is the seventh day (Saturday) still blessed']))
P('God blessed the day at the beginning. He commanded no one to keep it until the days of Moses, some 2800 years later (Exodus 16:23-30).')
Q(D('sabbath', None, 'Although it was blessed and sanctified from the very beginning, it was never commanded by God until the law of Moses (Exodus 12:16; 16:23; 20:8-11).'))
P('And it looks ahead to a greater rest: ' + sq('So then, there remains a sabbath-keeping for the people of the God', 'Hebrews', 4, 9) + '.')

# ------------------------------------------------------------------------------------------------------------ III
H('III', 'Adam And His Woman, And The First Sin')
how('', 'Scripture does not say how long they were in the garden. The sin, and the death of Abel after it, came before Adam was 130 years old (Genesis 4:25; 5:3).', 'Adam And His Woman, And The First Sin')
P('On the sixth day ' + sq('Yehvah Gods formed the man, dust from the ground', 'Genesis', 2, 7) + '. He put him in a garden in Eden, brought the animals to him to be named, and built a woman from one of his ribs (Genesis 2:8, 19-22). Every nation of '
  'men comes from them. Darwin says of the "one blood" in Acts 17:26, quoted at the top,')
Q(D('mcgee', 'iv-additions', 'This "one blood" is Adam, being the first man (1 Corinthians 15:45, 47).'))
P('They could eat from every tree of the garden but one (Genesis 2:16-17). The tree of life was there too (Genesis 2:9).')
Q(D('westminster', 'vi-false-covenant', 'Adam could have had eternal life simply by eating some fruit. All they would have had to do is eat from the tree of life (Genesis 2:9). But after the fall, the Lord prevented this.'))
SUB('A', 'The Serpent')
Q(S('Genesis 3:1', keep=['“serpent” נָּחָשׁ (nâhâsh)']))
P('Many teach that Satan fell before the world was made. Scripture does not:')
Q(D('fredprice', 'ii-fables-2-timothy-4-4', 'The first heavenly rebellion recorded in Scripture is recorded in Ezekiel 28:12-16. There the cherub is described in his perfect state, before he rebels, in the garden of Eden, which was not made until sometime '
    'during those six days or later (Genesis 2:8). There is nothing in Scripture to indicate any Satanic rebellion before Genesis 1:2. Job 38 indeed reveals the heavenly host being created before the earth was created, but there is no disharmony '
    'indicated. If anything, it portrays just the opposite, joy in unison.'))
SUB('B', 'The Day They Died')
P('God had told the man,')
Q(S('Genesis 2:17', keep=['“dying you shall die” - מוֹת תָּמוּת']))
P('The serpent deceived the woman, and she ate. She gave also to her man with her, and he ate (Genesis 3:6, 13).')
Q(D('pearls', 'v-lies-about-death', 'Adam and Eve died that day, just as God said they would.'))
P('And not they alone:')
Q(S('Romans 5:12', keep=['The initial death is spiritual death']))
P('Before that day nothing had died, so no age of dying animals came before Adam.')
Q(D('driscoll', 'iv-through-ecumenical-creationism', 'Romans 5:12 explicitly notes death came “through sin.” There was no death until “sin entered the world” (the fall).'))
P('The ground was cursed that day (Genesis 3:17-19), and the man was cast out so that he would not eat from the tree of life (Genesis 3:22-24). At the end of the timeline there is no curse any more (Revelation 22:3), and those who do His commandments '
  'have the tree of life (Revelation 2:7; 22:14).')
Q(D('pearls', 'v-lies-about-death', 'The tree of life is the tree of Christ (John 14:6) and it depicts salvation (Proverbs 3:18; Revelation 2:7; 22:14).'))
SUB('C', 'The Seed Of The Woman')
P('Before He sent them out, God said to the serpent,')
Q(S('Genesis 3:15', keep=['“seed” has to do with descendants']))
P('This reaches to the end of the timeline. The seed is Christ:')
Q(D('lordisaman', 'viii-the-word-became-flesh-john-1-14', 'Jesus was virgin born (Luke 1:35), the Seed of the woman (Genesis 3:15).'))
P('More than four thousand years later He came, ' + sq('born of a woman', 'Galatians', 4, 4) + ', so that by His death He might ' + sq('nullify the one having the might of the death, that is, the devil', 'Hebrews', 2, 14) +
  '. The serpent will be bound for the thousand years, and after them he is thrown into the lake of fire (Revelation 20:2, 10).')

# ------------------------------------------------------------------------------------------------------------ IV
H('IV', 'From Adam To Noach')
how('violet', '1656 years, from the making of Adam to the flood (Genesis 5:3-32; 7:11).', 'From Adam To Noach')
SUB('A', 'Cain And Abel')
P('Cain brought an offering from the fruit of the ground, and Abel brought from the firstborn of his flock. Yehvah looked to Abel and his offering, and He did not look to Cain and his (Genesis 4:3-5).')
P('Darwin writes, ' + DI('pearls', 'vi-lies-about-their-children', 'The reason Cain\'s offering was not accepted by God is because it was not offered in faith') + ':')
Q(S('Hebrews 11:4'))
P('Cain killed his brother, ' + sq('Because his works were evil, and those of his brother righteous', '1 John', 3, 12) + '. The Lord begins with Abel when He speaks of the blood of the prophets that was shed from the foundation of the world '
  '(Luke 11:50-51).')
P('Cain went out from before Yehvah and built a city (Genesis 4:16-17). Scripture names six generations after him, but it gives no years for them (Genesis 4:17-22).')
SUB('B', 'Men Begin To Call On The Name Of Yehvah')
Q(S('Genesis 4:25-26'))
Q(D('believers', 'i-before-the-flood', 'Near the time of Enosh\'s arrival, 235 years from the beginning (Genesis 5:3, 6), men began to call upon God. How many and who they were and how many were actually saved, it does not divulge.'))
SUB('C', 'The Ten Generations')
P('Genesis 5 goes from Adam to Noach, from father to son. It says how old each of them was when his son was born and how long he lived. No years are missing between them:')
Q(D('driscoll', 'iv-through-ecumenical-creationism', ['As in Matthew 1, there is no indication of gaps.', 'But, otherwise, it should be taken literally as written (i.e. believed).']))
lives([('Adam', (0, 'made'), 930, 930), ('Seth', 130, 1042, 912), ('Enosh', 235, 1140, 905), ('Cainan', 325, 1235, 910), ('Mahalalel', 395, 1290, 895), ('Jared', 460, 1422, 962),
       ('Hanoch', 622, (987, 'taken 987'), 365), ('Methuselah', 687, 1656, 969), ('Lamech', 874, 1651, 777), ('Noach', 1056, 2006, 950)], 0, 2050, 1656, 'violet', 'The flood', 'The years of the ten generations from Adam to Noach')
P('The ages of the fathers add up to the flood: 130 + 105 + 90 + 70 + 65 + 162 + 65 + 187 + 182 + 600 = 1656 (Genesis 5:3-29; 7:6).')
P(f'Of each of them but Hanoch it is written, "and he died" ({passages.html("Genesis 5:5, 8, 11, 14, 17, 20, 27, 31; 9:29")}). It is written first of Adam:')
Q(S('Genesis 5:5', keep=['Adam was never born']))
P('Adam lived until Lamech, the father of Noach, was 56 years old, and Noach was born 126 years after Adam died. No man\'s years in Scripture are more than Methuselah\'s 969. He died in the year of the flood, and Scripture does not say whether he died in it.')
SUB('D', 'Hanoch')
Q(S('Genesis 5:24', keep=['Hanoch was born in 622 SC']))
P('He was taken before the first thousand years were over, and he had already prophesied how it all ends:')
Q(S('Jude 1:14-15').replace('Jude 1:14-15', 'Jude 14-15'))
Q(D('believers', 'i-before-the-flood', 'Enoch knew of the coming judgment of God upon those who lead people astray.'))
SUB('E', 'The Sons Of The Gods')
Q(S('Genesis 6:1-4', keep=['“the sons of the Gods” - בנֵי', '“Nephilim” - נְּפִלִים']))
P('The sons of the Gods were angels (Job 1:6; 38:7; Jude 6-7). Scripture does not say in what year they came to the daughters of men.')
Q(D('bookofenoch', 'ii-history-that-should-not-be-history', 'Biblically, it is not certain when the sons of God took the daughters of men as wives (Genesis 6:1-2), but in the context in which they are said to have done so, God immediately declares to give man only '
    '120 years (Genesis 6:3). This appears to be a time setting for the soon coming judgment of the deluge, which gives the appearance that the events of Genesis 6:1-2 took place more like in the days of Noah, rather in the days of Jared.'))
P('If the 120 years are the time that was left until the flood, they began in the year 1536.')
SUB('F', 'Three Godly Men')
P('Before the flood ' + sq('every flesh had corrupted its way upon the earth', 'Genesis', 6, 12) + '. In more than sixteen hundred years Scripture names few who were otherwise.')
Q(D('believers', 'i-before-the-flood', 'For the first approximately 1650 years of life on the earth up until the flood, there is not a single woman clearly noted as righteous, and the only godly men clearly identified as such are Abel, Enoch, and Noah (Genesis 4:4; 5:22-24; 6:8-9; Hebrews 11:4-7). This makes a grand total of three!'))

# ------------------------------------------------------------------------------------------------------------ V
H('V', 'The Flood')
how('navy', 'one year and ten days, beginning in the year 1656 (Genesis 7:11; 8:13-14).', 'The Flood')
P('God said to Noach, ' + sq('The end of all flesh has come before me, because the earth is filled with violence because of them', 'Genesis', 6, 13) + '. But Noach had found grace in His eyes (Genesis 6:8), and God had him make an ark. Then the day came:')
Q(S('Genesis 7:11-12', keep=['Mathematically, this was the year 1656 SC']))
table('when', ['When', 'What happened', 'Where'], [
    ('7 days before', 'God tells Noach that the rain will come in seven days, and to go into the ark.', 'Genesis 7:1-10'),
    ('Year 600 of Noach, month 2, day 17', 'Noach, his house and the animals go in, and Yehvah closes it behind him. The springs of the great deep are broken up, and the windows of the heavens are opened.', 'Genesis 7:11-16'),
    ('40 days', 'It rains. The waters lift up the ark and cover all the high mountains.', 'Genesis 7:12, 17-20'),
    ('150 days', 'The waters are strong upon the earth. All that breathed on the dry ground has died.', 'Genesis 7:21-24'),
    ('Month 7, day 17', 'The ark rests upon the mountains of Ararat.', 'Genesis 8:4'),
    ('Month 10, day 1', 'The heads of the mountains are visible.', 'Genesis 8:5'),
    ('40 days later', 'Noach opens the window. He sends out the raven, and the dove, which finds no resting place and returns.', 'Genesis 8:6-9'),
    ('7 days more', 'The dove comes back with an olive leaf.', 'Genesis 8:10-11'),
    ('7 days more', 'The dove does not return.', 'Genesis 8:12'),
    ('Year 601, month 1, day 1', 'The waters are dried up, and Noach removes the cover of the ark.', 'Genesis 8:13'),
    ('Month 2, day 27', 'The earth is dry. God tells Noach to go out from the ark.', 'Genesis 8:14-19')])
Q(S('Genesis 8:14-16', keep=['See Genesis 7:11-14 & 8:13-18']))
SUB('A', 'The Whole Earth')
Q(S('Genesis 7:19-23'))
P('Some say that the flood covered one land only. But God promised,')
Q(S('Genesis 9:11', keep=['Those who contend Genesis 6-8 records a local flood']))
P('Two of every kind lived through it in the ark (Genesis 6:19-20), and more of the clean (Genesis 7:2-3). None were left out:')
Q(D('driscoll', 'iv-through-ecumenical-creationism', 'Genesis 6:19 records God told Noah he would bring two “of every living thing of all flesh” “into the ark.” Dinosaurs are not excluded. Thus, they were not “wiped out” into extinction in the Flood. See, for '
    'example, Job 40:15-24.'))
SUB('B', 'Eight Souls')
P('Eight were saved: Noach, his woman, his three sons and their women (Genesis 7:13; 1 Peter 3:20).')
Q(D('pearls', 'vii-lies-about-noah', 'God told him at the very beginning he and his family would be the only humans on the boat (Genesis 6:13, 17-18). God gave no salvation plan for anyone else to be saved from the flood.'))
P('Everyone else died. But that was not the last they heard from God:')
Q(S('1 Peter 3:18-20', keep=['ἐν ᾧ (en hô) - "in which"']))
P('Peter says why He preached to them: ' + sq('so that they might be judged indeed according to men in flesh, but live according to God in spirit', '1 Peter', 4, 6) + '.')
Q(D('hell2', 'i-salvation-after-death', 'These spirits are given a second chance after death. They are given a hope for life ("live") that others are not (see e.g. 2 Peter 2:6; Jude 7).'))
SUB('C', 'The World After It')
P('Noach built an altar, and Yehvah said that He would never again destroy all life as He had done (Genesis 8:20-21). He told Noach and his sons to fill the earth (Genesis 9:1). Herbs and the fruit of trees had been man\'s food (Genesis 1:29). Now God gave '
  'him the animals also, but not the blood (Genesis 9:3-4).')
Q(D('pearls', 'vii-lies-about-noah', 'There is no recorded permission given to man to eat animals until after the flood, not before.'))
P('He set death as the punishment for shedding man\'s blood (Genesis 9:6), and His bow in the cloud is the sign of His covenant with all flesh (Genesis 9:12-17). And He said,')
Q(S('Genesis 8:22'))
P('So the days of the earth have an end. The world of that time perished by water, and this one is kept for fire:')
Q(S('2 Peter 3:5-7'))
P('The Lord says that His coming will be like the days of Noach (Matthew 24:37-39). Men were ' + sq('eating and drinking, marrying and giving in marriage, until the day Noah went into the ark', 'Matthew', 24, 38) + '. That day is in the last part of this series, ' +
  part('end-times', 'The Timeline Of The End') + '.')

# ------------------------------------------------------------------------------------------------------------ VI
H('VI', 'From The Flood To Babel')
how('orange', 'about 231 years, to about the year 1887 (Genesis 10:25; 11:10-16).', 'From The Flood To Babel')
P('Noach lived 350 years after the flood (Genesis 9:28), to the year 2006. He planted a vineyard, became drunk, and was uncovered in his tent. Ham saw the nakedness of his father and told his brothers, and Shem and Japheth covered him without looking. '
  'So Noach cursed Canaan, the son of Ham, and blessed Shem and Japheth (Genesis 9:20-27).')
P('Darwin counts Shem and Japheth with Abel, Hanoch and Noach:')
Q(D('believers', 'ii-after-the-flood-to-abram', 'This brings a grand total of only five godly men, and no women, identified in Scripture by name as people of faith for the first approximately 2000 years of history.'))
P('Genesis 10 names the nations that came from the three sons, by their lands and their languages (Genesis 10:5, 20, 31). Genesis 11 then goes back and tells how the one language became many.')
SUB('A', 'Nimrod')
Q(S('Genesis 10:8-10', keep=['נִמְרֹד (nimrod)']))
Q(D('pearls', 'viii-lies-about-nimrod', 'Scripture does not attribute to Nimrod any particular false religion. Mythology does, but God\'s Word does not (Proverbs 30:5-6).'))
SUB('B', 'The City And The Tower')
P('God had told men to fill the earth, but they wanted to stay together. They found a plain in the land of Shinar and settled there (Genesis 11:2).')
Q(S('Genesis 11:4-9', keep=['Here is another plural reference of God', 'The next time this city is mentioned', 'How did the Lord scatter them']))
P('Many say that they built the tower for a false religion.')
Q(D('babylonreligion', 'ii-pages-12-21', 'Scripture says no such thing (Pro. 30). The Word gives the motive: "lest we be scattered abroad upon the face of the whole earth" (Genesis 11:4 KJV).'))
P('Nor does it say that Nimrod built it.')
Q(D('babylonreligion', 'iii-pages-24-25', 'It explicitly says who built the city and tower: "the whole earth" (Genesis 11:1-2).'))
P('Later in the timeline people from many lands say, ' + sq('we are hearing them speak in our languages the great things of God', 'Acts', 2, 11) + ', and John sees a multitude before the throne ' +
  'from every nation and tribe and people and tongue (Revelation 7:9).')
SUB('C', 'When It Was')
P('Scripture does not give the year, but it does say in whose days it was:')
Q(S('Genesis 10:25', keep=['נִפְלְגָה (niphlegâh)']))
P('Peleg was born in the year 1887, and Darwin takes that as "the approximate time" of Babel (his footnote on ' + r('Genesis', 11, 19) + '). Peleg died in the year 2126.')

# ------------------------------------------------------------------------------------------------------------ VII
H('VII', 'From Babel To Abram')
how('orange', 'about 191 years, to the birth of Abram in the year 2078 (Genesis 11:18-26).', 'From Babel To Abram')
P('Genesis 11 goes from Shem to Abram as Genesis 5 went from Adam to Noach:')
lives([('Shem', 1558, 2158, 600), ('Arpachshad', 1658, 2096, 438), ('Cainan', 1693, 2153, 460), ('Shelah', 1823, 2256, 433), ('Eber', 1853, 2317, 464), ('Peleg', 1887, 2126, 239),
       ('Reu', 1917, 2156, 239), ('Serug', 1949, 2179, 230), ('Nahor', 1979, 2127, 148), ('Terah', 2008, 2213, 205), ('Abram', 2078, 2253, 175)], 1550, 2330, 1656, 'orange', 'The flood', 'The years of the eleven generations from Shem to Abram')
P('The Hebrew text of Genesis does not have this Cainan, but Luke does (Luke 3:35-36). His years are in the Greek translation of Genesis, the Septuagint, as Darwin\'s footnote says:')
Q(S('Genesis 11:12', keep=['LXX is quite different in verses 12-13']))
P('With his 130 years they add up, from the flood to the birth of Abram: 2 + 35 + 130 + 30 + 34 + 30 + 32 + 30 + 29 + 70 = 422 (Genesis 11:10-26). And 1656 + 422 = 2078.')
P('Men no longer lived as long as before the flood. Shem lived 600 years, the next four between 430 and 470, and from Peleg to Abram none lived even 240.')
P('So many generations were alive together. When Abram was born, all his fathers back to Shem were still living, and Noach had been dead for 72 years. Shem died when Abram was 80, and Eber outlived Abram by 64 years (Darwin\'s footnote on '
  + r('Genesis', 11, 26) + ').')
P('But they were not all godly. Terah, the father of Abram, served other gods (Joshua 24:2). He took Abram out of Ur of the Chaldeans to go to the land of Canaan, came as far as Haran, and died there (Genesis 11:31-32). What God said to Abram begins the next '
  'part of the timeline, ' + part('abram-to-joshua', 'From Abram To Joshua') + '.')

# ------------------------------------------------------------------------------------------------------------ VIII
H('VIII', 'What We Are Not Told')
points('On what day God made the host of heaven. They were there when He laid the foundations of the earth (Job 38:4-7).',
       'On what day Satan first sinned.',
       'How long Adam and his woman were in the garden.',
       'Whether Adam was saved.',
       'When Cain and Abel were born, and when Cain died.',
       'In what year the sons of the Gods came to the daughters of men.',
       'How long Noach was making the ark.',
       'The year of Babel, except that it was in the days of Peleg.')
P('Many have filled these gaps with stories. But ' + sq('Do not add upon his words, lest he reprove you, and you be found a liar', 'Proverbs', 30, 6) + '.')

# ------------------------------------------------------------------------------------------------------------ IX
H('IX', 'To Seek The Lord')
P('Paul told the men of Athens why God determined the times and the places of every nation. It was for them ' + sq('to seek the Lord', 'Acts', 17, 27) + '. Scripture names few '
  'in the first two thousand years who did. What it says of Abel, Hanoch and Noach is "By faith" (Hebrews 11:4-7), long before there was a law of Moses:')
Q(D('lawofgod', None, 'There was a time, before the law, when God\'s people were not under the law; yet people were still found righteous before God.'))
P('The God who determined those times has set the last day also:')
Q(S('Acts 17:30-31'))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

# ------------------------------------------------------------------------------------------------------------ X
H('X', 'The Passages On Each Part')
P('These lists try to hold every passage of Scripture on each part. Left out are the many places that only call God the Maker of heaven and earth, or that mention sin and death in passing. A passage that speaks of more than one part is in more than one list.')
lists(SLUG, {
    'Before The Beginning': [cite('mcgee', 'iv-additions'), cite('mormonism', 'i-like-corruptible-man')],
    'The Six Days And The Seventh': [cite('driscoll', 'iv-through-ecumenical-creationism'), cite('feldick', 'i-creation'), cite('fredprice', 'ii-fables-2-timothy-4-4'), cite('sabbath')],
    'Adam And His Woman, And The First Sin': [cite('pearls', 'i-lies-about-lucifer'), cite('pearls', 'v-lies-about-death'), cite('driscoll', 'iv-through-ecumenical-creationism')],
    'From Adam To Noach': [cite('believers', 'i-before-the-flood'), cite('bookofenoch', 'ii-history-that-should-not-be-history'), cite('pearls', 'vi-lies-about-their-children')],
    'The Flood': [cite('pearls', 'vii-lies-about-noah'), cite('hell2', 'i-salvation-after-death')],
    'From The Flood To Babel': [cite('babylonreligion', 'ii-pages-12-21'), cite('pearls', 'viii-lies-about-nimrod')],
    'From Babel To Abram': [cite('believers', 'ii-after-the-flood-to-abram')]})

finish(SLUG, 'From Creation To Babel', 'The First Two Thousand Years, In Order', UPDATED)
