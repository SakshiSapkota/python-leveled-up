python-leveled-up 🐍
so i was learning python and instead of just reading docs like a normal person, i decided to build stuff. same stuff. over and over. but better each time.
this repo has 8 files. two projects. one brain (barely functioning).


what's in here

there are two projects i built while learning:

student grade analyzer (levels 1–6) — you put in student names and scores, it spits out grades and a report. simple idea, but i rebuilt it 6 times adding something new each time.

expense tracker (levels 7–8) — tracks what you spent money on. by level 8 it literally draws you a chart. i was also kind of unhinged when i wrote the menu options for this one, you'll see.


the levels explained like i'm talking to you

level 1 — students are already written in the code. you just run it and get a report. no thinking required.

level 2 — okay now you type in the students yourself. the program asks, you answer.

level 3 — data actually saves to a file now. close it, open it again, everything's still there. felt like magic honestly.

level 4 — added error handling. meaning if you type "banana" where a number should go, it doesn't explode anymore.

level 5 — gave it a proper menu. add student, see report, delete student, exit. started feeling like a real app.

level 6 — rewrote everything using a class. same features, but the code is way cleaner. this is the OOP moment people talk about.

level 7 — switched projects. expense tracker. applied everything i learned so far into something i'd actually use.

level 8 — added pandas and matplotlib. now it analyzes your spending and shows a bar chart. also the menu in this one is a little unhinged, i was having fun.


how to run

levels 1 to 7, just:

bashpython level-1.py

level 8 needs two extra libraries:

bashpip install pandas matplotlib

python level-8.py

the .json files (students.json, expenses.json) get created automatically when you run the programs. don't worry about them.


if you're also a beginner reading this

go in order. i'm serious. level 6 will make zero sense if you skip to it. but if you go 1 → 2 → 3 you'll actually see why each change was made and it'll click.
