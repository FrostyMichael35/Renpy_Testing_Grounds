# Make your own custom transitions here!
init -1:
    define slot1 = MoveTransition(0.5, enter=animation_slideup_in)
    define slot2 = MoveTransition(0.5, leave=animation_slidedown_out)
    define slot3 = Fade(1.0, 1.0, 1.0)
    define slot4 = Fade(1.0, 1.0, 1.0)
    define slot5 = Fade(1.0, 1.0, 1.0)




init python:
    # Add your own custom slots here!
    director.transitions.append("slot1")
    director.transitions.append("slot2")
    director.transitions.append("slot3")
    director.transitions.append("slot4")
    director.transitions.append("slot5")

    # Funky
    director.transitions.append("fade")
    director.transitions.append("blinds")
    director.transitions.append("squares")

    # Move
    director.transitions.append("move")
    director.transitions.append("moveinright")
    director.transitions.append("moveinleft")
    director.transitions.append("moveintop")
    director.transitions.append("moveinbottom")
    director.transitions.append("moveoutright")
    director.transitions.append("moveoutleft")
    director.transitions.append("moveouttop")
    director.transitions.append("moveoutbottom")

    # Ease
    director.transitions.append("ease")
    director.transitions.append("easeinright")
    director.transitions.append("easeinleft")
    director.transitions.append("easeintop")
    director.transitions.append("easeinbottom")
    director.transitions.append("easeoutright")
    director.transitions.append("easeoutleft")
    director.transitions.append("easeouttop")
    director.transitions.append("easeoutbottom")

    # Zoom
    director.transitions.append("zoomin")
    director.transitions.append("zoomout")
    director.transitions.append("zoominout")

    # Punch
    director.transitions.append("vpunch")
    director.transitions.append("hpunch")

    # Wipe
    director.transitions.append("wipeleft")
    director.transitions.append("wiperight")
    director.transitions.append("wipeup")
    director.transitions.append("wipedown")

    # Slide
    director.transitions.append("slideleft")
    director.transitions.append("slideright")
    director.transitions.append("slideup")
    director.transitions.append("slidedown")
    director.transitions.append("slideawayleft")
    director.transitions.append("slideawayright")
    director.transitions.append("slideawayup")
    director.transitions.append("slideawaydown")

    # Iris
    director.transitions.append("irisin")
    director.transitions.append("irisout")