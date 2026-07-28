
import pygame
import cv2
import random
import time

from engine import HandStructureEngine
from chords import get_character, CHORD_MAP

'''
def start_game(profile_name):
    # Initializing Pygame
    pygame.init()

    WIDTH, HEIGHT = 900, 650
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("🧠 MorsePlay: An AI-Based Interactive Game for Morse Code Learning and Cognitive Training")
    clock = pygame.time.Clock()

    # Colors
    BG_COLOR = (20, 22, 30)
    CARD_COLOR = (32, 36, 50)
    TEXT_WHITE = (240, 242, 250)
    CYAN_GLOW = (0, 230, 255)
    GREEN_SUCCESS = (50, 255, 130)

    # Fonts
    FONT_CHAR = pygame.font.SysFont("helvetica", 90, bold=True)
    FONT_HUD = pygame.font.SysFont("helvetica", 28, bold=True)
    FONT_DATA = pygame.font.SysFont("courier", 20)

    # End Game Button
    BUTTON_WIDTH = 150
    BUTTON_HEIGHT = 50

    end_button = pygame.Rect(WIDTH - BUTTON_WIDTH - 30,30,BUTTON_WIDTH,BUTTON_HEIGHT)

    BUTTON_RED = (220, 50, 50)
    BUTTON_HOVER = (255, 80, 80)

    FONT_BUTTON = pygame.font.SysFont("helvetica", 24, bold=True)

    # Camera and Hand Engine
    cap = cv2.VideoCapture(0)
    cv_engine = HandStructureEngine()

    # Game Variables
    score = 0
    current_target_letter = ""
    current_target_chord = ()
    stopwatch_start = 0.0
    session_performance_logs = []

    # Challenge Generator
    def generate_next_challenge():
        nonlocal current_target_letter
        nonlocal current_target_chord
        nonlocal stopwatch_start

        while True:
            current_target_chord = random.choice(list(CHORD_MAP.keys()))
            current_target_letter = CHORD_MAP[current_target_chord]

            if current_target_letter not in ["SPACE", "DELETE"]:
                break

        stopwatch_start = time.perf_counter()

    # Generating first challenge
    generate_next_challenge()

    # -----------------------------
    # Main Game Loop
    # -----------------------------
    is_running = True

    while is_running and cap.isOpened():
        screen.fill(BG_COLOR)

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if end_button.collidepoint(event.pos):
                    is_running = False

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        # Detect hand chord
        live_user_chord = cv_engine.get_finger_states(frame)
        live_decoded_char = get_character(live_user_chord)

        # Correct gesture
        if live_user_chord == current_target_chord:
            stopwatch_stop = time.perf_counter()
            latency_delta_ms = int((stopwatch_stop - stopwatch_start) * 1000)
            score += 10

            session_performance_logs.append(
                {
                    "letter": current_target_letter,
                    "detected": live_decoded_char,
                    "correct": True,
                    "speed": latency_delta_ms,
                    "score": score,
                    "timestamp": time.time()
                }
            )

            generate_next_challenge()

        # Draw challenge card
        pygame.draw.rect(screen,CARD_COLOR,(WIDTH // 2 - 110, 80, 220, 220),border_radius=20,)
        pygame.draw.rect(screen,CYAN_GLOW,(WIDTH // 2 - 110, 80, 220, 220),width=3,border_radius=20,)
        text_surface = FONT_CHAR.render(current_target_letter,True,CYAN_GLOW,)
        screen.blit(text_surface,(WIDTH // 2 - text_surface.get_width() // 2,130,),)
        hint_surface = FONT_DATA.render(f"Target Chord: {list(current_target_chord)}",True,TEXT_WHITE,)
        screen.blit(hint_surface,(WIDTH // 2 - hint_surface.get_width() // 2,320,),)
        matrix_surface = FONT_HUD.render(f"Your Hand Matrix: {list(live_user_chord)}",True,TEXT_WHITE,)
        screen.blit(matrix_surface,(WIDTH // 2 - matrix_surface.get_width() // 2,420,),)

        if live_decoded_char:
            output_surface = FONT_HUD.render(f"Decoded Input: {live_decoded_char}",True,GREEN_SUCCESS,)
            screen.blit(output_surface,(WIDTH // 2 - output_surface.get_width() // 2,475,),)

        score_surface = FONT_HUD.render(f"SCORE: {score}",True,GREEN_SUCCESS,)
        screen.blit(score_surface, (40, 40))
        # Drawing End Game Button
        mouse_pos = pygame.mouse.get_pos()
        button_color = BUTTON_HOVER if end_button.collidepoint(mouse_pos) else BUTTON_RED
        pygame.draw.rect(screen,button_color,end_button,border_radius=10)
        button_text = FONT_BUTTON.render("End Game",True,(255, 255, 255))
        text_rect = button_text.get_rect(center=end_button.center)
        screen.blit(button_text, text_rect)
            
        pygame.display.flip()
        clock.tick(30)

        
    # Clean Up
    cap.release()
    pygame.quit()

    # Returning Session Data
    return {
        "profile": profile_name,
        "score": score,
        "logs": session_performance_logs
    }
'''

def start_game(profile_name):
    # Initializing Pygame
    pygame.init()

    WIDTH, HEIGHT = 900, 650
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("🧠 MorsePlay: An AI-Based Interactive Game for Morse Code Learning and Cognitive Training")
    clock = pygame.time.Clock()

    # Colors
    BG_COLOR = (20, 22, 30)
    CARD_COLOR = (32, 36, 50)
    TEXT_WHITE = (240, 242, 250)
    CYAN_GLOW = (0, 230, 255)
    GREEN_SUCCESS = (50, 255, 130)

    # Fonts
    FONT_CHAR = pygame.font.SysFont("helvetica", 90, bold=True)
    FONT_HUD = pygame.font.SysFont("helvetica", 28, bold=True)
    FONT_DATA = pygame.font.SysFont("courier", 20)

    # End Game Button
    BUTTON_WIDTH = 150
    BUTTON_HEIGHT = 50

    end_button = pygame.Rect(WIDTH - BUTTON_WIDTH - 30, 30, BUTTON_WIDTH, BUTTON_HEIGHT)

    BUTTON_RED = (220, 50, 50)
    BUTTON_HOVER = (255, 80, 80)

    FONT_BUTTON = pygame.font.SysFont("helvetica", 24, bold=True)

    # Camera and Hand Engine
    cap = cv2.VideoCapture(0)
    cv_engine = HandStructureEngine()

    # Game Variables
    score = 0
    current_target_letter = ""
    current_target_chord = ()
    stopwatch_start = 0.0
    session_performance_logs = []
    
    # Cooldown tracker to prevent accidental rapid re-triggering across consecutive frames
    last_success_time = 0.0
    COOLDOWN_DELAY_SEC = 0.8  # 800ms buffer before accepting the next gesture

    # Challenge Generator
    def generate_next_challenge():
        nonlocal current_target_letter
        nonlocal current_target_chord
        nonlocal stopwatch_start

        while True:
            new_chord = random.choice(list(CHORD_MAP.keys()))
            new_letter = CHORD_MAP[new_chord]

            if new_letter not in ["SPACE", "DELETE"]:
                current_target_chord = new_chord
                current_target_letter = new_letter
                break

        stopwatch_start = time.perf_counter()

    # Generating first challenge
    generate_next_challenge()

    # -----------------------------
    # Main Game Loop
    # -----------------------------
    is_running = True

    while is_running and cap.isOpened():
        screen.fill(BG_COLOR)

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if end_button.collidepoint(event.pos):
                    is_running = False

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        # Detect hand chord
        live_user_chord = cv_engine.get_finger_states(frame)
        live_decoded_char = get_character(live_user_chord)

        current_time = time.time()

        # Correct gesture evaluation with cooldown guard
        if (
            live_user_chord == current_target_chord 
            and (current_time - last_success_time) > COOLDOWN_DELAY_SEC
        ):
            stopwatch_stop = time.perf_counter()
            latency_delta_ms = int((stopwatch_stop - stopwatch_start) * 1000)
            score += 10

            session_performance_logs.append(
                {
                    "letter": current_target_letter,
                    "detected": live_decoded_char,
                    "correct": True,
                    "speed": latency_delta_ms,
                    "score": score,
                    "timestamp": current_time
                }
            )

            last_success_time = current_time
            generate_next_challenge()

        # Draw challenge card
        pygame.draw.rect(screen, CARD_COLOR, (WIDTH // 2 - 110, 80, 220, 220), border_radius=20)
        pygame.draw.rect(screen, CYAN_GLOW, (WIDTH // 2 - 110, 80, 220, 220), width=3, border_radius=20)
        text_surface = FONT_CHAR.render(current_target_letter, True, CYAN_GLOW)
        screen.blit(text_surface, (WIDTH // 2 - text_surface.get_width() // 2, 130))
        hint_surface = FONT_DATA.render(f"Target Chord: {list(current_target_chord)}", True, TEXT_WHITE)
        screen.blit(hint_surface, (WIDTH // 2 - hint_surface.get_width() // 2, 320))
        matrix_surface = FONT_HUD.render(f"Your Hand Matrix: {list(live_user_chord)}", True, TEXT_WHITE)
        screen.blit(matrix_surface, (WIDTH // 2 - matrix_surface.get_width() // 2, 420))

        if live_decoded_char:
            output_surface = FONT_HUD.render(f"Decoded Input: {live_decoded_char}", True, GREEN_SUCCESS)
            screen.blit(output_surface, (WIDTH // 2 - output_surface.get_width() // 2, 475))

        score_surface = FONT_HUD.render(f"SCORE: {score}", True, GREEN_SUCCESS)
        screen.blit(score_surface, (40, 40))

        # Drawing End Game Button
        mouse_pos = pygame.mouse.get_pos()
        button_color = BUTTON_HOVER if end_button.collidepoint(mouse_pos) else BUTTON_RED
        pygame.draw.rect(screen, button_color, end_button, border_radius=10)
        button_text = FONT_BUTTON.render("End Game", True, (255, 255, 255))
        text_rect = button_text.get_rect(center=end_button.center)
        screen.blit(button_text, text_rect)

        pygame.display.flip()
        clock.tick(30)

    # Clean Up
    cap.release()
    pygame.quit()

    # Returning Session Data
    return {
        "profile": profile_name,
        "score": score,
        "logs": session_performance_logs
    }