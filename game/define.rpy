init -1:
    # Defining --- Preferences -------------------------------------------------------------------------


    # Defining --- Characters
    define miku = Character("Hatsune Miku", color="#85CED1")
    define teto = Character("Kasane Teto", color="#df4545")
    define tetop = Character("Teto Plush", color="#ec6d6d")

    # Defining --- Images -------------------------------------------------------------------------
    image bg black = Solid("#000000")
    image bg hinamizawa = Transform("images/backgrounds/bg_hinamizawa.png", xsize=config.screen_width, ysize=config.screen_height)

    image miku happy = Transform("images/characters/miku_happy.png", zoom=1.0)
    image miku sad = Transform("images/characters/miku_sad.png", zoom=1.0)

    image teto happy = Transform("images/characters/teto_happy.png", zoom=0.433)
    image teto sad = Transform("images/characters/teto_sad.png", zoom=0.433)
    image tetoplush happy = Transform("images/characters/tetoplush_happy.png", zoom=1.0)

    image blue_square = Solid("#0099ff", xysize=(200, 200), alpha=(0.5))
    image green_square = Transform(Solid("#53ff53", xysize=(30, 30)), alpha=0.5)
    image red_square = Transform(Solid("#ff5353", xysize=(20, 20)), alpha=0.5)
    image cyan_square = Solid("#295468", xysize=(config.screen_width, config.screen_height))


    # Defining --- Standard "with"'s -------------------------------------------------------------------------
    define dissolve = Dissolve(1.0)

    # Defining --- Animations -------------------------------------------------------------------------
    transform animation_slideup_in:
        ypos 1.0 yanchor 0.0
        easein 0.5 ypos 1.0 yanchor 1.0

    transform animation_slidedown_in:
        ypos 0.0 yanchor 1.0
        easein 0.5 ypos 1.0 yanchor 1.0


    transform animation_slideup_out:
        easeout 0.5 ypos 0.0 yanchor 1.0
        ypos -1 # -1 pixel because for some reason 1 pixel stays on the left side of the screen

    transform animation_slideright_out:
        easeout 0.5 xpos 1.0 xanchor 0.0

    transform animation_slidedown_out:
        easeout 0.5 ypos 1.0 yanchor 0.0

    transform animation_slideleft_out:
        easeout 0.5 xpos 0.0 xanchor 1.0
        xpos -1 # -1 pixel because for some reason 1 pixel stays on the left side of the screen


    define move = MoveTransition(0.5)


