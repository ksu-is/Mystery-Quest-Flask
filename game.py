import json
from flask import Flask, render_template, request # Import render_template and request

app = Flask(__name__)

# Changed code to JSON file, then AI used to code following 2 lines opening JSON file 
with open('story.json', 'r') as file:
    rooms = json.load(file)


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