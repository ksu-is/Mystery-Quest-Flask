import json
from flask import Flask, render_template, request # Import render_template and request

app = Flask(__name__)

# Load scenes from JSON file
with open('story.json', 'r', encoding='utf-8') as file:
    scenes = json.load(file)

# Function to return background and sprites for a given line index from JSON data.
def play_art(lines, index):
    background = None
    sprites = []
    for line in lines[:index + 1]:
        if 'background' in line:
            background = line['background']
        if 'sprites' in line:
            sprites = list(line['sprites'])
        if 'add_sprites' in line:
            sprites += line['add_sprites']
    return background, sprites   

@app.route('/')
@app.route('/play/<scene_id>') # This new route captures a variable part of the URL: <scene_id>
@app.route('/play/<scene_id>/<int:line_index>') # This new route captures a variable part of the URL: <scene_id> and <line_index> (AI Generated code)
def play_game(scene_id='scene_1', line_index=0): # scene_id will be 'scene_1' by default if no <scene_id> is in the URL
    current_scene = scenes.get(scene_id)

    # If the scene_id is invalid (doesn't exist in our dictionary)
    if not current_scene:
        # Redirect the player to the start of the game or show an error
        return render_template(
            'game.html',
            text="You find yourself lost in the haze of classwork. It seems you've lost the plot! Try again.",
            choices={'Return to Start': 'scene_1'},
        )

    # Getting the current line of dialogue or text from JSON (AI Generated code)
    lines = current_scene.get('lines') or [{}]
    line_index = min(line_index, len(lines) - 1)  # Ensure we don't go out of bounds
    is_last = line_index == len(lines) - 1
    line = lines[line_index]
    background, sprites = play_art(lines, line_index)

    # Render the game.html template, passing the scene data.
    return render_template(
        'game.html',
        scene_id = scene_id,
        speaker = line.get('speaker'),
        text = line.get('text', ''),
        background = background,
        sprites = sprites,
        # (AI Generated code below) Passes to the next line index, prompt, choices, and scene data in the template.
        next_line= None if is_last else line_index + 1,
        prompt = current_scene.get('prompt') if is_last else None,
        choices = current_scene.get('choices', {}) if is_last else {},
        next_scene = current_scene.get('next') if is_last else None
    )

if __name__ == '__main__':
    app.run(debug=True)