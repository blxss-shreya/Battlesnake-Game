# Welcome to
# __________         __    __  .__                               __
# \______   \_____ _/  |__/  |_|  |   ____   ______ ____ _____  |  | __ ____
#  |    |  _/\__  \\   __\   __\  | _/ __ \ /  ___//    \\__  \ |  |/ // __ \
#  |    |   \ / __ \|  |  |  | |  |_\  ___/ \___ \|   |  \/ __ \|    <\  ___/
#  |________/(______/__|  |__| |____/\_____>______>___|__(______/__|__\\_____>
#
# This file can be a nice home for your Battlesnake logic and helper functions.
#
# To get you started we've included code to prevent your Battlesnake from moving backwards.
# For more info see docs.battlesnake.com

import random
import typing

from flask.scaffold import F


# info is called when you create your Battlesnake on play.battlesnake.com
# and controls your Battlesnake's appearance
# TIP: If you open your Battlesnake URL in a browser you should see this data
def info() -> typing.Dict:
    print("INFO")

    return {
        "apiversion": "1",
        "author": "J.A.K.S.",  # Battlesnake Username
        "color": "#D90166",  # Colour of Battlesnake
        "head": "ghost",  # Head
        "tail": "comet",  # Tail
    }


# start is called when your Battlesnake begins a game
def start(game_state: typing.Dict):
    print("GAME START")


# end is called when your Battlesnake finishes a game
def end(game_state: typing.Dict):
    print("GAME OVER\n")


# move is called on every turn and returns your next move
# Valid moves are "up", "down", "left", or "right"
# See https://docs.battlesnake.com/api/example-move for available data
def move(game_state: typing.Dict) -> typing.Dict:

    is_move_safe = {"up": True, "down": True, "left": True, "right": True}

    # We've included code to prevent your Battlesnake from moving backwards
    my_head = game_state["you"]["body"][0]  # Coordinates of your head
    my_neck = game_state["you"]["body"][1]  # Coordinates of your "neck"

    if my_neck["x"] < my_head["x"]:  # Neck is left of head, don't move left
        is_move_safe["left"] = False

    elif my_neck["x"] > my_head[
            "x"]:  # Neck is right of head, don't move right
        is_move_safe["right"] = False

    elif my_neck["y"] < my_head["y"]:  # Neck is below head, don't move down
        is_move_safe["down"] = False

    elif my_neck["y"] > my_head["y"]:  # Neck is above head, don't move up
        is_move_safe["up"] = False

    # TODO: Step 1 - Prevent your Battlesnake from moving out of bounds
    board_width = game_state['board']['width']
    board_height = game_state['board']['height']

    if (my_head["x"] == 0):

        #approaching bottom left corner from right side of board
        if (my_head["x"] < my_neck["x"]) and (my_head["y"]
                                              == 0) and (my_neck["y"] == 0):
            is_move_safe["down"] = False
            is_move_safe["left"] = False
            if (is_move_safe["up"] != False):
                is_move_safe["up"] = True
            is_move_safe["right"] = False

            #approaching top left corner from right side of board
        elif (my_head["x"] < my_neck["x"]) and (my_head["y"] == board_height -
                                                1) and (my_neck["y"]
                                                        == board_height - 1):
            is_move_safe["up"] = False
            is_move_safe["right"] = False
            if (is_move_safe["down"] != False):
                is_move_safe["down"] = True
            is_move_safe["left"] = False

        #bottom left corner from the top
        elif (my_head["y"] < my_neck["y"]) and (my_neck["x"] == 0):
            is_move_safe["down"] = False
            is_move_safe["left"] = False
            is_move_safe["up"] = False
            if (is_move_safe["right"] != False):
                is_move_safe["right"] = True

        #top left corner from the bottom
        elif (my_head["y"] > my_neck["y"]) and (my_neck["x"] == 0):
            is_move_safe["up"] = False
            is_move_safe["down"] = False
            is_move_safe["left"] = False
            if (is_move_safe["right"] != False):
                is_move_safe["right"] = True

        else:
            is_move_safe["left"] = False
            if (is_move_safe["up"] != False):
                is_move_safe["up"] = True
            is_move_safe["right"] = False
            if (is_move_safe["down"] != False):
                is_move_safe["down"] = True

    #right side of board
    elif (my_head["x"] == board_width - 1):

        #bottom right corner from the left
        if (my_neck["y"] == 0 and my_head["y"] == 0
                and my_head["x"] > my_neck["x"]):
            is_move_safe["left"] = False
            is_move_safe["down"] = False
            if (is_move_safe["up"] != False):
                is_move_safe["up"] = True
            is_move_safe["right"] = False

        #top right corner from the left
        elif (my_neck["y"] == board_height - 1 and my_head["y"]
              == board_height - 1) and my_head["x"] > my_neck["x"]:
            #moving down from top right corner
            is_move_safe["right"] = False
            is_move_safe["up"] = False
            is_move_safe["left"] = False
            if (is_move_safe["down"] != False):
                is_move_safe["down"] = True

        # going up to top right corner from bottom
        elif (my_neck["y"] < my_head["y"] and my_neck["x"] == board_width - 1):
            if (is_move_safe["left"] != False):
                is_move_safe["left"] = True
            is_move_safe["up"] = False
            is_move_safe["down"] = False
            is_move_safe["right"] = False

        # going down to bottom right corner from top
        elif (my_neck["y"] > my_head["y"] and my_neck["x"] == board_width - 1):
            is_move_safe["right"] = False
            is_move_safe["up"] = False
            is_move_safe["down"] = False
            if (is_move_safe["left"] != False):
                is_move_safe["left"] = True
        else:
            is_move_safe["left"] = False
            if (is_move_safe["down"] != False):
                is_move_safe["down"] = True
            is_move_safe["right"] = False
            if (is_move_safe["up"] != False):
                is_move_safe["up"] = True
    # y = 0
    elif (my_head["y"] == 0):
        is_move_safe["up"] = False
        is_move_safe["down"] = False
        if (is_move_safe["left"] != False):
            is_move_safe["left"] = True
        if (is_move_safe["right"] != False):
            is_move_safe["right"] = True

    # y = board_height-1
    elif (my_head["y"] == board_height - 1):
        is_move_safe["up"] = False
        if (is_move_safe["left"] != False):
            is_move_safe["left"] = True
        if (is_move_safe["right"] != False):
            is_move_safe["right"] = True
        is_move_safe["down"] = False

    safe_moves = []
    safe_moves_dict = {}
    for move, isSafe in is_move_safe.items():
        if isSafe:
            safe_moves.append(move)
            safe_moves_dict.update({move: "True"})

    # TODO: Step 2 - Prevent your Battlesnake from colliding with itself

    my_head = game_state['you']['head']
    my_body = game_state['you']['body']
    otherSnakes = game_state['board']['snakes']
    food = game_state['board']['food']

    listOfSnakeCords = []
    for otherSnake in otherSnakes:
        listOfSnakes = otherSnake['body']
        for dict in listOfSnakes:
            listOfSnakeCords.append(dict)

    print(listOfSnakeCords)

    next_moves = {
        "up": {
            "x": my_head["x"],
            "y": my_head["y"] + 1
        },
        "down": {
            "x": my_head["x"],
            "y": my_head["y"] - 1
        },
        "left": {
            "x": my_head["x"] - 1,
            "y": my_head["y"]
        },
        "right": {
            "x": my_head["x"] + 1,
            "y": my_head["y"]
        }
    }

    # pass to check if borders is safe

    # by default eclude tail from collision checks moves away
    body_to_check = my_body[1:]

    # collision check
    for move, pos in next_moves.items():
        if pos in body_to_check:
            safe_moves_dict[move] = False

    # # TODO: Step 3 - Prevent your Battlesnake from colliding with other Battlesnakes
    for move, pos in next_moves.items():
        if pos in listOfSnakeCords:
            safe_moves_dict[move] = False

    print(safe_moves_dict)

    # Are there any safe moves left?
    safe_moves = []
    for move, isSafe in safe_moves_dict.items():
        if isSafe:
            safe_moves.append(move)

    if len(safe_moves) == 0:
        print(
            f"MOVE {game_state['turn']}: No safe moves detected! Moving down")
        return {"move": "down"}

    #safe_moves = avoid_self_collision(game_state, safe_moves)
    # Choose a random move from the safe ones
    next_move = random.choice(safe_moves)

    # TODO: Step 4 - Move towards food instead of random, to regain health and survive longer
    # food = game_state['board']['food']

    print(f"MOVE {game_state['turn']}: {next_move}")
    return {"move": next_move}


# Start server when `python main.py` is run
if __name__ == "__main__":
    from server import run_server
    run_server({"info": info, "start": start, "move": move, "end": end})
