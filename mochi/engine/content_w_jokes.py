"""World reels: the cats' own voices inside their home. (name, caption, beats)
beat = (text, room, [(spec, spot)], sub)"""
L, B, K, E = "living", "bedroom", "kitchen", "entry"
SNOW, SUN = "nook_snow", "nook_sunset"

WORLD = [
    ("couch_side", "toast has a side of the couch. this is not up for discussion 🟡", [
        ("this is toast's side\nof the couch", L, [("t:smug", "couch_r")], None),
        ("mochi sat in it\n*one* time", L, [("t:shock", "rug"), ("m:dot", "couch_r")], None),
        ("toast has not\nrecovered", L, [("t:cry", "rug"), ("m:dot", "couch_r")], None),
        ("so now it's\n*their* side", L, [("hug:love,love", "couch")], "send this to the one who steals your spot"),
    ]),
    ("famine", "toast's bowl was 80% full. he called it a famine 🟡", [
        ("toast when his bowl\nis *a little* empty", K, [("tbowl:shock:empty|bang", "floor")], None),
        ("\"this is a *famine*\"", K, [("tbowl:cry:empty", "floor")], None),
        ("mochi: there's food\nright *there*", K, [("m:squint", "counter"), ("tbowl:pout:full", "floor")], None),
        ("toast, eating:\n\"i was *so* brave\"", K, [("m:squint", "counter"), ("tbowl:love:full|hearts", "floor")], "send this to someone who's always hungry"),
    ]),
    ("first_snow", "toast saw snow for the first time and had a lot of questions ❄️", [
        ("toast seeing snow\nfor the *first* time", SNOW, [("m:dot", "seat_l"), ("t:shock|bang", "seat_r")], None),
        ("\"mochi the sky\nis *breaking*\"", SNOW, [("m:dot", "seat_l"), ("t:cry", "seat_r")], None),
        ("mochi: it's snow", SNOW, [("m:squint", "seat_l"), ("t:stare", "seat_r")], None),
        ("toast: \"can i *eat* it\"", SNOW, [("m:squint", "seat_l"), ("t:sparkle|sparkles", "seat_r")], None),
        ("it's officially\n*blanket season*", SNOW, [("hug:love,love", "seat")], "send this to who you're getting cozy with"),
    ]),
    ("one_more", "one more episode. one more. one more. 🌙", [
        ("us at 11pm:\n\"*one* more episode\"", B, [("m:happy", "bed"), ("t:happy", "bed2")], None),
        ("1am: \"*one* more\"", B, [("m:stare", "bed"), ("t:squint", "bed2")], None),
        ("3am: \"*one* more\"", B, [("m:stare", "bed"), ("t:sleep:loaf", "bed2")], None),
        ("7am:", B, [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], "send this to your one-more-episode person"),
    ]),
    ("counter", "toast is not allowed on the counter. toast is aware 🟡", [
        ("toast knows he's not\nallowed on the counter", K, [("t:dot", "floor")], None),
        ("toast when you\nleave the room:", K, [("t:smug", "counter")], None),
        ("toast when you\ncome back:", K, [("t:dot", "floor")], None),
        ("\"i've been here\nthe *whole* time\"", K, [("t:blep", "floor")], "send this to the most innocent person you know"),
    ]),
    ("waited", "mochi did not wait by the door. (mochi waited by the door) 🟣", [
        ("mochi pretending she\n*didn't* wait by the door", E, [("m:stare", "door")], None),
        ("you: \"i'm home!\"", E, [("m:shock", "door")], None),
        ("mochi: \"oh. you're back.\ndidn't notice\"", E, [("m:pout", "door")], None),
        ("*(she noticed)*", E, [("m:love|hearts", "door")], "send this to someone who's always happy to see you"),
    ]),
    ("sunset", "it was never about the sunset 🌅", [
        ("my favorite part\nof the day", SUN, [("m:dot", "seat_l")], None),
        ("isn't the sunset", SUN, [("m:dot", "seat_l"), ("t:dot", "seat_r")], None),
        ("it's who i get\nto watch it *with*", SUN, [("hug:love,love", "seat")], "send this to your sunset person"),
    ]),
    ("box", "toast got a gift. toast loves the box 📦", [
        ("we got toast\na *gift*", L, [("t:sparkle", "rug")], None),
        ("toast opening it:", L, [("tbox:shock", "rug")], None),
        ("toast ignoring the gift\nand living in the *box*", L, [("tbox:love|hearts", "rug")], "send this to someone who's easy to shop for"),
    ]),
]

WORLD += [
    ("seven_am", "toast's alarm has no snooze button 🟡", [
        ("toast at 7am:", B, [("m:sleep:loaf", "bed"), ("t:sparkle", "rug")], None),
        ("\"mochi. mochi.\nare you *awake*\"", B, [("m:sleep:loaf", "bed"), ("t:sparkle", "bed2")], None),
        ("mochi: it's\n*saturday*", B, [("m:squint", "bed"), ("t:stare", "bed2")], None),
        ("\"so that's a *yes*\"", B, [("m:cry", "bed"), ("t:happy", "bed2")], "send this to your morning person"),
    ]),
    ("keys", "toast hears keys and loses all composure 🔑", [
        ("toast when he hears\n*keys* outside", E, [("t:shock|bang", "floor")], None),
        ("\"they're HOME\"", E, [("t:sparkle|sparkles", "door")], None),
        ("it was the *neighbor*", E, [("t:cry", "door")], None),
        ("toast, still waiting\nby the door:", E, [("t:pout", "door")], "send this to someone you can't wait to see"),
    ]),
    ("three_am", "mochi saw something. we will never know what 🌙", [
        ("mochi at 3am staring\nat *nothing*", "nook_night", [("m:stare", "seat_l")], None),
        ("toast: \"what is it\"", "nook_night", [("m:stare", "seat_l"), ("t:shock", "seat_r")], None),
        ("now there are\n*two* of them", "nook_night", [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("it was *nothing*", "nook_night", [("m:dot", "seat_l"), ("t:dot", "seat_r")], "send this to your 3am person"),
    ]),
    ("snack", "a snack went missing. toast has a mouth full of alibi 🟡", [
        ("mochi left her snack\non the counter", K, [("m:happy", "floor")], None),
        ("for *one* second", K, [("t:smug", "counter")], None),
        ("mochi: \"where's\nmy snack\"", K, [("m:shock|bang", "floor"), ("t:blep", "counter")], None),
        ("toast: \"what snack\"", K, [("m:squint", "floor"), ("t:smug", "counter")], "send this to the one who eats your food"),
    ]),
    ("sunday", "sunday plans 🛋️", [
        ("our sunday plans:", L, [("m:happy", "couch_l"), ("t:happy", "couch_r")], None),
        ("*nothing*", L, [("m:dot", "couch_l"), ("t:dot", "couch_r")], None),
        ("absolutely *nothing*", L, [("hug:love,love", "couch")], "send this to your do-nothing person"),
    ]),
    ("rainy", "rain outside, you inside. perfect 🌧️", [
        ("rain outside", "nook_rain", [("m:dot", "seat_l")], None),
        ("blanket, snacks,\nnowhere to be", "nook_rain", [("m:happy", "seat_l"), ("t:happy", "seat_r")], None),
        ("and *you*", "nook_rain", [("hug:love,love", "seat")], "send this to your rainy day person"),
    ]),
    ("toast_tries", "toast is bad at secrets but good at love 🟡", [
        ("mochi is having\na *bad* day", L, [("m:cry", "rug")], None),
        ("toast doesn't know\nwhat to say", L, [("m:cry", "rug_l"), ("t:pout", "rug_r")], None),
        ("so he just\n*sits with her*", L, [("m:dot", "rug_l"), ("t:love", "rug_r")], None),
        ("that's *enough*", L, [("hug:love,love", "rug")], "send this to someone who shows up"),
    ]),
    ("cookie_jar", "toast and the cookie jar: a love story 🍪", [
        ("toast staring at\nthe *cookie jar*", K, [("t:stare", "counter")], None),
        ("for 45 minutes", K, [("t:stare", "counter")], "(he doesn't blink)"),
        ("mochi: \"it's *empty*\"", K, [("m:squint", "floor"), ("t:shock|bang", "counter")], None),
        ("toast: \"i'll wait\"", K, [("m:squint", "floor"), ("t:pout", "counter")], "send this to your snack person"),
    ]),
]
