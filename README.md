# Mystery-Quest-Flask
![PPTSlide](mystery_quest_splashscreen.jpg)

This is an interactive mystery adventure where players investigate the "death" of a beloved lucky cat. The game will have a web-based interface where the player will make choices that decide the final ending. Using Flask, the project features visual novel-style scenes, sprites, evidence collection, and branching choices that lead to good or bad ending.

AI was used in creating this project. See AI_USAGE.md for details.

## How to Run:
1. download the repository
    - story.json, game.py, game.html, and all static files are the necessary files for the game to run properly.
2. run the game.py file
    - the game uses json and Flask modules, so installation of Flask will be needed.  

## Background and Sprites:
To create the visual novel style, backgrounds and sprites will be used. All backgrounds are free use assets from the ibisPaint X material tool library. All sprites were drawn by me. 

## Possible Future Improvements:
- Add title screen
- Add user input for main character name
- Animations (ex. fade out, fade in, sprite animation, text animation)
- Highlight speaker sprite (darken the sprite not speaking)
- make scenes non-repeatable (after scene plays, remove option to select again)