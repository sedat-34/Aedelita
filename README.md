# cse101-termproject

By Sedat Arıtürk, Berke Kıroğulları and Güney Berçem 

How to play:

1) Run python main.py in a terminal of your choosing (Python version 3.14+)
2) Ensure the terminal window can enter fullscreen. Some help screens may be unreadable on smaller windows.
3) When the story is being laid out or dialogue is being spoken, press ENTER to proceed in the text.
4) Follow in-game instructions

Credits:

Sedat Arıtürk:
* Room and interaction logic
* Main parser logic:
    * WALK, SCOUT, SOLVE, GET, USE, STATS, INVENTORY, GO, HELP
    * Tying random combat encounters to the parser
* Player logic
* Item logic and behavior
* Game Events logic (Unavoidable boss encounters, narration, etc logic)
* Game Over win and loss logic

Berke Kıroğulları:
* Stat system
* Stat allocation
* Room & item design
* Storyline design
    * rooms storyline
    * enemy text
* Enemy design
* Raw balancing:
    * Raw enemy and item properties
* Manual playtesting

Güney Berçem:
* Combat System
* Enemy/Boss definitions
* Combat parser logic

Claude:
* Dynamic balancing:
    * Item property scaler based on distance from start
    * Strength and vitality modifier based on distance from start
* Round stats cleanly
* Automated playtesting

(c) 2026 ALL RIGHTS RESERVED
