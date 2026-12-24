"""who sui talks to. (time, sender, text); img:name = assets/s1/chat/name"""
ME='sui'
PICS={'mom':'a_mom.jpg','Marek':'a_marek.jpg','sui':'a_sui.jpg','you':'a_you.jpg'}
YOU=[l.split('|') for l in '''05-02 17:51|you|do we have rice
05-02 17:58|sui|theres half a bag
05-02 17:58|sui|maybe less
05-02 18:03|you|ok getting rice
05-04 12:20|you|a man came about the boiler
05-04 12:20|you|he said "hm" and left
05-04 12:31|sui|did he fix it
05-04 12:31|you|he said hm
05-09 23:14|sui|are you still out
05-09 23:40|you|yeah sorry, last bus
05-09 23:41|sui|ok. door sticks, push it
05-12 08:02|you|you left the hob on
05-12 08:03|sui|nooo
05-12 08:03|sui|sorry
05-12 08:03|you|its fine. eggs look bad though
05-17 15:26|sui|https://www.youtube.com/watch?v=dQw4w9WgXcQ
05-17 15:44|you|no
05-21 19:10|you|working late dont wait
05-21 19:12|sui|ok
05-21 21:55|sui|theres some in the pan
05-28 18:30|you|can you let the plumber in tmrw, 8 to 1
05-28 18:41|sui|8 to 1 is not a time
05-28 18:41|you|i know
05-28 18:42|sui|ok yes
06-02 09:15|you|did you move my charger
06-02 09:16|sui|bathroom
06-02 09:16|you|why
06-02 09:20|sui|dont know
06-05 20:02|sui|you coming home for dinner or
06-05 20:47|you|no sorry. at the office
06-05 20:48|sui|k
06-09 13:07|sui|did you pay the internet
06-09 13:30|you|on friday
06-09 13:30|sui|they sent a letter
06-09 13:52|you|i know. i paid it
06-11 00:01|sui|happy birthday!!
06-11 07:20|you|thank youuu
06-11 12:15|sui|dont look in the fridge
06-11 18:40|you|i opened the fridge
06-11 18:40|you|img:IMG_2019.jpg
06-13 21:40|sui|what time is your train
06-13 21:44|you|9.14
06-13 21:44|sui|ill come with you to the station
06-13 21:51|you|its really early. you dont have to
06-13 22:20|sui|ok
06-14 18:07|you|got here. sat in a field for 40 min
06-14 18:09|sui|lol
06-14 18:09|sui|did you take the red umbrella
06-14 18:30|you|no its behind the door
06-14 18:31|sui|oh. found it
06-14 23:58|you|goodnight sui'''.split('\n')]
def q(s):return [l.split('|') for l in s.strip().split('\n')]
ROOMS=[('mom',True,['mom'],q('''12-20 11:02|sui|not this year, work
12-20 11:30|mom|ok love. there is always a bed
12-24 18:12|mom|merry christmas eve
12-24 18:13|mom|did you eat'''),2),
('kitchen rota',False,['Marek','anja','dave (flat 6)'],q('''12-19 09:11|Marek|bins are thursday this week not friday
12-22 20:40|anja|whose is the fish
12-23 08:15|dave (flat 6)|not mine
12-24 14:03|anja|its been thrown away'''),0),
('Marek',True,['Marek'],q('''12-22 17:20|Marek|you around over xmas?
12-22 19:48|sui|yeah
12-22 19:50|Marek|can you water the big one
12-22 20:31|sui|ok'''),0),
('shifts jan',False,['Priya','tom w','Lena K'],q('''12-18 10:00|Priya|rota for january is up
12-18 10:42|tom w|can anyone swap the 9th
12-21 16:05|Lena K|I can do 9th if you do 16th'''),0),
('landlord',True,['landlord'],q('''12-01 09:00|landlord|Rent received thank you
12-14 12:12|sui|hi, the radiator in the back room is cold again
12-16 08:59|landlord|Have you bled it'''),0),
('pc building / hw help',False,['nullbyte','Kuba','ghost__'],q('''11-29 01:12|Kuba|its the psu. its always the psu
12-09 22:47|sui|it was the psu'''),0),
('saturday football',False,['Kuba','tom w','jj'],q('''10-04 08:51|jj|raining
10-04 08:55|Kuba|off then'''),0),
('you',True,['you'],YOU,0)]
