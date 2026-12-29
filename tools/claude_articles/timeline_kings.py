# Builds docs/claude/judges-to-christ/index.html: "From The Judges To Christ", the third part of the timeline from creation to eternity
# (Daniel 2026-12-26). The years go by the sum in Darwin's footnote on Genesis 47:11: 480 from Egypt to the fourth year of Solomon
# (1 Kings 6:1), 429 for the kings after that and seventy for Babylon. The 483 to Christ begin with the letter given to Nehemiah, as Darwin
# answered on December 29, 2026, and the years between Cyrus and that letter are not given: a hollow stretch in the strip.
# The passages of the last section are in timeline_passages/judges-to-christ.txt.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline_article import *

SLUG = 'judges-to-christ'
UPDATED = 'December 29, 2026'
JUDGES, THREE, TORN, PROPHETS, BABYLON, RETURN, CHRIST = ('#' + x for x in (
    'i-the-judges', 'ii-saul-david-and-solomon', 'iii-the-kingdom-torn-in-two', 'iv-what-the-prophets-told-them', 'v-babylon', 'vi-the-return', 'vii-from-nehemiah-to-christ'))
points = lambda *items: Q('<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>')
ref = passages.html
YEARS = ['Year', 'What happened', 'Where']
KINGS = ['King', 'What he did', 'Where']
def king(name, years, did, where): return f'{name}<small>{years}</small>', did, where   # how long he reigned, and from which year of the other king, under his name

# ------------------------------------------------------------------------------------------------------------ the beginning
Q(S('Acts 13:20-24', keep=['Hebrew OT does not say how long Saul reigned', 'Rejected in 1 Samuel 15:23']))
P('Paul said this in a synagogue, where the law and the prophets had just been read (Acts 13:14-16). He goes from the judges to Saul, from Saul to David, and from David straight to Christ, because Christ was what God had promised. This article goes the same way, '
  'with the years.')
P('It is the third part of ' + part(MAIN, 'the timeline from creation to eternity') + ', after ' + part('abram-to-joshua', 'From Abram To Joshua') + '. It goes through that time in order: the judges, the three kings of all Israel, the two kingdoms, the prophets, '
  'Babylon, the return, and the years from Nehemiah to Christ. It ends with <a href="#x-the-passages-on-each-part">a list of the passages of Scripture on each part</a>.')
P('The years are counted from creation, by the sum that Darwin Fish gives in his footnote on ' + r('Genesis', 47, 11) + '.' + own(
  'Israel went out of Egypt in 2798. From there the sum has the 480 years of ' + r('1 Kings', 6, 1) + ' to the fourth year of Solomon, 3278; 429 years for the kings after that, to the end of ' + r('2 Chronicles', 36) + ', 3707; and the seventy years of '
  + ref('2 Chronicles 36:20-23') + ', to 3777. The years of Saul, David and Solomon are counted back from 3278 by the forty years that each of them was king (' + ref('2 Samuel 5:4; 1 Kings 11:42; Acts 13:21') + ').') +
  ' Where a year could be off by a few, "about" stands before it. The count from creation stops at the first year of Cyrus. After it comes a time whose years Scripture does not give, and then the 483 years to Christ (Daniel 9:25), which <a href="' + CHRIST + '">section VII</a> goes through.')
Q(timeline.strip([
    Mark('The Jordan', 'year 2838', JUDGES, lane=1),
    Period('The Judges', 14, 'green', '356 years, with Joshua', JUDGES, tops='32323423'),
    Mark('Saul', 'year 3194', THREE, lane=2),
    Mark('The house of Yehvah', 'year 3278', THREE, off=8.4, left=True),
    Period('Saul, David And Solomon', 12, 'violet', '120 years', THREE, tops='344345545443'),
    Fold(),
    Mark('Torn in two', 'about 3314', TORN),
    Period('The Kingdom Torn In Two', 16, 'violet', 'about 393 years', TORN, tops='4343343433434332'),
    Mark('Samaria falls', 'about 3574', TORN, off=-5.44, lane=2, left=True),
    Mark('Jerusalem burns', 'year 3707', BABYLON),
    Period('Babylon', 7, 'navy', '70 years', BABYLON, tops='2322322'),
    Fold(),
    Mark('Cyrus', 'year 3777', RETURN, lane=2),
    Period('The Return', 7, 'orange', 'length not given', RETURN, tops='3233233', kind='hollow'),
    Mark('The letter given to Nehemiah', '', CHRIST, lane=2),
    Period('Nehemiah To Christ', 19, 'orange', '483 years', CHRIST, tops='3233232'),
    Mark('Christ', 'after 4260', CHRIST, left=True)],
    'The timeline from the judges to Christ',
    'A column is about twenty-five years. For Saul, David and Solomon, and for Babylon, it is ten. Hollow squares are a time whose length Scripture does not give. How high the columns are means nothing. Each name leads to its section.'))

# ------------------------------------------------------------------------------------------------------------ I
H('I', 'The Judges')
how('green', '356 years from the Jordan to Saul, and the years of Joshua are in them (1 Kings 6:1; Acts 13:21; 2 Samuel 5:4).', 'The Judges')
P('Israel served Yehvah all the days of Joshua and of the elders who outlived him (Judges 2:7). Then they were gone:')
Q(S('Judges 2:10-19', keep=['קָּשָׁה (qâshâh) “stubborn”']))
P('The book of Judges goes around that circle again and again. The people did the bad. God sold them to their enemies. They cried out, and He raised up someone who saved them. The land was quiet, and then they did the bad again.')
table('when', ['Years', 'What happened', 'Where'], [
    ('8', 'Israel serves Cushan Rishathaim, king of Aram.', 'Judges 3:7-8'),
    ('40', 'Othniel saves them, and the land is quiet.', 'Judges 3:9-11'),
    ('18', 'They serve Eglon, king of Moab.', 'Judges 3:12-14'),
    ('80', 'Ehud saves them, and the land is quiet.', 'Judges 3:15-30'),
    ('Not given', 'Shamgar strikes six hundred Philistines.', 'Judges 3:31'),
    ('20', 'Jabin, king of Canaan, oppresses them.', 'Judges 4:1-3'),
    ('40', 'Deborah and Barak go out against his army, and the land is quiet.', 'Judges 4:4-5:31'),
    ('7', 'They are in the hand of Midian.', 'Judges 6:1-6'),
    ('40', 'Gideon saves them, and the land is quiet.', 'Judges 6:11-8:28'),
    ('3', 'Abimelech, his son, rules.', 'Judges 9:1-57'),
    ('23', 'Tola judges Israel.', 'Judges 10:1-2'),
    ('22', 'Jair judges Israel.', 'Judges 10:3-5'),
    ('18', 'The sons of Ammon crush them.', 'Judges 10:6-9'),
    ('6', 'Jephthah strikes Ammon and judges Israel.', 'Judges 11:1-12:7'),
    ('7', 'Ibzan judges Israel.', 'Judges 12:8-10'),
    ('10', 'Elon judges Israel.', 'Judges 12:11-12'),
    ('8', 'Abdon judges Israel.', 'Judges 12:13-15'),
    ('40', 'They are in the hand of the Philistines.', 'Judges 13:1'),
    ('20', 'Samson judges Israel.', 'Judges 15:20; 16:31'),
    ('40', 'Eli judges Israel.', '1 Samuel 4:18'),
    ('<b>450</b>', 'Together', 'Acts 13:20')])
P('Those are all the years that Scripture gives for the judges before Samuel, and they come to the number that Paul gives.')
SUB('A', 'How The Years Go Together')
P('First Kings gives one number for all the years from Egypt to Solomon. He began the house of Yehvah ' + sq("in the four hundred and eightieth year to the going out of sons of Israel from Egypt's land", '1 Kings', 6, 1) + '. Take from that the forty years in the '
  'wilderness, the forty of Saul, the forty of David and the first four of Solomon, and 356 are left for Joshua, the judges and Samuel. So the 450 years cannot all have come one after another. Scripture itself puts some of them '
  'together:')
points('God sold Israel ' + sq('into hand of Philistines and into hand of sons of Ammon', 'Judges', 10, 7) + '. That was one time, with two enemies.',
       'Samson judged ' + sq('in days of Philistines twenty years', 'Judges', 15, 20) + '. So his twenty years are inside the forty of the Philistines.',
       'Jephthah said that Israel had dwelt in Heshbon three hundred years (Judges 11:26). They took it in the last year before the Jordan (Numbers 21:25-26). That puts him near the year 3138, some fifty-six years before Saul. But the years in the table from Jephthah on come to 131.')
P('Which of the others were at the same time, Scripture does not say. This timeline counts by the 480 years, as Darwin\'s sum does.')
SUB('B', 'No King In Israel')
P('The last five chapters of Judges tell how the people lived. A man named Micah had a carved image and a molded image, made from silver that his mother had made holy to Yehvah, and he got a Levite for a priest '
  '(Judges 17:3-5, 10-12). He said, ' + sq('Now I know that Yehvah has been good to me, for I have the Levite for a priest', 'Judges', 17, 13) + '. In his footnote on ' + r('Judges', 17, 3) + ' Darwin says that this is "similar to the deception in Exodus 32:1-5 &amp; 1 Kings 12:26-29 in which the idols were to represent Yehvah." The tribe of Dan took those images and set them up for themselves (Judges 18:17-20, 30-31).')
P('In Gibeah, which Darwin\'s translation calls the Hill, the men of the city abused a woman all night, and she died (Judges 19:22-28; 20:4-5). The war that came of it left six hundred men of the tribe of Benjamin (Judges 20:46-48).')
P('This is told after the judges, but the war was before most of them. Phinehas, the grandson of Aaron, stood before the ark in those days (Judges 20:27-28), and he was a grown man before Israel crossed the Jordan (Numbers 25:7-8). The book ends with these words:')
Q(S('Judges 21:25'))
P('Yet they had a King. When the men of Israel asked Gideon to rule over them, he said, ' + sq('I will not rule over you, and my son will not rule over you. Yehvah shall rule over you', 'Judges', 8, 23) + '.')
SUB('C', 'Strong Out Of Weakness')
P('Hebrews names Gideon, Barak, Samson and Jephthah among those who through faith ' + sq('were made strong out of weakness', 'Hebrews', 11, 34, ref='Hebrews 11:32-34') + '. The Spirit of Yehvah was upon Othniel, Gideon, '
  'Jephthah and Samson (Judges 3:10; 6:34; 11:29; 14:6). Barak would not go to war without Deborah, whom Darwin\'s translation calls Bee (Judges 4:4-9). And when Gideon had thirty-two thousand men, God sent home all but three hundred (Judges 7:3-8):')
Q(S('Judges 7:2'))
Q(D('believers', 'vi-the-time-of-the-judges', 'Here we have at the most 19 people identified as people of faith, for a period of approximately 300 years.'))
SUB('D', 'Ruth')
P('In the days of the judges there was a famine, and a man of Bethlehem, which Darwin\'s translation calls the House of Bread, went with his house to Moab. He died there, and so did his two sons (Ruth 1:1-5). His widow went back, and Ruth, the Moabite widow of '
  'one of the sons, would not leave her:')
Q(S('Ruth 1:16-17', keep=['With Ruth saying she will be buried']))
P('In Bethlehem Boaz took her for his woman, and she bore Obed. ' + sq('He is father of Jesse, father of David', 'Ruth', 4, 17) + '. So the promise went on in a time when each did the right in his own eyes, and a woman of Moab is in the line of Christ (Matthew 1:5-16).')
SUB('E', 'Eli And Samuel')
P('Eli the priest judged Israel at Shiloh, where the tent of meeting had stood since Joshua (Joshua 18:1; 1 Samuel 1:3, 9; 4:18). His two sons were priests, and they lay with the women who served at the door of the tent (1 Samuel 2:22). Eli rebuked them, and they did not listen, ' +
  sq('because Yehvah desired to kill them', '1 Samuel', 2, 25) + '. Both of them died on one day, and the Philistines took the ark (1 Samuel 4:10-11):')
Q(S('Psalm 78:60-61'))
P('Seven months later they sent it back, because the hand of God was heavy on them (1 Samuel 5:6-6:12). It was brought to Kiriath-jearim, which Darwin\'s translation calls the Town of Forests, and after twenty years all the house of Israel lamented after Yehvah '
  '(1 Samuel 7:1-2):')
Q(S('1 Samuel 7:3'))
P('They did, and the Philistines were subdued (1 Samuel 7:4, 13). God had called him as a boy, when the word of Yehvah was rare (1 Samuel 3:1-10), and he judged Israel all the days of his life (1 Samuel 7:15). Darwin calls him ' +
  DI('believers', 'vi-the-time-of-the-judges', 'the last judge') + '. Peter names him first after Moses: ' + sq('all the prophets from Samuel and those afterward', 'Acts', 3, 24) + '.')

# ------------------------------------------------------------------------------------------------------------ II
H('II', 'Saul, David And Solomon')
how('violet', '120 years, forty for each of them (Acts 13:21; 2 Samuel 5:4; 1 Kings 11:42).', 'Saul, David And Solomon')
P('When Samuel was old, the elders of Israel said to him, ' + sq('set for us a king to judge us as all the nations', '1 Samuel', 8, 5) + '. God told him what they were doing:')
Q(S('1 Samuel 8:7'))
P('God had promised Abraham and Jacob that kings would come from them (Genesis 17:6; 35:11), and in the law He had said what Israel\'s king was to be like (Deuteronomy 17:14-20). The bad in it was that they wanted to be like the nations when Yehvah was their King '
  '(1 Samuel 12:12, 19). He gave them what they asked for: ' + sq('I gave you a king in my anger, and took him away in my wrath', 'Hosea', 13, 11) + '.')
table('when', YEARS, [
    ('3194', 'Saul is king.', '1 Samuel 10:24; Acts 13:21'),
    ('3204', 'David is born.', '2 Samuel 5:4'),
    ('Not given', 'God rejects Saul, and Samuel anoints David.', '1 Samuel 15:26-16:13'),
    ('3234', 'Saul dies. David, at thirty, is king over Judah in Hebron.', '1 Samuel 31:1-6; 2 Samuel 2:1-4; 5:4'),
    ('About 3241', 'All Israel makes David king, and he takes Zion.', '2 Samuel 5:1-9'),
    ('Not given', 'God promises him a throne forever.', '2 Samuel 7:1-17'),
    ('Not given', 'David takes the woman of Uriah.', '2 Samuel 11:1-27'),
    ('3274', 'Solomon is king, and David dies.', '1 Kings 1:32-40; 2:10-12'),
    ('3278', 'In his fourth year Solomon begins the house of Yehvah.', '1 Kings 6:1'),
    ('3285', 'In his eleventh year it is finished.', '1 Kings 6:38'),
    ('About 3298', 'His own house is finished, after thirteen more years.', '1 Kings 7:1; 2 Chronicles 8:1'),
    ('About 3314', 'Solomon dies.', '1 Kings 11:42-43')])
SUB('A', 'Saul')
P('Saul was taller than all the people (1 Samuel 10:23), and the Spirit of God rushed upon him (1 Samuel 10:10; 11:6). But when God told him to destroy Amalek with all that was his, he kept their king alive, and he and the people spared '
  'the best of the flock and the cattle. He said that it was for sacrifices to Yehvah (1 Samuel 15:3-21).')
Q(S('1 Samuel 15:22-23'))
Q(D('blog3', None, 'Saul disobeyed the Lord in 1 Samuel 15, and as a result, God rejected Saul from being king (1 Samuel 15:23, 26), took the Holy Spirit away from him (1 Samuel 16:14), and gave him an evil spirit (1 Samuel 16:14 KJV).'))
P('Yet he stayed king until he died. When the Philistines came and God did not answer him, he went to a medium (1 Samuel 28:5-8). Then he was wounded in the battle and fell on his own sword (1 Samuel 31:3-4). Chronicles tells whose doing that was:')
Q(S('1 Chronicles 10:13-14', keep=['1 Samuel 28:6 says']))
SUB('B', 'David')
P('Samuel had told Saul, ' + sq('Yehvah has sought for himself a man as his heart', '1 Samuel', 13, 14) + '. God sent Samuel to Bethlehem, to the sons of Jesse. When he saw the oldest, he was sure that this was the one (1 Samuel 16:1-6):')
Q(S('1 Samuel 16:7'))
P('God chose the youngest, who was out with the flock. ' + sq("And Yehvah's spirit rushed to David from that day and onward", '1 Samuel', 16, 13) + '. He went out against Goliath with a sling and told him how it would end:')
Q(S('1 Samuel 17:45-47'))
P('After that Saul sought to kill him, and David fled through the wilderness and in the end to the Philistines (1 Samuel 18:10-27:4). Twice he could have killed Saul, and he would not send his hand against Yehvah\'s anointed '
  '(1 Samuel 24:4-6; 26:8-11). When Saul was dead, David was king over Judah in Hebron for seven years and six months. Then all Israel made him king, and he took Zion, which is David\'s city, and brought the ark there with shouting (2 Samuel 5:1-9; 6:12-15).')
Q(D('believers', 'vii-the-time-of-david', "Twelve men, four women, and possibly a few others can be identified as people of faith during David's time. And again, without the Biblical record these would not be known."))
SUB('C', 'A Throne Forever')
P('David wanted to build a house for God. God told him that He would build a house for him (2 Samuel 7:1-11):')
Q(S('2 Samuel 7:12-16', keep=['After the split in 1 Kings 12']))
P('Solomon did build the house (1 Kings 8:20). But he died, and this throne is forever. Peter tells what David knew of it:')
Q(S('Acts 2:30-31'))
SUB('D', 'A Sword In His House')
P('David took Uriah\'s woman while Uriah was at the war, and then he had him killed (2 Samuel 11:2-17). God sent Nathan to him:')
Q(S('2 Samuel 12:9-10'))
P('David said, ' + sq('I have sinned to Yehvah', '2 Samuel', 12, 13) + ', and Nathan told him that God had caused his sin to pass and that he would not die. But the child died (2 Samuel 12:18), and the sword came. Three of his other sons were killed, '
  'Amnon, Absalom and Adonijah (2 Samuel 13:28-29; 18:14-15; 1 Kings 2:24-25). And still Scripture says of him,')
Q(S('1 Kings 15:5', keep=["It's not that David never sinned"]))
P('Later God was angry with Israel, and He incited David to count them (2 Samuel 24:1).')
Q(D('calvinarmin', 'i-total-depravity-or-free-will-calvinists-contend', 'David indeed sinned. Who caused David to sin? The Lord "moved David."'))
P('Seventy thousand men died of a pestilence, until God stopped His messenger at the threshing floor of a Jebusite (2 Samuel 24:15-16). David bought that place and built an altar on '
  'it. It was on mount Moriah, and there Solomon built the house (2 Samuel 24:24-25; 2 Chronicles 3:1).')
SUB('E', 'Solomon And The House Of Yehvah')
P('Solomon built it in seven years (1 Kings 6:38). When the priests had brought the ark to its place, the glory of God filled the house (1 Kings 8:6):')
Q(S('1 Kings 8:10-11'))
P('He had filled the dwelling in the wilderness in the same way (Exodus 40:34-35). Then He told Solomon how that house could come to its end:')
Q(S('1 Kings 9:6-7', keep=["אַתֶּם ('attem) “you” - plural"]))
P('God had given Solomon a wise and discerning heart, such as no one had before him or after him (1 Kings 3:12). David had told him, ' + sq('if you forsake him, he will cast you off forever', '1 Chronicles', 28, 9) + '. When he was old, his women turned his heart '
  'away, and he built high places for their gods (1 Kings 11:3-8).')
Q(S('1 Kings 11:9-13', keep=['God had appeared to Solomon both times', '“One tribe”? Two tribes recorded']))
Q(D('solomon', 'iv-the-condemnation', 'Solomon forsook Him, and the truth is, David was right. He cast him off forever.'))

# ------------------------------------------------------------------------------------------------------------ III
H('III', 'The Kingdom Torn In Two')
how('violet', 'about 393 years, from the death of Solomon to the end of the kings (1 Kings 11:43; 2 Chronicles 36:11-21).', 'The Kingdom Torn In Two')
P('While Solomon was still king, the prophet Ahijah met Jeroboam, one of his servants, on the road (1 Kings 11:26-29):')
Q(S('1 Kings 11:30-32'))
P('It came about when Solomon\'s son Rehoboam became king. The people asked him for a lighter yoke, and he promised them a heavier one, ' + sq('for it was a turn from Yehvah, in order to establish his word', '1 Kings', 12, 15) + '. Ten tribes made Jeroboam king (1 Kings 11:31; 12:20). '
  'Rehoboam gathered an army against them, and God stopped him: ' + sq('Return each to his house, for this thing was from me', '1 Kings', 12, 24) + '.')
P('From then on there were two kingdoms. Israel, the ten tribes, later had its kings in Samaria (1 Kings 16:24, 29). Judah had Jerusalem, the house of Yehvah, and the house of David.')
SUB('A', 'Two Calves Of Gold')
P('Jeroboam feared that the people would go up to Jerusalem to sacrifice, and then turn back to the house of David (1 Kings 12:26-27).')
Q(S('1 Kings 12:28-29', keep=['“your Gods, Israel, they who brought you up']))
P('One of the calves was in Bethel, which Darwin\'s translation calls the House of God. A man of God came there from Judah and cried out against the altar:')
Q(S('1 Kings 13:2', keep=['By counting the years reigned']))
P('When Josiah was king he did it, and the grave of that man of God was still there (2 Kings 23:15-18).')
SUB('B', 'The Kings Of Judah')
P('Scripture tells how long each king reigned, and for most of them in which year of the other kingdom\'s king he began.')
table('when', KINGS, [
    king('Rehoboam', '17 years', 'He did the bad.', '1 Kings 14:21-31; 2 Chronicles 12:14'),
    king('Abijam (Abijah)', "3 years, from Jeroboam's 18th", 'He walked in all the sins of his father.', '1 Kings 15:1-8'),
    king('Asa', "41 years, from Jeroboam's 20th", 'He did the right.', '1 Kings 15:9-24'),
    king('Jehoshaphat', "25 years, from Ahab's 4th", 'He did the right.', '1 Kings 22:41-50'),
    king('Jehoram', "8 years, from Joram's 5th", "He took Ahab's daughter for a woman, and he did the bad.", '2 Kings 8:16-24'),
    king('Ahaziah', "1 year, from Joram's 12th", 'He did the bad.', '2 Kings 8:25-29'),
    king('Athaliah', '6 years', 'The mother of Ahaziah. She killed the king\'s sons, all but Joash.', '2 Kings 11:1-3'),
    king('Joash (Jehoash)', "40 years, from Jehu's 7th", 'He did the right as long as Jehoiada the priest taught him.', '2 Kings 11:21-12:21; 2 Chronicles 24:17-18'),
    king('Amaziah', "29 years, from Jehoash's 2nd", 'He did the right, but not as David.', '2 Kings 14:1-20'),
    king('Uzziah (Azariah)', "52 years, from Jeroboam's 27th", 'He did the right. God struck him, and he was a leper.', '2 Kings 15:1-7; 2 Chronicles 26:16-21'),
    king('Jotham', "16 years, from Pekah's 2nd", 'He did the right.', '2 Kings 15:32-38'),
    king('Ahaz', "16 years, from Pekah's 17th", 'He did not do the right. He made his son pass through the fire.', '2 Kings 16:1-20'),
    king('Hezekiah', "29 years, from Hoshea's 3rd", 'He did the right, as David did.', '2 Kings 18:1-20:21'),
    king('Manasseh', '55 years', 'He did the bad, and later he humbled himself.', '2 Kings 21:1-18; 2 Chronicles 33:10-13'),
    king('Amon', '2 years', 'He did the bad.', '2 Kings 21:19-26'),
    king('Josiah', '31 years', 'He did the right, and he did not turn aside right or left.', '2 Kings 22:1-23:30'),
    king('Jehoahaz', '3 months', 'He did the bad. Pharaoh took him to Egypt.', '2 Kings 23:31-34'),
    king('Jehoiakim', '11 years', 'He did the bad.', '2 Kings 23:36-24:6'),
    king('Jehoiachin', '3 months', 'He did the bad. He was carried to Babylon.', '2 Kings 24:8-15'),
    king('Zedekiah', '11 years', 'He did the bad. He was carried to Babylon.', '2 Kings 24:18-25:7')])
SUB('C', 'The Kings Of Israel')
table('when', KINGS, [
    king('Jeroboam', '22 years', 'He made the calves and drove Israel away from Yehvah.', '1 Kings 12:20-14:20; 2 Kings 17:21'),
    king('Nadab', "2 years, from Asa's 2nd", 'He did the bad.', '1 Kings 15:25-31'),
    king('Baasha', "24 years, from Asa's 3rd", 'He killed Nadab, and he did the bad.', '1 Kings 15:27-16:7'),
    king('Elah (Terebinth)', "2 years, from Asa's 26th", 'He sinned as Baasha his father did.', '1 Kings 16:8-14'),
    king('Zimri', "7 days, in Asa's 27th", 'He killed Elah, and he did the bad.', '1 Kings 16:9-20'),
    king('Omri', "12 years, from Asa's 31st", 'He did more bad than all before him. He built Samaria.', '1 Kings 16:21-28'),
    king('Ahab', "22 years, from Asa's 38th", 'He did more bad than all before him, and he served the Baal.', '1 Kings 16:29-22:40'),
    king('Ahaziah', "2 years, from Jehoshaphat's 17th", 'He did the bad, and he served the Baal.', '1 Kings 22:51-53; 2 Kings 1:1-18'),
    king('Joram (Jehoram)', "12 years, from Jehoshaphat's 18th", 'He did the bad, but not as his father.', '2 Kings 3:1-9:26'),
    king('Jehu', '28 years', 'He destroyed the house of Ahab, and he kept the calves.', '2 Kings 9:1-10:36'),
    king('Jehoahaz', "17 years, from Joash's 23rd", 'He did the bad.', '2 Kings 13:1-9'),
    king('Jehoash (Joash)', "16 years, from Joash's 37th", 'He did the bad.', '2 Kings 13:10-25'),
    king('Jeroboam, his son', "41 years, from Amaziah's 15th", 'He did the bad.', '2 Kings 14:23-29'),
    king('Zechariah', "6 months, in Uzziah's 38th", 'He did the bad.', '2 Kings 15:8-12'),
    king('Shallum', "1 month, in Uzziah's 39th", 'He killed Zechariah.', '2 Kings 15:10-15'),
    king('Menahem (Comforter)', "10 years, from Uzziah's 39th", 'He killed Shallum, and he did the bad.', '2 Kings 15:14-22'),
    king('Pekahiah', "2 years, from Uzziah's 50th", 'He did the bad.', '2 Kings 15:23-26'),
    king('Pekah', "20 years, from Uzziah's 52nd", 'He killed Pekahiah, and he did the bad.', '2 Kings 15:25-31'),
    king('Hoshea', "9 years, from Ahaz's 12th", 'He killed Pekah, and he did the bad, but not as those before him.', '2 Kings 15:30; 17:1-6')])
P('In Judah the house of David was on the throne to the end, except for the six years of Athaliah. In Israel nine houses followed one another in some two hundred and fifty years, and seven of them came to the throne by killing the king before them.' + own(
  'With the thirty-six years that Solomon was king after he began the house, the years of the kings of Judah come to about 429, the number in Darwin\'s sum. The years are given whole, so a sum of them can be off by a few. The years of Israel do not reach as far. From the '
  'day when Jehu killed the kings of both (' + ref('2 Kings 9:24-27') + ') until Samaria fell, those of Judah come to 165 and those of Israel to about 144. Most of what is missing lies in two places. Jeroboam the son of Jehoash began in the fifteenth year of Amaziah '
  'and reigned forty-one years (' + r('2 Kings', 14, 23) + '), which ends about the twenty-seventh year of Uzziah, and his son Zechariah began in the thirty-eighth (' + r('2 Kings', 15, 8) + '). Pekah\'s twenty years end about the fourth year of Ahaz, and Hoshea '
  'began in the twelfth (' + ref('2 Kings 15:27-33; 16:1; 17:1') + '). Scripture does not say who was king there in the years between.'))
SUB('D', 'Elijah And Elisha')
P('Ahab took Jezebel, the daughter of the king of the Sidonians, and he served the Baal and built him a house in Samaria (1 Kings 16:31-32). God sent Elijah to him, and it did not rain for three years and six months (1 Kings 17:1; James 5:17). Then all Israel and the '
  'prophets of Baal came together on mount Carmel:')
Q(S('1 Kings 18:21'))
P('The prophets of Baal called to him from the morning until midday and after it, and no one answered (1 Kings 18:26-29). Then Elijah prayed:')
Q(S('1 Kings 18:36-39'))
P('Soon after, he thought that he alone was left. God told him, ' + sq('And I left in Israel seven thousand, all the knees that did not bow to the Baal', '1 Kings', 19, 18) + '. Paul says what that was:')
Q(S('Romans 11:5'))
Q(D('believers', 'viii-from-solomon-to-babylon', 'Someone may be fooled by the 49 names and over 7011 other believers mentioned, thinking this was a time of great spiritual revival. On the contrary, it was not.'))
P('Later God sent a spirit of deception into the mouth of all of Ahab\'s prophets, so that he would go up to battle and fall (1 Kings 22:19-23).')
Q(D('deception', 'i-via-satan', 'God wanted Ahab to believe this lie, so that he would perish.'))
P('At the end a chariot of fire came, and Elijah went up in the whirlwind (2 Kings 2:11). His spirit rested on Elisha, who had asked for a double portion of it (2 Kings 2:9, 15). Elisha was a prophet until the days of Jehoash, the grandson of Jehu (2 Kings 13:10-14).')
SUB('E', 'One Child')
P('Jehoram of Judah took a daughter of Ahab for a woman, and the house of David walked in the way of the house of Ahab (2 Kings 8:18, 27).')
Q(S('2 Kings 8:19'))
P('When her son was dead, that woman tried to put the lamp out:')
Q(S('2 Kings 11:1-3', keep=[]))
P('For six years one child, hidden in the house of God, was all that was left of the seed of the kingdom. When he was seven they brought him out and made him king (2 Kings 11:4-12, 21).')
SUB('F', 'The Sign Given To Ahaz')
P('In the days of Ahaz the kings of Aram and of Israel came against Jerusalem, to put a king of their own there (Isaiah 7:1, 5-6). God told Ahaz that it would not be (Isaiah 7:7), and He gave him a sign:')
Q(S('Isaiah 7:14-16', keep=['הָעַלְמָה (hâ`almâh) “the virgin”']))
Q(D('twovirginbirths', None, 'When taken for exactly what it says, it clearly declares a virgin birth in that time, in the time of Isaiah and king Ahaz.'))
Q(D('twovirginbirths', None, 'Matthew 1:23 reveals a second fulfillment of Isaiah 7:14.'))
SUB('G', 'Samaria Falls')
P('Isaiah also told Ahaz that within sixty-five years Ephraim would be shattered from being a people (Isaiah 7:8). Samaria fell in the days of his son:')
Q(S('2 Kings 18:9-12'))
Q(D('divorce', 'ix-god-s-divorce', 'The Lord divorced Israel because of their extreme harlotry (idolatry) and unfaithfulness against Him.'))
P('The king of Assyria settled people of other nations in the cities of Samaria. They feared Yehvah, and they served their own gods (2 Kings 17:24, 33). More than seven hundred years later the Lord sat by Jacob\'s spring there and told a woman of Samaria, ' + sq('You worship what you do not know', 'John', 4, 22, ref='John 4:6, 22') + '.')
SUB('H', 'Hezekiah, Manasseh And Josiah')
P('Hezekiah of Judah trusted in Yehvah, and ' + sq("after him there was none like him in all Judah's kings", '2 Kings', 18, 5) + '. When Sennacherib, king of Assyria, came against Jerusalem, God told Hezekiah,')
Q(S('2 Kings 19:34-35'))
P('God added fifteen years to his life. But when men came from Babylon, he showed them everything he had, and Isaiah told him what would come of it (2 Kings 20:6, 12-16):')
Q(S('2 Kings 20:17-18'))
P('Manasseh, his son, did worse than the Amorites had done (2 Kings 21:11), and he filled Jerusalem with innocent blood (2 Kings 21:16). God said,')
Q(S('2 Kings 21:12-13'))
P('Then God brought the Assyrians upon Manasseh himself, and they led him to Babylon (2 Chronicles 33:11):')
Q(S('2 Chronicles 33:12-13'))
P('In his footnote on ' + r('Luke', 11, 50) + ' Darwin calls him saved. But what God had said about Jerusalem stood. In the days of Josiah, his grandson, the book of the law was found in the house, and the king tore his clothes when he heard it (2 Kings 22:8-13). He burned the idols, and he had the Passover kept as it had not been since the judges (2 Kings 23:4-24):')
Q(S('2 Kings 23:25-27'))
P('It did not come in his own days, because his heart was tender (2 Kings 22:19-20).')

# ------------------------------------------------------------------------------------------------------------ IV
H('IV', 'What The Prophets Told Them')
how('violet navy orange', 'they spoke through all of this time, from Samuel on (Acts 3:24).', 'What The Prophets Told Them')
Q(S('2 Kings 17:13-14'))
P('God did none of this without telling it first: ' + sq('Surely Lords Yehvih does nothing, unless he reveals his secret to his servants the prophets', 'Amos', 3, 7) + '. And they did not want to hear it. Stephen asked their sons, ' +
  sq('Which of the prophets did your fathers not persecute?', 'Acts', 7, 52) + '.')
P('The first verses of most of their books tell in whose days they spoke:')
table('when', ['Prophet', 'In whose days', 'Where'], [
    ('Jonah', 'Jeroboam the son of Jehoash, or before him.', '2 Kings 14:25'),
    ('Amos', 'Uzziah, and Jeroboam the son of Jehoash.', 'Amos 1:1'),
    ('Hosea', 'Uzziah, Jotham, Ahaz and Hezekiah, and Jeroboam the son of Jehoash.', 'Hosea 1:1'),
    ('Isaiah', 'Uzziah, Jotham, Ahaz and Hezekiah.', 'Isaiah 1:1'),
    ('Micah', 'Jotham, Ahaz and Hezekiah.', 'Micah 1:1'),
    ('Zephaniah', 'Josiah.', 'Zephaniah 1:1'),
    ('Jeremiah', 'From the thirteenth year of Josiah to the end of Zedekiah, and after it.', 'Jeremiah 1:1-3; 42:7'),
    ('Daniel', 'From the third year of Jehoiakim to the third year of Cyrus.', 'Daniel 1:1-6; 10:1'),
    ('Ezekiel', 'From the fifth year after Jehoiachin was carried away to the twenty-seventh.', 'Ezekiel 1:1-3; 29:17'),
    ('Haggai', 'The second year of Darius.', 'Haggai 1:1'),
    ('Zechariah', 'The second year of Darius to the fourth.', 'Zechariah 1:1; 7:1'),
    ('Joel, Obadiah, Nahum, Habakkuk and Malachi', 'Their books do not say.', 'Joel 1:1; Obadiah 1; Nahum 1:1; Habakkuk 1:1; Malachi 1:1')])
SUB('A', 'Told Before It Came')
Q(S('Isaiah 46:9-11', keep=[]))
table('when', ['What God said', 'Told', 'Came'], [
    ('Israel will be scattered beyond the River.', ref('1 Kings 14:15'), ref('2 Kings 17:6')),
    ('A king named Josiah will burn men\'s bones on the altar at Bethel.', ref('1 Kings 13:2'), ref('2 Kings 23:15-18')),
    ('Everything in Hezekiah\'s house will be carried to Babylon, and some of his sons.', ref('2 Kings 20:17-18'), ref('2 Kings 24:13; Daniel 1:1-6')),
    ('Jerusalem will become heaps.', ref('Micah 3:12'), ref('2 Kings 25:8-10')),
    ('The nations will serve the king of Babylon seventy years.', ref('Jeremiah 25:11-12'), ref('2 Chronicles 36:20-23')),
    ('A man named Cyrus will have Jerusalem and the temple built.', ref('Isaiah 44:28-45:4'), ref('Ezra 1:1-4')),
    ('One will come out of Bethlehem to be ruler in Israel, and He is from the days of eternity.', ref('Micah 5:2'), ref('Matthew 2:1-6')),
    ('A messenger will clear the way before the Lord.', ref('Malachi 3:1'), ref('Matthew 11:10')),
    ('After sixty-nine sevens the Messiah will be cut off.', ref('Daniel 9:25-26'), ref('Mark 1:15; 15:37'))])
P('Two of these men are called by name long before they were born. Darwin\'s footnote on ' + r('1 Kings', 13, 2) + ' counts 315 years from the word about Josiah to his birth. Isaiah spoke in the days of Hezekiah and before, and by the count on this page Hezekiah died about 180 years before the first year of Cyrus.')
SUB('B', 'A New Covenant')
P('They had broken the covenant that God cut with them when He brought them out of Egypt. Through Jeremiah He promised another:')
Q(S('Jeremiah 31:31-34', keep=['Verses 31-34 are quoted in Hebrews 8:8-12']))

# ------------------------------------------------------------------------------------------------------------ V
H('V', 'Babylon')
how('navy', '70 years (2 Chronicles 36:20-23; Jeremiah 25:11-12).', 'Babylon')
Q(S('2 Chronicles 36:15-17', keep=['Compare Matthew 23:37 (Darwin)']))
Q(D('godislove', 'xii-god-bears-all-things-1-corinthians-13-7', 'The Lord could no longer bear it, because of the evil of their doings and because of the abominations which they committed (Jeremiah 44:22).'))
table('when', ['When', 'What happened', 'Where'], [
    ('Year 3 of Jehoiakim', 'Nebuchadnezzar takes vessels from the house of God, and young men of the royal seed and the nobles. Daniel is among them.', 'Daniel 1:1-6'),
    ('Year 4 of Jehoiakim', 'It is the first year of Nebuchadnezzar. Jeremiah tells of the seventy years.', 'Jeremiah 25:1-12'),
    ('Year 8 of the king of Babylon', 'Nebuchadnezzar takes Jehoiachin and ten thousand more, and he makes Zedekiah king.', '2 Kings 24:12-17'),
    ('Year 5 of that exile', 'The heavens are opened to Ezekiel by the river Chebar.', 'Ezekiel 1:1-3'),
    ('Year 9 of Zedekiah, month 10, day 10', 'Nebuchadnezzar comes against Jerusalem.', '2 Kings 25:1; Ezekiel 24:1-2'),
    ('Year 11, month 4, day 9', 'The city is breached.', 'Jeremiah 52:5-7'),
    ('Month 5', 'The house and the city are burned. It is the nineteenth year of Nebuchadnezzar, 3707 from creation.', '2 Kings 25:8-10; Jeremiah 52:12-13'),
    ('Month 7', 'Gedaliah, whom he set over those who were left, is killed. They flee to Egypt.', '2 Kings 25:22-26'),
    ('Year 37 of that exile', 'Evil-Merodach, king of Babylon, brings Jehoiachin out of prison.', '2 Kings 25:27-30'),
    ('Not given', 'Belshazzar is killed, and Darius the Mede receives the kingdom.', 'Daniel 5:30-31'),
    ('Year 1 of Darius the Mede', 'Daniel reads of the seventy years in Jeremiah, and he prays for Jerusalem.', 'Daniel 9:1-19'),
    ('Year 1 of Cyrus', 'He sends Israel back. It is 3777 from creation.', 'Ezra 1:1-4')])
SUB('A', 'Seventy Years')
P('Eighteen years before the city burned God said how long it would be:')
Q(S('Jeremiah 25:11-12'))
P('And in the law, before Israel had even come into the land, He had said what the land would do in that time: ' + sq('Then the land will rest, and enjoy its sabbaths', 'Leviticus', 26, 34) + '. The law gave it a sabbath every seventh year (Leviticus 25:2-4). ' +
  sq('All the days of its desolation it kept sabbath, to fulfill seventy years', '2 Chronicles', 36, 21) + '.')
P('Scripture does not say from which day they are counted. It could be from the first year of Nebuchadnezzar, when God said that the nations would serve him (Jeremiah 25:1, 11), or from his nineteenth, when Jerusalem was made desolate (2 Kings 25:8-10; Daniel 9:2). '
  'And in the second year of Darius, after the days of Cyrus, the messenger of Yehvah still speaks of ' + sq('these seventy years', 'Zechariah', 1, 12) + '. Darwin\'s sum counts them from the end of the kings to Cyrus, and so does this page. If they are counted from the '
  'first year of Nebuchadnezzar, every year after them is about eighteen years less.')
SUB('B', 'The Glory Leaves The House')
P('Ezekiel was in Babylon while the house still stood. In the sixth year of the exile God brought him to Jerusalem in visions. In the house of Yehvah he saw women weeping for Tammuz and men bowing down to the Sun (Ezekiel 8:1-16). Then he saw this:')
Q(S('Ezekiel 10:18-19'))
Q(S('Ezekiel 11:22-23', keep=['The Mount of Olives, Acts 1:12']))
P('About five years later the house was burned.')
SUB('C', 'Until He Comes Whose Right It Is')
P('God said to Zedekiah, the last king on the throne of David,')
Q(S('Ezekiel 21:25-27', keep=['עַוָּה (`avvâh) “an overthrow”']))
P('They killed his sons before his eyes and then blinded him, and he was brought to Babylon in bronze chains (2 Kings 25:7). Since then no one of the house of David has sat on that throne. ' +
  sq('For the sons of Israel shall dwell many days without king and without prince', 'Hosea', 3, 4) + '.')
SUB('D', 'Daniel And The Kings Of Babylon')
P('Of the years between, Scripture tells mostly what happened to Daniel and the three who were taken with him. Nebuchadnezzar dreamed of a great image, and Daniel told him what it was: his own kingdom was the head of gold, and others would come after it, until God '
  'sets up one that will never be destroyed (Daniel 2:31-45). The three would not bow down to the image of gold that he set up, and the fire did not hurt them (Daniel 3:1-27). Then God drove the king himself out from men to live with the beasts, until seven times '
  'had passed over him (Daniel 4:28-33). He wrote,')
Q(S('Daniel 4:34-35'))
Q(D('heisholygods', 'iii-daniel-s-testimony', 'This chapter, chapter 4 of Daniel, reveals at the end of the chapter how Nebuchadnezzar turned to the Lord and praised "Him who lives forever and ever" (verse 34).'))
P('Belshazzar knew all this, and he drank wine from the vessels of the house of God (Daniel 5:1-4, 22-23). A hand wrote on the wall, and Daniel read it to him:')
Q(S('Daniel 5:26-28', keep=['פְּרֵס (perês) “divided,”']))
P('In that night he was killed (Daniel 5:30). Under Darius the Mede Daniel was thrown to the lions, and God shut their mouths (Daniel 6:16-23).')

# ------------------------------------------------------------------------------------------------------------ VI
H('VI', 'The Return')
how('orange-', 'not given. It goes from the first year of Cyrus to the twentieth year of Artaxerxes, when Nehemiah was sent, and on past the thirty-second (Ezra 1:1; Nehemiah 2:1; 13:6).', 'The Return')
P('Cyrus had not known God, and God had called him by his name:')
Q(S('Isaiah 45:4'))
Q(S('Ezra 1:1-3'))
Q(D('jews', 'i-lost-tribes', 'Here Cyrus calls for "all His people" to return to the land. "All His people" equals all twelve tribes.'))
table('when', ['When', 'What happened', 'Where'], [
    ('Year 1 of Cyrus', '42,360 go up with Zerubbabel, who is of the house of David, and Jeshua the priest.', 'Ezra 1:1-2:65; Matthew 1:12'),
    ('Month 7', 'They build the altar and offer on it.', 'Ezra 3:1-6'),
    ('The second year', 'They lay the foundation of the house.', 'Ezra 3:8-13'),
    ('Until year 2 of Darius', 'Their adversaries stop the work.', 'Ezra 4:1-5, 24'),
    ('Year 2 of Darius', 'Haggai and Zechariah prophesy, and they build again.', 'Ezra 5:1-2; Haggai 1:1-15; Zechariah 1:1'),
    ('Year 6 of Darius', 'The house is finished on the third day of the last month.', 'Ezra 6:15'),
    ('Years 3 to 12 of Ahasuerus', 'Esther becomes queen, and the Jews are saved from Haman.', 'Esther 1:3; 2:16-17; 3:7; 9:1'),
    ('Year 7 of Artaxerxes', 'Ezra goes up with the law.', 'Ezra 7:6-10'),
    ('Year 20', 'The king gives Nehemiah letters, and he goes up. The wall of Jerusalem is finished in fifty-two days.', 'Nehemiah 2:1-8; 6:15'),
    ('Month 7', 'Ezra reads the law to all the people.', 'Nehemiah 8:1-18'),
    ('Year 32', 'Nehemiah goes back to the king. Later he comes again and sets things right.', 'Nehemiah 13:6-31'),
    ('Not given', 'Malachi prophesies.', 'Malachi 1:1')])
SUB('A', 'All Twelve Tribes')
P('Some say that ten of the tribes were lost. When the house was finished, they offered ' + sq("for all Israel twelve bucks of the goats, according to the number of Israel's tribes", 'Ezra', 6, 17) + '. When the Lord was brought into the temple as a child, a prophetess '
  'was there from Asher, one of the ten (Luke 2:36). Paul spoke of ' + sq('our twelve tribes', 'Acts', 26, 7) + ' as serving God in his own day, and James wrote ' + sq('to the twelve tribes which are in the dispersion', 'James', 1, 1) + '.')
Q(D('jews', 'i-lost-tribes', "Paul here is obviously in some way familiar with the twelve tribes of Israel and speaks of them. He doesn't talk like 10 of them are lost. Neither does James 1:1."))
SUB('B', 'The House Built Again')
P('When the foundation was laid, the old men who had seen the first house wept, and others shouted for joy (Ezra 3:12-13). Then the work stopped until the second year of Darius (Ezra 4:24). God asked them through Haggai whether it was a time to '
  'dwell in paneled houses while His house lay waste (Haggai 1:4), and He stirred up their spirit to build (Haggai 1:14). Then He spoke of the first house too:')
Q(S('Haggai 2:3-4', keep=[]))
P('Scripture tells of no cloud that filled this house. But Malachi wrote, ' + sq('And suddenly the Lord, whom you seek, shall come to his temple', 'Malachi', 3, 1) + '. When Christ was carried into the temple as a child, a man who had been waiting for Him took Him into his '
  'arms and called Him ' + sq('the glory of your people Israel', 'Luke', 2, 32, ref='Luke 2:25-32') + '. What Haggai said next, of a greater glory (Haggai 2:6-9), is in the last part of this series, ' + part('end-times', 'The Timeline Of The End') + '.')
SUB('C', 'Esther')
P('Not all of them went back. In the days of Ahasuerus, who reigned from India to Cush, there were Jews in all his provinces, and Haman had letters sent out to destroy them all in one day (Esther 1:1; 3:8-13). The seed of David was among them '
  '(Matthew 1:12-16). Esther, a Jew, was queen, and Mordecai told her,')
Q(S('Esther 4:14', keep=['“From another place.” The book never names Gods']))
P('On the very day that had been set for it, it was turned the other way, and the Jews ruled over those who hated them (Esther 9:1).')
SUB('D', 'Ezra And Nehemiah')
P('Ezra found that many of the men had taken women from the nations around them, and they put them away (Ezra 9:1-2; 10:1-44).')
Q(D('divorce', 'x-divorce-in-faith', 'The concern expressed is not that they were simply foreign in birth, but that their faith was foreign.'))
P('Nehemiah built the wall while half of his young men held the spears (Nehemiah 4:16-18). When it was up, the people asked to hear the law. They stood while it was read, and they kept the feast of huts as Israel had not done since Joshua (Nehemiah 8:1-6, 17). Then they confessed '
  'the sins of all those years, and they ended their prayer with this:')
Q(S('Nehemiah 9:36-37'))
P('They were in the land again, and they had no king of their own.')
SUB('E', 'Malachi')
P('When Malachi spoke, the house stood again, and the priests despised God\'s name and brought blind, lame and sick animals to His altar (Malachi 1:6-8). God told Israel that He loved them, and they asked in what. He answered that He loved Jacob and hated Esau (Malachi 1:2-3). '
  'But some feared Him:')
Q(S('Malachi 3:16'))

# ------------------------------------------------------------------------------------------------------------ VII
H('VII', 'From Nehemiah To Christ')
how('orange', '483 years, from the letter that Artaxerxes gave to Nehemiah (Nehemiah 2:1-8; Daniel 9:25).', 'From Nehemiah To Christ')
P('While Daniel was praying about the seventy years, Gabriel came to him and told him of seventy sevens (Daniel 9:20-23):')
Q(S('Daniel 9:24-26', keep=['“Sevens” (KJV, NAS, YLT “weeks”)']))
SUB('A', 'Sixty-Nine Sevens')
P('Seven sevens and sixty-two sevens are 483 years. They begin with the word ' + sq('to restore and to build Jerusalem', 'Daniel', 9, 25) + '. God had said of Cyrus that he would build His city (Isaiah 45:13), and in his days the people came back to it (Ezra 2:1; 3:1). But the word that Cyrus sent out was about '
  'the house (Ezra 1:1-4). Asked where the 483 years begin, Darwin answered,')
answer('From the letter given to Nehemiah from Artaxerxes to rebuild Jerusalem (' + r('Nehemiah', 1) + '; ' + r('Daniel', 9, 25) + ').')
P('When men wrote to Artaxerxes that the Jews were building the city and its walls, he had the work stopped: ' + sq('that this city not be built until a decree is set from me', 'Ezra', 4, 21, ref='Ezra 4:11-21') + '. In his twentieth year Nehemiah heard that the wall was broken down and the gates burned '
  '(Nehemiah 1:3). He asked the king to send him to the city of his fathers\' graves, ' + sq('that I may build it', 'Nehemiah', 2, 5) + ', and the king gave him the letters he asked for (Nehemiah 2:1-8).')
P('So anyone who could read Daniel could count the years to the Messiah. The Lord asked the crowds how it was that they did not:')
Q(S('Luke 12:56', keep=['There were many signs to discern the time']))
P('How many years lie between Cyrus and that letter, Scripture does not say. It names the third year of Cyrus (Daniel 10:1), the sixth of Darius (Ezra 6:15), the twelfth of Ahasuerus (Esther 3:7) and the twentieth of Artaxerxes (Nehemiah 2:1), but not how long each of them was king. Darwin\'s sum goes from the seventy years '
  'straight on to the 483, and it comes to 4260 years from creation to Christ. So Christ came later than 4260, by as many years as lie between Cyrus and the letter.')
P('After the sixty-nine sevens the Messiah was cut off. The last seven is still to come, and it is in the last part of this series, ' + part('end-times', 'The Timeline Of The End') + '.')
SUB('B', 'The Kingdoms After Babylon')
P('Daniel was also shown the kingdoms that would rule in those years. Scripture names three of them. Babylon is the first, the head of gold (Daniel 2:38). Then Belshazzar\'s kingdom was given to the Medes and the Persians (Daniel 5:28). In the third year of Cyrus '
  'Daniel was told that there would be three more kings in Persia, and that a fourth would stir up all against Javan (Daniel 11:2). ' + 'Javan is Greece.' + own('Darwin\'s footnote on ' + r('Genesis', 10, 2) + ' gives the places where Javan is translated "Greece."') +
  ' Its first king would break the Medes and Persians, and then his kingdom would be broken into four (Daniel 8:5-8, 20-22; 11:3-4). After that come wars between the kings of the south and of the north (Daniel 11:5-20).')
P('Among these kings Daniel saw one who comes with cunning and flatteries, takes away the daily sacrifice and profanes the holy place (Daniel 8:9-14, 23-25; 11:21-35). He comes out of one of the four kingdoms, ' + sq('in the latter time of their kingdom', 'Daniel', 8, 23)
  + ', and Scripture does not name him. Darwin counts the people who knew God in his days (Daniel 11:32-35) among the believers of this time, as <a href="#the-years-no-book-tells-of">part C</a> below shows. But Gabriel said that the vision was ' + sq('for the time of the end', 'Daniel', 8, 17)
  + ', and the Lord spoke of the abomination in Daniel as still to come (Matthew 24:15). Claude\'s own reading is that what this king did shows what the man of sin will do. ' + part('end-times', 'The Timeline Of The End', 'a-king-before-him') + ' tells the two apart.')
P('Daniel saw a fourth kingdom too, strong as iron (Daniel 2:40; 7:23). Scripture does not name it. When Christ was born, a decree went out from Caesar Augustus to register all the inhabited world (Luke 2:1).')
SUB('C', 'The Years No Book Tells Of')
P('After Nehemiah no book of Scripture tells what happened until the days of Herod (Luke 1:5). One thing that the books on the return do not tell, the Lord told the scribes and Pharisees:')
Q(S('Matthew 23:35', keep=['“Zechariah, son of Berechiah” - Zechariah 1:1, 7']))
P('That is the prophet who spoke in the second year of Darius (Zechariah 1:1).')
P('One custom may come from those years. In the winter the Lord was in Jerusalem at the dedication (John 10:22), and the law has no such feast. In his footnote Darwin says that "according to history" it is for a dedication of the temple told of in the books of Maccabees, and that '
  '"these are not Scripture."')
Q(D('believers', 'ix-from-babylon-to-king-herod-luke-1-5', 'Someone might appeal to the Apocrypha as recording believers for this time, but this is spurious and cannot be trusted (see our report on the Apocrypha). Therefore, once again, we are completely dependent on the Biblical account for any sure information regarding the redeemed.'))
P('Darwin counts eleven godly people named in Scripture from Babylon to Herod. Darius the Mede and Cyrus are the first of them. He adds some without names: those of Malachi 3:16, and ' + DI('believers', 'ix-from-babylon-to-king-herod-luke-1-5',
  'those "who know their God" and "those of understanding" (Daniel 11:32-35, given this passage in Daniel refers to this time period)') + '.')
SUB('D', 'Those Who Were Waiting')
P('The last words of Malachi, which are the last of the Old Testament in our Bibles, look ahead:')
Q(S('Malachi 4:5-6'))
P('Then a messenger stood by Zacharias the priest in the temple and told him that he would have a son, John (Luke 1:8-13), who would go before the Lord ' + sq('in the spirit and power of Elijah, to turn the hearts of the fathers to the children', 'Luke', 1, 17) + '. There were still some who were '
  'waiting. The Holy Spirit had told Simeon, whom Darwin\'s translation calls Sumeon, that he would not see death before he had seen the Christ (Luke 2:25-26). And Anna, the prophetess from Asher, came to Him in the same hour:')
Q(S('Luke 2:38'))
P('With John the time of the law and the prophets came to its end: ' + sq('For all the prophets and the law prophesied until John', 'Matthew', 11, 13) + '. Then ' + sq('the fullness of the time came', 'Galatians', 4, 4) + ', and with it the next part of the timeline, ' +
  part('christ-until-now', 'From Christ Until Now') + '.')

# ------------------------------------------------------------------------------------------------------------ VIII
H('VIII', 'What We Are Not Told')
points('In what year Joshua died, and which of the judges judged at the same time.',
       'How Boaz, Obed and Jesse fill the 366 years from the Jordan to the birth of David. Matthew says that Salmon begot Boaz by Rachab (Matthew 1:5-6), and in his footnote Darwin says that this "could be Rachab the harlot," the one who hid the spies in Jericho.',
       'How old Saul was. Word for word, Scripture says that he was ' + sq('a son of a year in his reign', '1 Samuel', 13, 1) + '.',
       'What the forty years of 2 Samuel 15:7 are counted from. In his footnote Darwin asks, "When did the clock start ticking?"',
       'How the kings of Israel fill all of their years, and why Uzziah is said to begin in the twenty-seventh year of Jeroboam (2 Kings 15:1), when the years of his father would make it about the fifteenth.',
       'How old two of the kings were. Ahaziah was twenty-two in 2 Kings 8:26 and forty-two in 2 Chronicles 22:2, and Jehoiachin was eighteen in 2 Kings 24:8 and eight in 2 Chronicles 36:9.',
       'When Joel, Obadiah, Nahum, Habakkuk and Malachi spoke, except for what their words show. Habakkuk is told that the Chaldeans are coming (Habakkuk 1:6), and when Malachi speaks the house stands again (Malachi 3:10).',
       'From which day the seventy years are counted.',
       'How long Darius the Mede was king (Daniel 5:31; 9:1), and whether his years come before those of Cyrus (Daniel 6:28).',
       'How long the kings of Persia reigned, and so how long it was from Cyrus to Nehemiah, and how many years after creation Christ came.',
       'What Daniel\'s fourth kingdom is called.')

# ------------------------------------------------------------------------------------------------------------ IX
H('IX', 'The Son Of David')
P('When this part of the timeline ends, David\'s throne has been empty for more than five hundred years. Then Gabriel, the same messenger who came to Daniel, is sent to a virgin engaged to a man of the house of David, and he tells her of her Son (Luke 1:26-31):')
Q(S('Luke 1:32-33', keep=['He has always been the son of the Highest', 'Daniel 2:44; 4:3']))
P('After what is quoted at the top of this page, Paul said what it means for us:')
Q(S('Acts 13:38-39', keep=['δικαιοῦται (dikaioutai)']))
P('See ' + A('whatmustido', 'What Must I Do To Be Saved?'))

# ------------------------------------------------------------------------------------------------------------ X
H('X', 'The Passages On Each Part')
P('These lists try to hold every passage of Scripture on each part. Left out are the proverbs, the psalms that say nothing of a time, and the many places that only name one of these men in passing. What the prophets said about the last days is in the lists of ' +
  part('end-times', 'The Timeline Of The End') + '. A passage that speaks of more than one part is in more than one list.')
lists(SLUG, {
    'The Judges': [cite('believers', 'vi-the-time-of-the-judges')],
    'Saul, David And Solomon': [cite('believers', 'vii-the-time-of-david'), cite('solomon'), cite('polygamy', 'iii-david-s-example')],
    'The Kingdom Torn In Two': [cite('believers', 'viii-from-solomon-to-babylon'), cite('twovirginbirths'), cite('deception', 'i-via-satan'), cite('divorce', 'ix-god-s-divorce')],
    'Babylon': [cite('heisholygods', 'iii-daniel-s-testimony'), cite('godislove', 'xii-god-bears-all-things-1-corinthians-13-7')],
    'The Return': [cite('jews', 'i-lost-tribes'), cite('divorce', 'x-divorce-in-faith')],
    'From Nehemiah To Christ': [cite('believers', 'ix-from-babylon-to-king-herod-luke-1-5'), cite('apocrypha')]})

finish(SLUG, 'From The Judges To Christ', 'The Kings, Babylon And The Return', UPDATED, '.when small{display:block;font-weight:400;font-size:15px;color:var(--mute)}')
