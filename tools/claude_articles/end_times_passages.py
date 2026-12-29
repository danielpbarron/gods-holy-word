# The passages of Scripture on each part of the end, for docs/claude/end-times/ (end_times.py): Daniel's ask of 2026-12-26,
# "compile a list of all passages of Scripture pertaining to these events and time periods".
# LISTS: (name of the period, heading, [(what the passages say, the passages), ...])
# The passages are written "Daniel 9:24-26; 12:4, 9-10; Matthew 24:4-8"; every one is checked against docs/data when the page is built.
import json, os, re

LISTS = [
('before', 'Before The Seven Years', [
 ('The kingdoms of the world, one after another', 'Daniel 2:28-43; 7:3-7, 17, 23-24; 8:3-8, 20-22; 11:2-20'),
 ('A king out of those kingdoms who did beforehand what the man of sin will do', 'Daniel 8:9-14, 23-25; 11:21-35'),
 ('Seventy sevens for Israel, and sixty-nine of them past', 'Daniel 9:24-26'),
 ('What comes upon Israel in the latter days', 'Genesis 49:1; Numbers 24:14; Deuteronomy 4:27-31; 31:29; Jeremiah 23:20; 30:24; Daniel 10:14; Hosea 3:4-5'),
 ('The last days have come, with the Son and the pouring out of the spirit', 'Joel 2:28-29; Acts 2:16-18; 1 Corinthians 10:11; Hebrews 1:2; 9:26; 1 Peter 1:20; 1 John 2:18'),
 ('The disciples ask when, and what the sign will be', 'Matthew 24:3; Mark 13:3-4; Luke 21:7'),
 ('False christs, wars, famines, plagues and earthquakes, the beginning of birth pains', 'Matthew 24:4-8; Mark 13:5-8; Luke 21:8-11'),
 ('Believers hated, betrayed and killed', 'Matthew 24:9-10, 13; Mark 13:9-13; Luke 21:12-19'),
 ('Lawlessness grows and love becomes cold', 'Matthew 24:12; 2 Timothy 3:1-9, 13'),
 ('The good news goes to all the nations, and then the end', 'Matthew 24:14; 28:18-20; Mark 13:10'),
 ('False teachers, and people who want them', 'Matthew 24:11; 1 Timothy 4:1-3; 2 Timothy 4:3-4; 2 Peter 2:1-3; Jude 17-19'),
 ('Mockers who ask where His coming is', '2 Peter 3:3-4; Jude 18'),
 ('Riches stored up in the last days', 'James 5:1-6'),
 ('Many antichrists, and lawlessness already at work', '2 Thessalonians 2:7; 1 John 2:18-19; 4:1-3; 2 John 7'),
 ('Few who believe', 'Matthew 7:13-14; Luke 13:23-24; 18:8'),
 ('The wheat and the weeds grow together until the harvest', 'Matthew 13:24-30, 36-40'),
 ('Israel hardened in part, with a remnant saved, until the fullness of the nations comes in', 'Isaiah 6:9-13; 10:22-23; Luke 21:24; Acts 28:25-28; Romans 9:27-29; 11:1-25; 2 Corinthians 3:14-16'),
 ('Elijah sent before the great day', 'Malachi 4:5-6; Matthew 17:10-13; Mark 9:11-13'),
 ('Christ at the right hand of God until the time comes', 'Psalms 110:1; Acts 2:33-35; 3:19-21; Hebrews 1:13; 10:12-13'),
 ('He will come again', 'John 14:1-3; 21:22-23; Acts 1:9-12; Hebrews 9:28; 2 Peter 1:16-19; Revelation 1:4, 8; 4:8; 22:7, 12, 20'),
 ('What His servants do until He comes', 'Matthew 24:45-51; 25:1-30; Mark 13:34-37; Luke 12:35-48; 19:11-27'),
 ('Waiting for Him', 'Romans 13:11-12; 1 Corinthians 1:7-8; 4:5; 5:5; 7:29-31; 11:26; 16:22; 2 Corinthians 1:14; Galatians 5:5; Ephesians 1:13-14; 4:30; Philippians 1:6, 10; 2:16; 3:20; 4:5; Colossians 3:4; '
  '1 Thessalonians 1:10; 2:19; 3:13; 5:23; 1 Timothy 6:14-15; 2 Timothy 1:12, 18; 4:1, 8; Titus 2:11-14; Hebrews 10:23-25, 35-39; James 5:7-9; 1 Peter 1:3-13; 4:5-7, 13, 17-18; 5:1, 4; '
  '1 John 2:28; 3:2-3; Jude 21; Revelation 1:1-3; 2:25; 3:3, 11; 22:6-7, 10-12'),
 ('It seems slow, but it is not late', 'Habakkuk 2:3; Hebrews 10:37; 2 Peter 3:3-9'),
 ('No one knows when', 'Matthew 24:36, 42-44; 25:13; Mark 13:32-33; Luke 12:39-40, 46; Acts 1:6-7'),
 ('Words sealed until the time of the end, and words not sealed', 'Daniel 8:17-19, 26; 12:4, 8-10; Revelation 1:1-3, 19; 22:10'),
]),
('first-half', 'The First Three And A Half Years', [
 ('A covenant confirmed with the many for one seven', 'Daniel 9:27'),
 ('A covenant with death, which may be the same one', 'Isaiah 28:14-18'),
 ('Ten kings, and the little horn who puts down three of them', 'Daniel 7:7-8, 20, 24; Revelation 13:1; 17:12-13'),
 ('A worthless shepherd raised up in the land, who may be the same one', 'Zechariah 11:15-17'),
 ('Held back until his own time', '2 Thessalonians 2:6-7'),
 ('The apostasy, which must come first', '2 Thessalonians 2:3'),
 ('A temple with its daily sacrifice, which must be there by the middle', 'Daniel 9:27; 12:11; Matthew 24:15; 2 Thessalonians 2:4; Revelation 11:1-2'),
 ('Peace and security, and life as usual', 'Matthew 24:37-39; Luke 17:26-30; 21:34-35; 1 Thessalonians 5:3'),
]),
('middle', 'The Middle: The Man Of Sin Is Revealed', [
 ('The sacrifice stopped and the abomination set up', 'Daniel 9:27; 12:11; Matthew 24:15; Mark 13:14'),
 ('A man sits in the temple of God as God', 'Daniel 11:36-39; 2 Thessalonians 2:3-4'),
 ('What he is called, and his number', 'Daniel 7:8; 9:26; 11:36; John 17:12; 2 Thessalonians 2:3, 8; 1 John 2:18; Revelation 13:1, 17-18'),
 ('God sends him, and he comes by the working of Satan', '2 Thessalonians 2:9-12'),
 ('The beast that was, and is not, and comes up out of the abyss', 'Revelation 11:7; 17:8-11'),
 ('Satan thrown down to the earth', 'Daniel 12:1; Revelation 12:7-13'),
 ('Satan gives the beast his power, and the earth worships him', 'Revelation 13:1-8'),
 ('Judea told to flee, and the woman carried into the wilderness', 'Zechariah 14:5; Matthew 24:16-20; Mark 13:14-18; Luke 17:31-33; Revelation 12:6, 13-16'),
 ('Jerusalem taken and trampled by the nations', 'Zechariah 14:1-2; Revelation 11:2'),
]),
('coming', 'The Lord Comes For His Own', [
 ('After the apostasy and the man of sin', '2 Thessalonians 2:1-4'),
 ('As a thief, when no one expects Him', 'Matthew 24:36-44; 25:1-13; Mark 13:32-37; Luke 12:39-40; 21:34-36; 1 Thessalonians 5:1-4; 2 Peter 3:10; Revelation 3:3; 16:15'),
 ('As in the days of Noah and of Lot, who were kept from the judgment', 'Genesis 7:7-23; 19:12-29; Matthew 24:37-39; Luke 17:26-32; 1 Peter 3:20; 2 Peter 2:5-9'),
 ('Every eye sees Him', 'Job 19:25-27; Zechariah 12:10; Luke 17:22-30; Revelation 1:7'),
 ('His feet stand on the Mount of Olives', 'Zechariah 14:3-5; Acts 1:9-12'),
 ('He comes with all His saints', 'Zechariah 14:5; 1 Thessalonians 3:13; 4:14'),
 ('The dead in Christ raised, and the living taken up to meet Him', 'Job 19:25-27; Psalms 17:15; 49:15; Isaiah 26:19; Daniel 12:2; Hosea 13:14; Matthew 22:30; Mark 12:25; Luke 14:14; 20:34-36; '
  'John 5:28-29; 6:39-40, 44, 54; 11:24-26; 14:3; Acts 24:15; 26:6-8; Romans 8:11, 23; '
  '1 Corinthians 6:14; 15:12-23, 35-58; 2 Corinthians 4:14; 5:1-5; Philippians 3:11, 20-21; Colossians 3:4; 1 Thessalonians 4:13-18; Hebrews 11:35, 39-40; 1 John 3:2'),
 ('One taken and one left', 'Matthew 24:40-41; Luke 17:34-37'),
 ('Relief for His own, and tribulation for those who brought tribulation on them', '2 Thessalonians 1:5-10'),
 ('His own not appointed for wrath', 'Isaiah 26:20-21; Zephaniah 2:1-3; Luke 21:36; Romans 5:9; 1 Thessalonians 1:10; 5:4-11; Revelation 3:10'),
 ('The sun darkened, the moon as blood, and men hiding in the rocks', 'Isaiah 2:10-22; Hosea 10:8; Joel 2:30-31; Luke 23:28-31; Acts 2:19-20; Revelation 6:12-17'),
 ('The day of Yehvah begins', 'Isaiah 13:6-9; Joel 1:15; 2:1-2; Amos 5:18-20; Obadiah 15; Zephaniah 1:7, 14-18; Malachi 3:2; 1 Thessalonians 5:2-3'),
]),
('last-half', 'The Last Three And A Half Years', [
 ('How long it is', 'Daniel 7:25; 12:6-7; Revelation 11:2-3; 12:6, 14; 13:5'),
 ('Shortened for the sake of the elect', 'Matthew 24:22; Mark 13:20'),
 ('Tribulation such as has never been', 'Jeremiah 30:4-7; Daniel 12:1; Joel 2:2; Matthew 24:21-22; Mark 13:19; Revelation 7:14'),
 ('The anger of God upon the whole earth', 'Isaiah 13:9-13; 24:1-20; 26:20-21; 28:22; Jeremiah 25:29-33; Zephaniah 1:2-3, 14-18; Malachi 4:1; Revelation 14:6-7; 15:1'),
 ('The earth broken until no one would know it', 'Psalms 46:2-3, 6; Isaiah 13:13; 24:1-6, 18-20; Nahum 1:5; Revelation 6:14; 8:7-11; 16:3-4, 18-20'),
 ('The day of Yehvah, spoken first of a judgment near at hand', 'Jeremiah 46:10; Ezekiel 7:5-19; 30:3; Joel 1:13-20'),
 ('Few people left', 'Isaiah 4:1; 13:12; 24:6; Revelation 6:8; 9:15, 18'),
 ('The throne in heaven, and the lamb who is worthy to open the book', 'Revelation 4; 5'),
 ('The seven seals', 'Revelation 6; 8:1'),
 ('The seven trumpets', 'Joel 2:1-11; Revelation 8:2-13; 9; 10; 11:14-19'),
 ('The seven bowls', 'Revelation 15; 16'),
 ('The beast, the false prophet, the image and the mark', 'Daniel 7:7-8, 19-25; 11:36-45; Revelation 13; 14:9-11; 16:2; 17:7-17; 19:20'),
 ('Signs and wonders, and the lie believed', 'Matthew 24:23-26; Mark 13:21-23; 2 Thessalonians 2:9-12; Revelation 13:13-14; 16:13-14'),
 ('The saints killed', 'Daniel 7:21, 25; Revelation 6:9-11; 12:17; 13:7, 10, 15; 14:12-13; 16:6; 17:6; 18:24; 20:4'),
 ('A great crowd saved out of it', 'Joel 2:32; Acts 2:21; Revelation 7:9-17; 12:11; 15:2-4'),
 ('The 144,000 of Israel', 'Revelation 7:1-8; 9:4; 14:1-5'),
 ('Israel turns to Him and is saved', 'Deuteronomy 4:30-31; Psalms 130:7-8; Isaiah 45:17; 59:20-21; Jeremiah 30:7; Hosea 3:5; 5:15; 6:1-3; Zechariah 3:9; 12:10-14; 13:1, 8-9; Romans 11:12, 15, 23-32'),
 ('The two witnesses', 'Zechariah 4:2-3, 11-14; Revelation 11:3-13'),
 ('Those who understand', 'Daniel 12:10'),
 ('Babylon burned', 'Isaiah 13:19-22; 21:9; 47; Jeremiah 50; 51; Revelation 14:8; 16:19; 17; 18; 19:1-4'),
 ('The rest do not repent', 'Revelation 9:20-21; 16:9, 11, 21'),
]),
('battle', 'The Battle At The End Of The Seven Years', [
 ('When these things are seen, He is at the doors', 'Matthew 24:32-34; Mark 13:28-30; Luke 21:28-32'),
 ('The kings gathered to war', 'Psalms 2:1-3; Joel 3:2, 9-14; Micah 4:11-12; Zephaniah 3:8; Zechariah 12:2-3; Revelation 16:12-16; 17:12-14; 19:19'),
 ('The powers of the heavens shaken', 'Isaiah 24:21-23; 34:4; Joel 3:15-16; Haggai 2:6-7, 21-22; Zechariah 14:6-7; Matthew 24:29; Mark 13:24-25; Luke 21:25-26; Hebrews 12:26-27'),
 ('The wedding of the lamb', 'Matthew 22:1-14; 2 Corinthians 11:2; Ephesians 5:25-32; Revelation 19:5-10'),
 ('He comes on the clouds in glory', 'Psalms 50:1-6; 96:13; 98:9; Isaiah 40:5, 10; Daniel 7:13-14; Matthew 16:27; 24:27-28, 30; 26:64; Mark 8:38; 13:26; 14:62; Luke 9:26; 21:27'),
 ('His armies with Him', 'Jude 14-15; Revelation 17:14; 19:11-16'),
 ('He treads the winepress', 'Isaiah 63:1-6; Joel 3:13; Revelation 14:14-20; 19:13-15'),
 ('The Ancient of days sits, and the beast is judged', 'Daniel 7:9-12, 22, 26'),
 ('The man of sin destroyed', 'Isaiah 11:4; Daniel 7:11, 26; 9:27; 11:45; 2 Thessalonians 2:8; Revelation 19:20'),
 ('The armies killed', 'Psalms 110:5-7; Isaiah 34:1-8; 66:15-16; Zechariah 14:12-15; Revelation 19:17-18, 21'),
 ('He fights for Jerusalem and Judah', 'Psalms 46:4-9; 48:4-8; 76; 83; Isaiah 17:12-14; 29:1-8; 30:27-33; 31:4-9; Jeremiah 30:8, 11, 16-17; Joel 3:16; Micah 4:11-13; 5:5-9, 15; '
  'Zechariah 9:13-16; 10:3-5; 12:1-9; 14:12-14'),
 ('The kingdoms of the world broken and given to Christ', 'Daniel 2:34-35, 44-45; 7:26-27; Haggai 2:21-22; Revelation 11:15-18'),
 ('Songs and sayings of His vengeance', 'Numbers 24:17-19; Deuteronomy 32:36-43; 1 Samuel 2:10; Psalms 2:4-9; 9:5-8, 15-20; 21:8-12; 45:3-5; 58:10-11; 68:20-23; 75:2-10; 97:1-7; 149:6-9; '
  'Isaiah 27:1; 35:4; 42:13-17; 59:15-20; 61:2; 64:1-3; 66:5-6; Jeremiah 23:19-20; 25:30-33; 30:23-24; Obadiah 15-21; Habakkuk 3:3-16; Malachi 4:1-3'),
 ('The vengeance His people cry out for', 'Psalms 94; Luke 18:7-8; Revelation 6:9-11; 18:20; 19:2'),
 ('The seventy sevens end, and what they were for is done', 'Daniel 9:24'),
]),
('cleanup', 'The Cleanup', [
 ('The beast and the false prophet thrown into the lake of fire', 'Daniel 7:11; Revelation 19:20'),
 ('The birds eat the slain', 'Revelation 19:17-18, 21'),
 ('Satan bound and shut in the abyss', 'Isaiah 24:21-22; Revelation 20:1-3'),
 ('Those beheaded under the beast raised to reign', 'Revelation 20:4-6'),
 ('The nations judged', 'Joel 3:1-8, 12; Matthew 25:31-46'),
 ('Everything that offends gathered out of His kingdom', 'Isaiah 1:24-28; 65:11-15; Ezekiel 20:33-39; 34:17-22; Amos 9:9-10; Zephaniah 3:11-13; Malachi 3:2-5, 16-18; Matthew 3:12; 13:41-43, 47-50; Luke 19:27'),
 ('His servants rewarded', 'Isaiah 40:10; 62:11; Matthew 16:27; 25:19-23; Luke 19:15-19; 1 Corinthians 3:8-15; 4:5; 9:25; 2 Timothy 4:8; James 1:12; 1 Peter 5:4; Revelation 2:10; 11:18; 22:12'),
 ('The elect gathered from the four winds', 'Isaiah 27:12-13; Matthew 24:31; Mark 13:27'),
 ('Israel brought home', 'Psalms 14:7; 53:6; 106:47; 147:2; Isaiah 10:20-23; 11:11-16; 14:1-3; 43:5-7; 49:8-26; 56:8; 60:4, 9; 66:18-21; Jeremiah 3:14-18; 16:14-15; 23:3-8; 30:10-11, 18; '
  '31:7-14; 32:37; 46:27-28; 50:4-5, 19-20; Ezekiel 11:17-20; 20:40-44; 28:25-26; 34:11-16; 36:22-38; 37:1-14, 21-23; 39:25-29; Hosea 1:10-11; 11:9-11; Joel 3:1; Amos 9:14-15; '
  'Micah 2:12-13; 4:6-7; 7:11-17; Zephaniah 3:18-20; Zechariah 8:7-8; 10:6-12; Romans 11:26-27'),
 ('Jerusalem washed, and the idols and false prophets put away', 'Isaiah 4:3-4; Ezekiel 36:25; 37:23; Micah 5:10-14; Zechariah 13:1-6'),
 ('Days counted past the 1,260', 'Daniel 12:11-13'),
]),
('thousand-years', 'The Thousand Years', [
 ('How long it is', 'Revelation 20:2-7'),
 ('New heavens and a new earth, the first time', 'Isaiah 65:17-25; 66:22-23'),
 ('Yehvah is King over all the earth', 'Psalms 2:6-12; 22:27-31; 24:7-10; 46:10; 47; 66:4; 67; 72; 82:8; 96; 97; 98; 99; 102:12-22; 138:4-5; 145:10-13; '
  'Isaiah 2:2-4; 24:23; 25:9; 28:5-6; 33:17-22; 40:9-11; 42:4; 51:4-5; 52:7-10; Daniel 2:35, 44; 7:14, 27; Obadiah 21; Micah 4:1-8; Zephaniah 3:15; '
  'Zechariah 2:10-13; 9:10; 14:9; Revelation 2:26-27; 11:15; 12:5'),
 ('The Son on the throne of David', 'Genesis 49:10; Numbers 24:17-19; 2 Samuel 7:12-16; 23:5; 1 Chronicles 17:11-14; Psalms 89:19-37; 132:11-18; Isaiah 9:6-7; 11:1-5, 10; 16:5; 55:3-5; '
  'Jeremiah 23:5-6; 33:14-26; Ezekiel 17:22-24; 21:26-27; Amos 9:11-12; Micah 5:2-4; Zechariah 3:8; 6:12-13; Luke 1:32-33, 68-75; Acts 2:30; 15:14-18; Romans 15:12'),
 ('David himself raised up to rule Israel', 'Jeremiah 30:9; Ezekiel 34:23-24; 37:24-25; Hosea 3:5'),
 ('The saints reign with Him', 'Psalms 45:16; 49:14; 149:5-9; Isaiah 32:1; Daniel 7:18, 22, 27; Matthew 19:28-30; 20:20-23; 25:21-23; Mark 10:35-40; Luke 12:32; 19:17-19; 22:28-30; 1 Corinthians 6:2-3; '
  '2 Timothy 2:12; Revelation 2:26-27; 3:21; 5:10; 20:4-6'),
 ('The temple, its priests and its offerings', 'Isaiah 56:3-8; 60:7, 13; 66:20-21; Ezekiel 20:40-41; 37:26-28; 40-48; Haggai 2:7-9; Zechariah 6:12-15; 14:20-21; Malachi 3:3-4'),
 ('The nations come up to worship', 'Psalms 68:29-32; 86:9; Isaiah 2:2-3; 18:7; 19:18-25; 42:10-12; 45:14, 22-25; 49:7, 22-23; 60:3-14; 66:18-23; Jeremiah 3:17; 16:19-21; Zephaniah 2:11; 3:9-10; Zechariah 2:11; 8:20-23; 14:16-19; Malachi 1:11'),
 ('Nations once judged brought back', 'Isaiah 19:21-25; Jeremiah 12:14-17; 48:47; 49:6, 39'),
 ('Lands laid waste', 'Isaiah 13:19-22; 34:9-17; Jeremiah 50:39-40; 51:26, 43, 62; Ezekiel 35:9, 14-15; Joel 3:19'),
 ('War ends', 'Psalms 46:9; 72:7; Isaiah 2:4; 9:5-7; 32:16-18; Hosea 2:18; Micah 4:3-4; Zechariah 3:10; 9:8, 10'),
 ('Israel dwells securely', 'Isaiah 32:18; 33:20; 54:14-17; 60:18; Jeremiah 23:6; 30:10; 32:37; 33:16; 46:27; Ezekiel 28:26; 34:25-28; 38:8, 11, 14; 39:26; Hosea 2:18; Micah 4:4; Zephaniah 3:13; Zechariah 2:4-5; 14:11'),
 ('The animals at peace', 'Isaiah 11:6-9; 65:25; Ezekiel 34:25, 28; Hosea 2:18'),
 ('The earth full of the knowledge of Yehvah', 'Isaiah 11:9; 25:7; 29:18-24; 32:3-5; 65:16; Jeremiah 31:33-34; Habakkuk 2:14'),
 ('The land fruitful and the desert in flower', 'Psalms 67:6; 72:16; 85:9-13; Isaiah 29:17; 30:23-26; 32:15; 35; 41:17-20; 51:3; 55:12-13; Ezekiel 34:26-27; 36:8-12, 29-30, 35; Joel 2:18-27; Amos 9:13; '
  'Zechariah 9:17'),
 ('Living water from Jerusalem', 'Ezekiel 47:1-12; Joel 3:18; Zechariah 14:8'),
 ('Jerusalem the joy of the earth', 'Psalms 48; 69:35-36; 87; 102:13-16; Isaiah 4:2-6; 12; 26:1-6; 33:20-24; 51:11; 52:1-10; 54; 60; 62; 66:10-14; Jeremiah 3:17; 31:38-40; 33:16; Ezekiel 48:30-35; '
  'Joel 3:17, 20-21; Zephaniah 3:14-17; Zechariah 2:4-5; 8:3-8; 14:10-11'),
 ('Israel one nation in its own land, under the new covenant', 'Isaiah 27:6; 30:18-22; 44:1-5; 59:21; 60:21; 61:4-11; 65:9-10; 66:7-9; Jeremiah 30:18-22; 31:1-6, 31-37; 32:37-41; 50:20; Ezekiel 16:60-63; '
  '34:25-31; 36:26-38; 37:15-28; 47:13-23; 48; Hosea 2:14-23; 14:4-7; Joel 2:26-27; Amos 9:15; Obadiah 17-20; Micah 7:18-20; Zephaniah 3:11-13; Zechariah 8:7-8; Hebrews 8:8-12'),
 ('The meek inherit the earth, and the wicked are cut off from it', 'Psalms 10:16-18; 37:9-11, 20, 22, 29, 34, 38; 104:35; Proverbs 2:21-22; 10:30; Matthew 5:5'),
 ('The righteous shine in the kingdom', 'Daniel 12:3; Matthew 13:43'),
 ('At the table with Abraham, Isaac and Jacob', 'Isaiah 25:6-8; Matthew 8:11-12; 26:29; Mark 14:25; Luke 13:28-30; 22:15-18, 29-30'),
 ('The creation set free', 'Matthew 19:28; Acts 3:21; Romans 8:18-23'),
 ('Marrying, children and long life, and yet still sin and death', 'Isaiah 65:20-24; Ezekiel 44:22-27; 47:22; Zechariah 8:4-5; 14:17-19; 1 Corinthians 15:25-26'),
 ('Everything put under His feet', 'Psalms 8:6; 110:1-4; 1 Corinthians 15:24-28; Hebrews 2:5-8'),
 ('Prayed for, and asked about', 'Matthew 6:10; Luke 11:2; 23:42; Acts 1:6'),
]),
('final-battle', 'The Final Battle', [
 ('Satan let out of his prison for a little time', 'Revelation 20:3, 7'),
 ('He deceives the nations, and they surround the beloved city', 'Revelation 20:8-9'),
 ('God brings Gog, of the land of Magog, against His people', 'Ezekiel 38:1-9, 14-17; 39:1-2'),
 ('Israel dwells securely, and Gog devises a bad plan', 'Ezekiel 38:8, 10-14'),
 ('Fire from God devours them', 'Ezekiel 38:18-23; 39:3-6; Revelation 20:9'),
 ('The birds and the beasts eat the slain', 'Ezekiel 39:4, 17-20'),
 ('Weapons burned for seven years, and the dead buried for seven months', 'Ezekiel 39:9-16'),
 ('The nations know that He is Yehvah', 'Ezekiel 38:16, 23; 39:6-8, 21-24'),
 ('Satan thrown into the lake of fire', 'Genesis 3:15; Matthew 25:41; Romans 16:20; Revelation 20:10'),
]),
('throne', 'The Burning, And The Great White Throne', [
 ('The heavens and the earth pass away', 'Job 14:12; Psalms 102:25-27; Isaiah 51:6; Matthew 5:18; 24:35; Mark 13:31; Luke 21:33; Hebrews 1:10-12; 2 Peter 3:7, 10-12; 1 John 2:17; Revelation 20:11; 21:1'),
 ('The rest of the dead raised', 'Daniel 12:2; John 5:28-29; Acts 24:15; Hebrews 6:2; Revelation 20:5, 12-13'),
 ('The great white throne', 'Revelation 20:11-15'),
 ('The day of judgment', 'Matthew 7:21-23; 10:15; 11:22-24; 12:36-37, 41-42; Mark 6:11; Luke 10:12-15; 11:31-32; John 12:48; Acts 17:30-31; 24:25; Romans 2:5-16; Hebrews 9:27; 10:26-31; 2 Peter 2:4, 9; 3:7; 1 John 4:17; Jude 6'),
 ('Nothing hidden', 'Ecclesiastes 12:14; Matthew 10:26; Mark 4:22; Luke 8:17; 12:2-3; Romans 2:16'),
 ('Everyone paid according to his work', 'Psalms 62:12; Ecclesiastes 3:17; 11:9; Romans 2:6; 14:10-12; 2 Corinthians 5:10; Galatians 6:7-9; Colossians 3:24-25; 1 Peter 1:17; 4:5; Revelation 20:12-13; 22:12'),
 ('Christ is the judge', 'John 5:21-30; Acts 10:42; 17:31; Romans 2:16; 2 Timothy 4:1'),
 ('Every knee bows', 'Isaiah 45:23; Romans 14:11; Philippians 2:9-11'),
 ('The wicked put away', 'Psalms 1:5-6; 9:17; 11:6; Revelation 20:15; 21:8'),
 ('Death itself destroyed', '1 Corinthians 15:26; Revelation 20:14; 21:4'),
]),
('eternity', 'Eternity', [
 ('New heavens and a new earth, the second time', '2 Peter 3:13; Revelation 21:1, 5'),
 ('The New Jerusalem', 'Galatians 4:25-26; Hebrews 11:10, 16; 12:22-24; 13:14; Revelation 3:12; 21:2, 9-27; 22:1-5, 14'),
 ('God dwells with men', 'Revelation 21:3, 22-23; 22:3'),
 ('No more death, mourning, night or curse', 'Revelation 2:11; 21:4, 25; 22:3, 5'),
 ('His servants see His face', 'Psalms 17:15; Matthew 5:8; John 17:24; 1 Corinthians 13:9-12; 1 John 3:2; Revelation 22:4'),
 ('Everlasting life and joy', 'Psalms 16:9-11; Daniel 12:2-3; Matthew 13:43; 19:29; 22:30; 25:46; Mark 10:30; 12:25; Luke 18:29-30; 20:34-36; John 14:2-3; Romans 2:7; 2 Corinthians 4:17-18; 5:1; Ephesians 2:7; '
  '1 Thessalonians 4:17; 1 Peter 1:4; 5:10; Revelation 2:7, 17; 3:5; 21:6-7; 22:14'),
 ('He reigns forever, and His servants with Him', 'Exodus 15:18; Psalms 45:6; 146:10; Daniel 7:14, 18; Micah 4:7; Luke 1:33; 2 Timothy 4:18; Hebrews 1:8; 12:28; 2 Peter 1:11; Revelation 11:15; 22:5'),
 ('The kingdom given to the Father, and God all things in all', '1 Corinthians 15:24, 28; Ephesians 1:9-10'),
 ('Those who do not enter', '1 Corinthians 6:9-10; Galatians 5:19-21; Ephesians 5:5-6; Revelation 21:8, 27; 22:15, 18-19'),
 ('Everlasting punishment', 'Isaiah 66:24; Daniel 12:2; Matthew 5:22, 29-30; 8:12; 10:28; 13:42, 50; 18:8-9; 22:13; 23:33; 24:51; 25:30, 41, 46; Mark 9:43-48; Luke 12:5; 13:28; 2 Thessalonians 1:9; 2 Peter 2:17; Jude 7, 13; Revelation 14:10-11; 19:3; 20:10, 15; 21:8'),
]),
]

BOOKS = ('Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|1 Chronicles|2 Chronicles|Ezra|Nehemiah|Esther|Job|Psalms|Proverbs|Ecclesiastes|'
         'Song of Songs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|'
         '1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation').split('|')
ONE = {'Obadiah', 'Philemon', '2 John', '3 John', 'Jude'}
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'data')
_verses = {}


def slug(book): return book.lower().replace(' ', '-')


def verses(book):
    """{chapter: the numbers of its verses}, from docs/data."""
    if book not in _verses:
        d = json.load(open(f'{DATA}/{slug(book)}.json', encoding='utf-8'))
        _verses[book] = {c['n']: {int(v) for v in re.findall(r'<span class="v" id="v(\d+)">', json.dumps(c['paras'], ensure_ascii=False).replace('\\"', '"'))} for c in d['chapters']}
    return _verses[book]


def parse(spec):
    """[(book, chapter, first, last), ...] in the order written; first and last are None for a whole chapter."""
    out, book = [], None
    for part in spec.split(';'):
        part = part.strip()
        b = next((x for x in sorted(BOOKS, key=len, reverse=True) if part.startswith(x + ' ')), None)
        if b: book, part = b, part[len(b) + 1:]
        assert book, spec
        order = BOOKS.index(book)
        assert not out or BOOKS.index(out[-1][0]) <= order, f'books out of order: {spec}'
        if book in ONE and ':' not in part: part = '1:' + part
        if ':' not in part:   # a chapter, or a range of them
            m = re.fullmatch(r'(\d+)(?:-(\d+))?', part); assert m, (spec, part)
            for c in {int(m.group(1)), int(m.group(2) or m.group(1))}: assert c in verses(book), (book, c)
            out.append((book, int(m.group(1)), None, int(m.group(2)) if m.group(2) else None)); continue
        c, vs = part.split(':'); c = int(c)
        for v in vs.split(','):
            m = re.fullmatch(r'(\d+)(?:-(\d+))?', v.strip()); assert m, (spec, part)
            a, z = int(m.group(1)), int(m.group(2) or m.group(1))
            assert a <= z and {a, z} <= verses(book)[c], f'no such verse: {book} {c}:{v}'
            out.append((book, c, a, z))
    return out


def html(spec):
    """The passages as links: "Daniel 9:24-26; 12:4, 9-10; Matthew 24:4-8"."""
    out, last = '', None
    for book, c, a, z in parse(spec):
        one, first = book in ONE, not last or last[0] != book
        where = f'{slug(book)}-{c}' + (f'-{a}' if a else '')
        if a: text = ('' if last and not first and last[1] == c and last[2] else ('' if one else f'{c}:')) + (f'{a}-{z}' if z > a else f'{a}')
        else: text = f'{c}-{z}' if z else f'{c}'
        sep = '' if not last else ', ' if not first and last[1] == c and a and last[2] else '; '
        out += sep + f'<a class="ref" href="../../#{where}">{book + " " if first else ""}{text}</a>'
        last = (book, c, a)
    return out


if __name__ == '__main__':   # a count, and the text of the passages of one period: python3 end_times_passages.py battle
    import sys
    n = {x for _, _, rows in LISTS for _, spec in rows for x in parse(spec)}
    print(len(n), 'passages in', sum(len(r) for _, _, r in LISTS), 'lines')
