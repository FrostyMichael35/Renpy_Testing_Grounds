# The game starts here ###########################################################################################
label start:
    
    scene bg hinamizawa 
    show teto happy:
        xalign 0.5
        animation_slideup_in
    with dissolve
    
    teto "Welcome to Hinamizawa Testing Grounds!"

    teto "This is the file where I test stuff from Ren'py."

    show teto:
        linear 0.2 xpos 0.1 xanchor 0.0

    menu (xpos=0.9, xanchor=1.0):
        teto "Choose where you want to go to."

        "Back to the Start":
            call teto_hide
            jump start

        "1. Built-in Transforms":
            call teto_hide
            jump Part_1

        "2. Position & Anchor":
            call teto_hide
            jump Part_2

        "Part 3":
            call teto_hide
            jump Part_3

        "Part 4":
            call teto_hide
            jump Part_4

        "Part 5":
            call teto_hide
            jump Part_5

        "Part 6":
            call teto_hide
            jump Part_6

        "Part 7":
            call teto_hide
            jump Part_7

        "Part 8":
            call teto_hide
            jump Part_8

        "Part 9":
            call teto_hide
            jump Part_9

        "Part 10":
            call teto_hide
            jump Part_10

    # Reused hide animation in menu above
    label teto_hide:
        show teto at animation_slidedown_out
        scene bg black with dissolve
        return

    # Reused Title in every Part to give a visable title!
    screen Part_Title(title=""):
        text title:
            xpos 0.02
            ypos 0.02
            size 50
            bold True

    label Part_return_Start:
        scene bg black
        hide screen Part_Title
        with dissolve
        jump start


    


# Part 1 starts here ###########################################################################################
label Part_1:

    scene expression Solid("#322968")
    show tetoplush happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Built-in Transforms")
    with dissolve

    tetop "Hello I am Teto Plush! {p}I will show you the {b}Built-in Transforms{/b}." 
    tetop "Keep in mind that these Transforms use {i}Align{/i}. \nWhich sets the {i}Position{/i} along with the {i}Anchor{/i} too!"
    tetop "Where I am standing right now is the {b}center{/b} or the {b}default{/b}."

    show tetoplush:
        ease 0.2 left

    tetop "{b}left{/b}"

    show tetoplush:
        ease 0.2 right

    tetop "{b}right{/b}"

    show tetoplush:
        ease 0.2 offscreenleft

    tetop "{b}offscreenleft{/b}"

    show tetoplush:
        ease 0.2 offscreenright

    tetop "{b}offscreenright{/b}"

    show tetoplush:
        ease 0.2 truecenter

    tetop "{b}truecenter{/b}"

    show tetoplush:
        ease 0.2 top

    tetop "{b}top{/b}"

    show tetoplush:
        ease 0.2 topright

    tetop "{b}topright{/b}"

    show tetoplush:
        ease 0.2 topleft

    tetop "{b}topleft{/b} or the {b}reset{/b}. {p}\n{b}reset{/b} basically removes any properites it had. \nDefaulting to pos 0.0 0.0 and anchor 0.0 0.0"
    
    show tetoplush:
        ease 0.2 center

    menu:
        tetop "That were all of them!"
        "Go back to Start":
            call Part_return_Start
            
            





# Part 2 starts here ###########################################################################################
label Part_2:

    screen Part_2_Info1(info=""):
        text info:
            pos (0.99, 0.01) anchor (1.0, 0.0)
            size 35
            bold True

    screen Part_2_Info2(info=""):
        text info:
            pos (0.815, 0.045) anchor (0.0, 0.0)
            size 20
            bold True

    screen Part_2_Info3(info=""):
        text info:
            pos (0.917, 0.045) anchor (0.0, 0.0)
            size 20
            bold True

    screen Part_2_Info4():
        text "( X  ,   Y )":
            pos (0.917, 0.068) anchor (0.0, 0.0)
            size 20
            bold True

    screen Part_2_Info5():
        text "( X  ,   Y )":
            pos (0.815, 0.068) anchor (0.0, 0.0)
            size 20
            bold True

    scene expression Solid("#444444")
    show cyan_square:
        align (0.5, 0.5)
    show miku happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Position & Anchor")
    with dissolve

    miku "I will talk about {b}Position & Anchor{/b}'s! {p}Let's use this screen for our visuals."


    show miku:
        ease 1.0 right zoom 0.6
    show cyan_square:
        ease 1.0 zoom 0.801

    pause 1.0

    miku "Let's use this {color=#295468}dark blue{/color} square. {p}Imagine this square is your entire screen."
    miku "We would also need a example image."


    show blue_square:
        pos (0.5, 0.0) anchor (0.5, 1.0)
        easein 1.0 pos (0.5, 0.5) anchor (0.5, 0.5)
    show green_square:
        pos (0.5, 0.0) anchor (0.5, 1.0)
        easein 1.0 pos (0.5, 0.5) anchor (0.5, 0.5)
    show red_square:
        pos (0.5, 0.0) anchor (0.5, 1.0)
        easein 1.0 pos (0.5, 0.5) anchor (0.5, 0.5)

    miku "Ohh perfect! {p}This square will do"
    miku "So, we have 4 squares each colored differently."


    show screen Part_2_Info1(info="{color=#295468}Screen{/color} | {color=#0099ff}Image{/color} | {color=#53ff53}Position{/color} | {color=#ff5353}Anchor{/color}")
    with dissolve

    miku "One square repesents the {color=#295468}Screen{/color}. {p}Another the {color=#0099ff}Image{/color} itself. {p}Another the {color=#53ff53}Position{/color}. {p}And another the {color=#ff5353}Anchor{/color}."


    show screen Part_2_Info2(info="{color=#53ff53}(0.5, 0.5){/color}")
    show screen Part_2_Info3(info="{color=#ff5353}(0.5, 0.5){/color}")
    show screen Part_2_Info4() 
    show screen Part_2_Info5() 
    with dissolve

    miku "In the top right you can see the coordinates of the {color=#53ff53}Position{/color} and {color=#ff5353}Anchor{/color}. {p}Left to Right is the X, {w}Top to Bottom is the Y. {p}Right now they are {color=#53ff53}(0.5, 0.5){/color} and {color=#ff5353}(0.5, 0.5){/color}"
    miku "The most important thing is that the {color=#53ff53}Position{/color} is where you want the {b}desitination{/b} to be. {p}The {color=#ff5353}Anchor{/color} is which {b}part{/b} of the image will be placed on the {b}position{/b}."


    show screen Part_2_Info2(info="{color=#53ff53}(---, ---){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(---, ---){/color}") # Red

    show blue_square:
        easein 1.0 pos (0.6, 0.4) anchor (0.5, 0.5)
    show green_square:
        easein 1.0 pos (0.5, 0.4) anchor (0.5, 0.5)
    show red_square:
        easein 1.0 pos (0.7, 0.4) anchor (0.5, 0.5)

    miku "Let's take them apart for right now."


    show screen Part_2_Info2(info="{color=#53ff53}(0.3, 0.4){/color}")

    show green_square:
        easein 1.0 pos (0.34, 0.42) anchor (0.5, 0.5) #pos (0.3, 0.4)

    miku "We will make the {color=#53ff53}Position (0.3, 0.4){/color}. {p}This is where you want the {b}desitination{/b} to be."


    show screen Part_2_Info3(info="{color=#ff5353}(0.0, 0.0){/color}")

    show red_square:
        easein 1.0 pos (0.5481, 0.309) anchor (0.5, 0.5)

    miku "We will keep the {color=#ff5353}Anchor{/color} simple and set it to {color=#ff5353}(0.0, 0.0){/color}. {p}This is which {b}part{/b} of the image will be placed on the {b}position{/b}."

    miku "So when we combine that into our code below. \n`{color=#53ff53}pos (0.3, 0.4){/color}, {color=#ff5353}anchor (0.0, 0.0){/color}`"
    

    show blue_square:
        easein 1.0 pos (0.34, 0.42) anchor (0.0, 0.0) #pos (0.3, 0.4)
    show red_square:
        easein 1.0 pos (0.34, 0.42) anchor (0.5, 0.5) #pos (0.3, 0.4)

    miku "{cps=9999}So when we combine that into our code below. \n`{color=#53ff53}pos (0.3, 0.4){/color}, {color=#ff5353}anchor (0.0, 0.0){/color}`{/cps} \nWe will get this!"

    show blue_square:
        easein 1.0 pos (0.6, 0.4) anchor (0.5, 0.5)
    show red_square:
        easein 1.0 pos (0.5481, 0.309) anchor (0.5, 0.5)

    miku "But... if we place the {color=#ff5353}Anchor{/color} at {color=#ff5353}(1.0, 1.0){/color} instead."


    show screen Part_2_Info3(info="{color=#ff5353}(1.0, 1.0){/color}")

    show red_square:
        easein 1.0 pos (0.6518, 0.49) anchor (0.5, 0.5)

    miku "{cps=9999}But... if we place the {color=#ff5353}Anchor{/color} at {color=#ff5353}(1.0, 1.0){/color} instead.{/cps} \nLike this."

    show blue_square:
        easein 1.0 pos (0.34, 0.42) anchor (1.0, 1.0) #pos (0.3, 0.4)
    show red_square:
        easein 1.0 pos (0.34, 0.42) anchor (0.5, 0.5) #pos (0.3, 0.4)

    miku "Our image will appear like this instead!"


    miku "With this you can also make image's go off screen."

    show screen Part_2_Info2(info="{color=#53ff53}(0.0, 0.4){/color}") # Green

    show green_square:
        easein 1.0 pos (0.1, 0.42) anchor (0.5, 0.5) #pos (0.0, 0.4)
    show blue_square:
        easein 1.0 pos (0.1, 0.42) anchor (1.0, 1.0) #pos (0.0, 0.4)
    show red_square:
        easein 1.0 pos (0.1, 0.42) anchor (0.5, 0.5) #pos (0.0, 0.4)

    miku "{cps=9999}With this you can also make image's go off screen.{/cps} \nLike this!"


    show screen Part_2_Info2(info="{color=#53ff53}(1.0, 0.4){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(0.0, 1.0){/color}") # Red

    show green_square:
        easein 1.0 pos (0.9, 0.42) anchor (0.5, 0.5) #pos (1.0, 0.4)
    show blue_square:
        easein 1.0 pos (0.9, 0.42) anchor (0.0, 1.0) #pos (1.0, 0.4)
    show red_square:
        easein 1.0 pos (0.9, 0.42) anchor (0.5, 0.5) #pos (1.0, 0.4)    

    miku "{cps=9999}With this you can also make image's go off screen. \nLike this!{/cps} \nOr like that!"


    miku "Other examples are..."

    show screen Part_2_Info2(info="{color=#53ff53}(0.0, 0.0){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(0.0, 0.0){/color}") # Red

    show green_square:
        easein 1.0 pos (0.1, 0.1) anchor (0.5, 0.5) #pos (0.0, 0.0)
    show blue_square:
        easein 1.0 pos (0.1, 0.1) anchor (0.0, 0.0) #pos (0.0, 0.0)
    show red_square:
        easein 1.0 pos (0.1, 0.1) anchor (0.5, 0.5) #pos (0.0, 0.0)  

    miku "{cps=9999}Other examples are...{/cps} \nTop left of the screen."


    show screen Part_2_Info2(info="{color=#53ff53}(0.5, 0.0){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(0.5, 0.0){/color}") # Red

    show green_square:
        easein 1.0 pos (0.5, 0.1) anchor (0.5, 0.5) #pos (0.5, 0.0) 
    show blue_square:
        easein 1.0 pos (0.5, 0.1) anchor (0.5, 0.0) #pos (0.5, 0.0)
    show red_square:
        easein 1.0 pos (0.5, 0.1) anchor (0.5, 0.5) #pos (0.5, 0.0) 

    miku "Top middle of the screen."


    show screen Part_2_Info2(info="{color=#53ff53}(1.0, 0.0){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(1.0, 0.0){/color}") # Red

    show green_square:
        easein 1.0 pos (0.9, 0.1) anchor (0.5, 0.5) #pos (1.0, 0.0)
    show blue_square:
        easein 1.0 pos (0.9, 0.1) anchor (1.0, 0.0) #pos (1.0, 0.0)
    show red_square:
        easein 1.0 pos (0.9, 0.1) anchor (0.5, 0.5) #pos (1.0, 0.0)  

    miku "Top right of the screen."


    show screen Part_2_Info2(info="{color=#53ff53}(0.5, 0.5){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(0.5, 0.5){/color}") # Red

    show green_square:
        easein 1.0 pos (0.5, 0.5) anchor (0.5, 0.5) #pos (0.5, 0.5)
    show blue_square:
        easein 1.0 pos (0.5, 0.5) anchor (0.5, 0.5) #pos (0.5, 0.5)
    show red_square:
        easein 1.0 pos (0.5, 0.5) anchor (0.5, 0.5) #pos (0.5, 0.5)  

    miku "Middle of the screen."


    show screen Part_2_Info2(info="{color=#53ff53}(0.25, 0.5){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(0.5, 0.5){/color}") # Red

    show green_square:
        easein 1.0 pos (0.3, 0.5) anchor (0.5, 0.5) #pos (0.25, 0.5)
    show blue_square:
        easein 1.0 pos (0.3, 0.5) anchor (0.5, 0.5) #pos (0.25, 0.5)
    show red_square:
        easein 1.0 pos (0.3, 0.5) anchor (0.5, 0.5) #pos (0.25, 0.5)  

    miku "1/4 in the middle of the screen"

    miku "You may be thinking... {p}\"pffft, I can do that with `align` too!\""

    miku "But there is actually something very different between: \n`align (0.25, 0.5)` and `pos (0.25, 0.5) anchor (0.5, 0.5)`"


    miku "{color=#ff5353}Anchor{/color} would take 0.5 of the image with `anchor (0.5, 0.5)` {p}{b}Align{/b} takes `align (0.25, 0.5)` {i}0.25{/i} for both {color=#53ff53}Position{/color} AND {color=#ff5353}Anchor{/color}." 

    show screen Part_2_Info2(info="{color=#53ff53}(0.25, 0.5){/color}") # Green
    show screen Part_2_Info3(info="{color=#ff5353}(0.25, 0.5){/color}") # Red

    show green_square:
        easein 1.0 pos (0.3, 0.5) anchor (0.5, 0.5)
    show blue_square:
        easein 1.0 pos (0.32, 0.5) anchor (0.5, 0.5)
    show red_square:
        easein 1.0 pos (0.3, 0.5) anchor (0.5, 0.5)

    miku "{cps=9999}{color=#ff5353}Anchor{/color} would take 0.5 of the image with `anchor (0.5, 0.5)` \n{b}Align{/b} takes `align (0.25, 0.5)` {i}0.25{/i} for both {color=#53ff53}Position{/color} AND {color=#ff5353}Anchor{/color}{/cps} \nEnding up with this instead." 


    miku "To prevent this, use {b}Align{/b} only for `0.0`, `0.5` or `1.0`. {p}Exact measurements like `0.25` or `0.45`? {p}Use {color=#53ff53}Position{/color} and {color=#ff5353}Anchor{/color} instead!"


    hide screen Part_2_Info1
    hide screen Part_2_Info2
    hide screen Part_2_Info3
    hide screen Part_2_Info4
    hide screen Part_2_Info5 
    with dissolve
    show miku:
        ease 1.0 center zoom 1.0
    show cyan_square:
        ease 1.0 zoom 1.0
    show blue_square at animation_slideup_out
    show green_square at animation_slideup_out
    show red_square at animation_slideup_out

    menu:
        miku "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 3 starts here ###########################################################################################
label Part_3:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 4 starts here ###########################################################################################
label Part_4:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 5 starts here ###########################################################################################
label Part_5:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 6 starts here ###########################################################################################
label Part_6:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 7 starts here ###########################################################################################
label Part_7:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 8 starts here ###########################################################################################
label Part_8:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 9 starts here ###########################################################################################
label Part_9:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start





# Part 10 starts here ###########################################################################################
label Part_10:

    scene expression Solid("#322968")
    show teto happy:
        xalign 0.5
        animation_slideup_in
    show screen Part_Title(title="Empty")
    with dissolve

    teto "Teto!"

    menu:
        teto "That was all!"
        "Go back to Start":
            call Part_return_Start