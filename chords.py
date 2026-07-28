
# Format: (Thumb, Index, Middle, Ring, Pinky) -> "LETTER"
# 1 = Finger is Extended (Open), 0 = Finger is Curled (Closed)
CHORD_MAP = {
    # Single-Finger Chords (Vowels) 
    (1, 0, 0, 0, 0): "A",  # Only Thumb
    (0, 1, 0, 0, 0): "E",  # Only Index
    (0, 0, 1, 0, 0): "I",  # Only Middle
    (0, 0, 0, 1, 0): "O",  # Only Ring
    (0, 0, 0, 0, 1): "U",  # Only Pinky

    # Two-Finger Chords 
    (1, 1, 0, 0, 0): "B",  # Thumb + Index
    (1, 0, 1, 0, 0): "C",  # Thumb + Middle
    (1, 0, 0, 1, 0): "D",  # Thumb + Ring
    (1, 0, 0, 0, 1): "F",  # Thumb + Pinky
    (0, 1, 1, 0, 0): "G",  # Index + Middle
    (0, 1, 0, 1, 0): "H",  # Index + Ring
    (0, 1, 0, 0, 1): "J",  # Index + Pinky
    (0, 0, 1, 1, 0): "K",  # Middle + Ring
    (0, 0, 1, 0, 1): "L",  # Middle + Pinky
    (0, 0, 0, 1, 1): "M",  # Ring + Pinky

    # Three-Finger Chords 
    (1, 1, 1, 0, 0): "N",  # Thumb + Index + Middle
    (1, 1, 0, 1, 0): "P",  # Thumb + Index + Ring
    (1, 1, 0, 0, 1): "Q",  # Thumb + Index + Pinky
    (1, 0, 1, 1, 0): "R",  # Thumb + Middle + Ring
    (1, 0, 1, 0, 1): "S",  # Thumb + Middle + Pinky
    (1, 0, 0, 1, 1): "T",  # Thumb + Ring + Pinky
    (0, 1, 1, 1, 0): "V",  # Index + Middle + Ring
    (0, 1, 1, 0, 1): "W",  # Index + Middle + Pinky
    (0, 1, 0, 1, 1): "X",  # Index + Ring + Pinky
    (0, 0, 1, 1, 1): "Y",  # Middle + Ring + Pinky

    # Four-Finger Chords
    (1, 1, 1, 1, 0): "Z",      # All open except Pinky
    (0, 1, 1, 1, 1): "SPACE",  # All open except Thumb

    # Five-Finger Chords (Control Keys)
    (1, 1, 1, 1, 1): "DELETE", # Fully open hand
}

def get_character(binary_tuple):
    """
    Looks up a given 5-digit binary tuple inside our structural dictionary.
    Returns the mapped string character if found, otherwise returns None.
    """
    return CHORD_MAP.get(binary_tuple, None)

def get_visual_hand_string(binary_tuple):
    """
    Translates a 5-digit binary tuple into an intuitive text-based hand symbol vector.
    Example: (0, 1, 0, 0, 0) -> " [-]  [^]  [-]  [-]  [-] "
    """
    # Fallback protection if data is corrupted or empty
    if not binary_tuple or len(binary_tuple) != 5:
        return " [-]  [-]  [-]  [-]  [-] "
        
    # Quick readability shortcuts for fully open or fully closed states
    if binary_tuple == (1, 1, 1, 1, 1):
        return " [^]  [^]  [^]  [^]  [^]  (ALL OPEN)"
    if binary_tuple == (0, 0, 0, 0, 0):
        return " [-]  [-]  [-]  [-]  [-]  (ALL CLOSED)"
        
    visual_fingers = []
    
    # Process each bit to represent an Up-Arrow [^] or a Closed-Dash [-]
    for bit in binary_tuple:
        if bit == 1:
            visual_fingers.append("[^]")  # Finger is up
        else:
            visual_fingers.append("[-]")  # Finger is curled down
            
    return "  ".join(visual_fingers)