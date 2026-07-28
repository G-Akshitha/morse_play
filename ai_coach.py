from collections import Counter
import ollama
from history_manager import (load_history,save_session)


def generate_feedback(profile_name, session_logs, score):
    """
    Generates personalized feedback using Llama 3.2 1B Instruct.

    Parameters
    ----------
    session_logs : list
        Session performance logs.
    score : int
        Final game score.

    Returns
    -------
    str
        AI-generated feedback.
    """

    if not session_logs:
        return "No gameplay data available."

    # -------------------------
    # Performance Metrics
    # -------------------------

    total_symbols = len(session_logs)

    average_speed = (sum(item["speed"] for item in session_logs) / total_symbols)

    fastest = min(session_logs, key=lambda x: x["speed"])
    slowest = max(session_logs, key=lambda x: x["speed"])

    # -------------------------
    # Performance Rating
    # -------------------------

    if average_speed < 1000:
        performance_rating = "⭐⭐⭐⭐⭐ Excellent"

    elif average_speed < 2000:
        performance_rating = "⭐⭐⭐⭐ Very Good"

    elif average_speed < 3500:
        performance_rating = "⭐⭐⭐ Good"

    elif average_speed < 5000:
        performance_rating = "⭐⭐ Fair"

    else:
        performance_rating = "⭐ Needs Improvement"

    # -------------------------
    # Letters needing practice
    # -------------------------

    slow_letters = sorted(session_logs,key=lambda x: x["speed"],reverse=True)

    difficult_letters = []

    for item in slow_letters:
        if item["letter"] not in difficult_letters:
            difficult_letters.append(item["letter"])

        if len(difficult_letters) == 3:
            break

    # Load previous history
    history = load_history(profile_name)

    previous_session = None

    if history:
        previous_session = history[-1]
    # -------------------------
    # Most practiced letters
    # -------------------------

    practiced_letters = Counter(item["letter"] for item in session_logs).most_common(5)

    letters = ", ".join(f"{letter} ({count})" for letter, count in practiced_letters)
    # -------------------------
    # Previous Session
    # -------------------------

    if previous_session:

        previous_text = f"""
        Previous Session
        ----------------
        Final Score: {previous_session['score']}

        Average Response Time:{previous_session['average_speed']:.2f} ms

        Performance Rating:{previous_session['performance_rating']}

        Letters Needing More Practice:{", ".join(previous_session['difficult_letters'])}
        """

    else:

        previous_text = """
        Previous Session
        ----------------
        No previous session available.
        """

    # -------------------------
    # Prompt
    # -------------------------

    prompt = f"""
        You are an expert AI coach for a Morse Code learning game.
        Analyze the following player statistics.

        Player Statistics
        -----------------
        Final Score: {score}
        Total Symbols Completed: {total_symbols}
        Performance Rating:{performance_rating}
        Average Response Time:{average_speed:.2f} ms
        Fastest Response:
        Letter: {fastest['letter']}
        Time: {fastest['speed']} ms
        Slowest Response:
        Letter: {slowest['letter']}
        Time: {slowest['speed']} ms
        Most Practiced Letters:{letters}
        Letters Needing More Practice:{", ".join(difficult_letters)}{previous_text}

Provide feedback in exactly the following format:

### Overall Performance

### Strengths

### Areas for Improvement

### Personalized Practice Tips

### Motivation

Guidelines:
- Base your feedback ONLY on the information provided.
- If previous session data is available, compare it with the current session.
- Mention whether the score improved, decreased, or stayed the same.
- Mention whether the average response time became faster or slower.
- Mention whether different letters still require practice.
- Do NOT invent previous performance.
- Do NOT mention accuracy or percentages.
- Mention the slowest letter if appropriate.
- Encourage the player with constructive feedback.
- Keep the response under 180 words.

- Base every statement only on the statistics provided.

- If previous session data is available:
  - Compare the current score with the previous score.
  - State whether the average response time improved or became slower.
  - Mention whether the difficult letters changed.

- If no previous session exists, do not mention previous performance.

- Mention the slowest letter only if it is useful for improvement.

- Do NOT mention accuracy, percentages, confidence scores, or any metric that is not provided.

- The Motivation section must be a personalized encouraging message of 2–3 sentences.
  It must NOT repeat these instructions or give generic bullet-point advice.

- Write naturally in complete sentences.

- Keep the total response under 180 words.

Output only the feedback. Do not repeat or quote any part of this prompt.
"""

    try:
        response = ollama.chat(
        model="llama3.2:1b",
        messages=[{"role": "user","content": prompt}])

        # Save the current session AFTER generating feedback
        save_session(profile_name,session_logs,score,average_speed,performance_rating,difficult_letters)

        return response["message"]["content"]

    except Exception as e:

        return f"AI Coach Error: {e}"