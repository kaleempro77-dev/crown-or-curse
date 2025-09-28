# ==============================
# Characters
# ==============================
define elder = Character("Elder", color="#b8a77f")
define shadow_female = Character("Elira", color="#c4a3d6")
define shadow_male = Character("Kael", color="#9fb4d6")
define shadow_neutral = Character("The Watcher", color="#bfbfbf")

# ==============================
# The Story Begins
# ==============================
label start:
    play music "audio/background_bgm.ogg" loop

    # --- Opening Village Scene ---
    scene village_day with fade
    play music "music/village_theme.ogg" fadein 1.0

    "The mountains cradle the village like an old secret."
    "But there is no laughter. No harvest songs. The fields rot, the riverbed cracks, and even the stars have stopped shining."

    show elder at center
    elder "Child… the time has come."
    elder "Every century, one soul must walk into the forest and never return."
    elder "This is the only way the land survives."
    elder "The choice is not yours to make. The pact demands it."

    hide elder with fade

    scene village_night with fade
    "That night, you pack little. A loaf of bread. A charm from your mother."
    "You wonder: Do they mourn you? Or are they only grateful the curse will not take them this year?"

    # --- Entering the Forest ---
    scene forest_entrance with fade
    play music "music/forest_whispers.ogg" fadein 2.0

    "The forest waits. Dark, breathing. You step inside."

    scene deep_forest with fade
    "It grows darker with every step. The air is thick, as though the trees watch you."

    show shadow_female at left
    shadow_female "So young... just as I was."

    show shadow_male at right
    shadow_male "Another lamb to the slaughter. The pact drinks your life and spits out roots!"

    show shadow_neutral at center
    shadow_neutral "Peace, both of you. Let the child listen."

    shadow_female "I was chosen a century ago. I walked willingly, believing my death would save my family."
    shadow_female "It did. For a while. But here I am, bound to bark and soil."
    shadow_female "Do not think this is mercy. It is a chain."

    shadow_male "Break it! End this curse, even if the land withers! Let them suffer as we have suffered."

    shadow_neutral "Or accept your fate, and the village will prosper another hundred years."

    shadow_female "You must choose. Life, death, or something beyond either."

    # --- Player Choice ---
    menu:
        "Sacrifice yourself to save the land":
            jump ending_sacrifice
        "Break the pact and free your people":
            jump ending_break
        "Defy the rules, and twist the pact itself":
            jump ending_rebel


# ==============================
# Endings
# ==============================

label ending_sacrifice:
    scene ritual_site with fade
    play music "music/sacrifice.ogg"

    shadow_female "So… you choose the path I once walked."
    shadow_female "You are braver than you know."

    "You step forward. The roots open, wrapping around your body like a cradle."
    play sound "sfx/roots_cracking.ogg"

    "It does not hurt. You are dissolved into soil, into leaf, into the whisper of wind."

    shadow_female "I will keep you company here, in the silence of the roots. You will not be alone."

    scene village_renewal with fade
    "Far away, in the village, the crops grow green again. The river flows. The stars return."
    "But your name is lost to the forest."

    return


label ending_break:
    scene ritual_site with fade
    play music "music/collapse.ogg"

    "You tear the roots apart. The forest screams."
    play sound "sfx/forest_scream.ogg"

    "The pact shatters. The shadows vanish with a cry of release."

    shadow_female "At last… freedom. We are no longer bound."
    shadow_female "But your people… oh, what price they will pay."

    scene dry_riverbed with fade
    "Behind you, the forest withers to dust."
    "The village wakes to barren soil, dry wells, and an empty sky."

    shadow_female "Remember us… not as curses, but as the ones who endured."

    return


label ending_rebel:
    scene ritual_site with fade
    play music "music/chaos.ogg"

    "You refuse both paths."
    "The shadows laugh, some in hope, some in madness."

    shadow_female "You… you dare twist fate itself?"

    "You call upon the forest, demanding a new bargain."
    play sound "sfx/roots_cracking.ogg"
    "The trees twist, the ground splits. The pact bends, screaming, but does not break."

    shadow_female "I do not know if this is salvation or doom… but it is different. And that is enough."

    scene chaotic_forest with fade
    "The cost is unknown. Some villagers may live, some may die. The future is uncertain."
    "But one truth remains: You have changed the story."

    return
