import os
import json

from user_manager import get_user_folder


def save_session(profile_name, session_logs, score,
                 average_speed,
                 performance_rating,
                 difficult_letters):

    history_file = os.path.join(
        get_user_folder(profile_name),
        "history.json"
    )

    if os.path.exists(history_file):

        with open(history_file, "r") as f:
            history = json.load(f)

    else:
        history = []

    history.append({

        "score": score,

        "average_speed": average_speed,

        "performance_rating": performance_rating,

        "difficult_letters": difficult_letters

    })

    with open(history_file, "w") as f:
        json.dump(history, f, indent=4)


def load_history(profile_name):

    history_file = os.path.join(
        get_user_folder(profile_name),
        "history.json"
    )

    if not os.path.exists(history_file):
        return []

    with open(history_file, "r") as f:
        return json.load(f)