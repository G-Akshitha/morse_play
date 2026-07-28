# 🧠 MorsePlay
### AI-Based Interactive Game for Morse Code Learning and Cognitive Training

MorsePlay is an AI-powered educational game that helps users learn and practice Morse code through real-time hand gesture recognition and personalized AI feedback. The application combines computer vision, interactive gameplay, and performance analytics to create an engaging learning experience.

The game presents one of the 26 English alphabets randomly on the screen, and the user must perform the corresponding hand gesture in Morse code. The game continues until the user chooses to end the session.
Users can create multiple profiles to track their progress over time and may delete their profiles whenever they wish..

After every game session, the player's performance is analyzed and summarized using a Large Language Model (LLM). The AI Coach considers factors such as:
- Final score
- Average response time
- Fastest and slowest responses
- Frequently practiced letters
- Difficult letters
- Previous session history

Based on these metrics, the LLM (Llama 3.2 1B via Ollama) generates personalized feedback, highlights strengths, identifies areas for improvement, and provides motivational tips for future practice.

Find the demo in the assests folder.
