import json
from flask import Flask, render_template, request # Import render_template and request

app = Flask(__name__)

# Defining the rooms, hopefully can move this section to a separate JSON file later for easier management
rooms = {
    'start': {
        'description': "You are in a dimly lit cave. There's a faint path to the north and a dark hole to the south.",
        'choices': {
            'north': 'forest_edge',
            'south': 'dark_hole'
        }
    },
    'forest_edge': {
        'description': "You emerge from the cave into a dense forest. A faint path leads east, and the cave entrance is behind you.",
        'choices': {
            'east': 'old_ruins',
            'west': 'start'
        }
    },
    'dark_hole': {
        'description': "You bravely venture into the dark hole. It's a dead end! There's nothing but solid rock further in. You must turn back.",
        'choices': {
            'back': 'start'
        }
    },
    'old_ruins': {
        'description': "You discover ancient ruins, overgrown with vines. Sunlight filters through crumbling walls, illuminating a hidden treasure chest! You open it to find untold riches. Congratulations, Adventurer, you've won!",
        'choices': {}
    }
}

@app.route('/')
@app.route('/play/<room_id>') # This new route captures a variable part of the URL: <room_id>
def play_game(room_id='start'): # room_id will be 'start' by default if no <room_id> is in the URL
    # Get the current room's data from our 'rooms' dictionary
    # .get() is safer than direct access (rooms[room_id]) as it returns None if key not found
    current_room = rooms.get(room_id)

    # If the room_id is invalid (doesn't exist in our dictionary)
    if not current_room:
        # We'll redirect the player to the start of the game or show an error
        return render_template(
            'game.html',
            description="You find yourself lost in the void. It seems you've wandered off the path! Try again.",
            choices={'return to start': 'start'}
        )

    # Render the game.html template, passing the room's description and choices
    return render_template(
        'game.html',
        description=current_room['description'],
        choices=current_room['choices']
    )

if __name__ == '__main__':
    app.run(debug=True)