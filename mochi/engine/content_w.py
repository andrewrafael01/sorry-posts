"""World reels in the format that actually wins for us (Nov data):
303_d_if_sent_proud 94.5 shares/1k, 01_proud_of_you 59.1, 401_m_if_sent_thankful 56.2, 07_text_back 48.3
vs cat-joke skits 10-13/1k. So: "if someone sent you this" hooks and "X is..." lists, things the viewer would
say TO someone, both cats on screen most beats, ends on a send line. The world is the stage: the cats act it out
across the house (room tours whip-pan between rooms).
beat = (text, room, [(spec, spot)], sub)"""
L, B, K, E = "living", "bedroom", "kitchen", "entry"
SNOW, SUN, RAIN, DAY = "nook_snow", "nook_sunset", "nook_rain", "nook_day"
HOOK = "if someone sent\nyou *this*..."

WORLD = [
    ("if_sent_proud_home", "if someone sent you this, they're proud of you 🤍", [
        (HOOK, L, [("m:stare", "rug_l"), ("t:stare", "rug_r")], None),
        ("they're *proud* of you", L, [("m:happy|sparkles", "rug_l"), ("t:happy", "rug_r")], None),
        ("not for the big stuff", L, [("m:dot", "rug_l"), ("t:pout", "rug_r")], None),
        ("for getting up\n*today*", L, [("m:love", "rug_l"), ("th:heart:happy", "rug_r")], "(toast made a sign)"),
        ("so we said it\n*for* them", L, [("hug:love,love|hearts", "rug")], "send this to someone who's trying their best"),
    ]),
    ("your_person_tour", "your person is 🤍", [
        ("your *person* is...", L, [("m:happy", "couch_l"), ("t:happy", "couch_r")], None),
        ("the one who saves you\nthe *warm* spot", L, [("seat:love", "couch_l")], None),
        ("shares their\nlast *snack*", K, [("give:t:cookie:happy:sparkle", "floor")], None),
        ("waits up when you\n*can't* sleep", B, [("m:stare", "bed"), ("t:dot", "bed2")], None),
        ("and is always\nhappy you're *home*", E, [("m:love|hearts", "door_l"), ("t:sparkle", "floor_r")], None),
        ("*this* one", L, [("hug:love,love|hearts", "couch")], "send this to your person"),
    ]),
    ("home_is_you", "home isn't a place 🏠", [
        ("home isn't\na *place*", E, [("m:dot", "door_l"), ("t:dot", "floor_r")], None),
        ("it's the couch we\nfight over *blankets* on", L, [("m:pout", "couch_l"), ("t:smug", "couch_r")], None),
        ("the kitchen where\ntoast steals *snacks*", K, [("t:smug", "counter"), ("m:squint", "floor_l")], None),
        ("the window where we\nwatch the *snow*", SNOW, [("m:sparkle", "seat_l"), ("t:sparkle", "seat_r")], None),
        ("home is *you*", SNOW, [("hug:love,love|hearts", "seat")], "send this to your home"),
    ]),
    ("if_sent_come_home", "if someone sent you this, they can't wait to see you 🚪", [
        (HOOK, E, [("m:stare", "door_l"), ("t:stare", "floor_r")], None),
        ("they can't wait for\nyou to come *home*", E, [("m:love", "door_l"), ("t:sparkle|sparkles", "floor_r")], None),
        ("mochi's been by\nthe door all *day*", E, [("m:stare", "door")], None),
        ("(toast too)", E, [("m:stare", "door_l"), ("t:pout", "floor_r")], None),
        ("come home\n*soon*", E, [("hug:love,love|hearts", "floor")], "send this to someone you're waiting for"),
    ]),
    ("if_sent_first_snow", "if someone sent you this, they want the first snow with you ❄️", [
        (HOOK, SNOW, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they want to watch\nthe *first snow* with you", SNOW, [("m:sparkle", "seat_l"), ("t:sparkle|sparkles", "seat_r")], None),
        ("with something\n*warm* to drink", SNOW, [("mh:mug:happy", "seat_l"), ("th:mug:happy", "seat_r")], None),
        ("and nowhere\nto *be*", SNOW, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("just *you*", SNOW, [("hug:love,love|hearts", "seat")], "send this to who you want to be cozy with"),
    ]),
    ("if_sent_sunset", "if someone sent you this, they thought of you 🌅", [
        (HOOK, SUN, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they saw the\n*sunset* today", SUN, [("m:sparkle", "seat_l"), ("t:sparkle", "seat_r")], None),
        ("and thought\nof *you*", SUN, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("that's it.\nthat's the *message*", SUN, [("hug:love,love|hearts", "seat")], "send this to who you'd watch it with"),
    ]),
    ("if_sent_go_sleep", "if someone sent you this, go to sleep 🌙", [
        (HOOK, B, [("m:stare", "rug_l"), ("t:stare", "rug_r")], None),
        ("they want you\nto *sleep*", B, [("m:dot", "bed"), ("t:dot", "bed2")], None),
        ("not scroll.\n*sleep*", B, [("m:squint", "bed"), ("t:stare", "bed2")], None),
        ("(toast already did)", B, [("m:happy", "bed"), ("t:sleep:loaf", "bed2")], None),
        ("goodnight *you*", B, [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], "send this to someone still awake"),
    ]),
    ("if_sent_breakfast", "if someone sent you this, they want to make you breakfast 🍳", [
        (HOOK, K, [("m:stare", "floor_l"), ("t:stare", "floor_r")], None),
        ("they want to make\nyou *breakfast*", K, [("m:happy", "floor_l"), ("t:sparkle", "counter")], None),
        ("(toast will eat half)", K, [("m:squint", "floor_l"), ("t:smug", "counter")], None),
        ("because you *deserve*\na good morning", K, [("give:m:mug:happy:love", "floor")], "send this to someone who skips breakfast"),
    ]),
    ("good_friend_tour", "a good friend 🤍", [
        ("a good *friend*...", L, [("m:happy", "rug_l"), ("t:happy", "rug_r")], None),
        ("sits with you on\nthe *bad* days", L, [("m:cry", "couch_l"), ("t:love", "couch_r")], None),
        ("shares the\nlast *cookie*", K, [("give:m:cookie:happy:sparkle", "floor")], None),
        ("texts \"home *safe*?\"", E, [("mp:stare", "floor")], None),
        ("stays up till\nyou fall *asleep*", B, [("m:sleep:loaf", "bed"), ("t:dot", "bed2")], None),
        ("tag *yours*", L, [("hug:love,love|hearts", "rug")], "send this to your good friend"),
    ]),
    ("if_sent_rain", "if someone sent you this, it's raining and they miss you 🌧️", [
        (HOOK, RAIN, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("it's *raining*\nwhere they are", RAIN, [("m:dot", "seat_l"), ("t:pout", "seat_r")], None),
        ("and they wish\nyou were *here*", RAIN, [("m:cry", "seat")], None),
        ("(toast is a poor\nsubstitute)", RAIN, [("m:cry", "seat_l"), ("t:love", "seat_r")], None),
        ("come *over*", RAIN, [("hug:love,love|hearts", "seat")], "send this to someone you miss"),
    ]),
    ("little_things", "love is the little things 🤍", [
        ("love is the\n*little* things", L, [("m:love", "couch_l"), ("t:love", "couch_r")], None),
        ("leaving the\nlight *on*", B, [("m:dot", "rug")], None),
        ("saving the\nlast *bite*", K, [("give:t:cookie:happy:sparkle", "floor")], None),
        ("waiting by\nthe *door*", E, [("t:sparkle", "door")], None),
        ("all the little\nthings you *do*", L, [("hug:love,love|hearts", "couch")], "send this to someone who does the little things"),
    ]),
    ("if_sent_morning", "if someone sent you this, you were their first thought ☀️", [
        (HOOK, DAY, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("you were their\nfirst *thought*", DAY, [("m:love", "seat_l"), ("t:happy", "seat_r")], None),
        ("before coffee", DAY, [("mh:mug:happy", "seat_l"), ("t:dot", "seat_r")], None),
        ("before *anything*", DAY, [("m:love", "seat_l"), ("t:sparkle|sparkles", "seat_r")], None),
        ("good *morning*", DAY, [("hug:love,love|hearts", "seat")], "send this to your first thought"),
    ]),
    ("sunset", "it was never about the sunset 🌅", [
        ("my favorite part\nof the day", SUN, [("m:dot", "seat_l")], None),
        ("isn't the sunset", SUN, [("m:dot", "seat_l"), ("t:dot", "seat_r")], None),
        ("it's who i get\nto watch it *with*", SUN, [("hug:love,love", "seat")], "send this to your sunset person"),
    ]),
    ("rainy", "rain outside, you inside. perfect 🌧️", [
        ("rain outside", RAIN, [("m:dot", "seat_l")], None),
        ("blanket, snacks,\nnowhere to be", RAIN, [("m:happy", "seat_l"), ("t:happy", "seat_r")], None),
        ("and *you*", RAIN, [("hug:love,love", "seat")], "send this to your rainy day person"),
    ]),
    ("sunday", "sunday plans 🛋️", [
        ("our sunday plans\nwith *you*:", L, [("m:happy", "couch_l"), ("t:happy", "couch_r")], None),
        ("*nothing*", L, [("m:dot", "couch_l"), ("t:dot", "couch_r")], None),
        ("absolutely *nothing*", L, [("hug:love,love|hearts", "couch")], "send this to your do-nothing person"),
    ]),
    ("bad_day", "for the bad days 🤍", [
        ("if you're having\na *bad* day", L, [("m:cry", "rug")], None),
        ("you don't have\nto *say* anything", L, [("m:cry", "rug_l"), ("t:pout", "rug_r")], None),
        ("we'll just\n*sit with you*", L, [("m:dot", "rug_l"), ("t:love", "rug_r")], None),
        ("that's *enough*", L, [("hug:love,love|hearts", "rug")], "send this to someone having a bad day"),
    ]),
]

# ---- Nov 28: trend formats (researched) + proud franchise. 517+
LX = "living_xmas"
WORLD += [
    ("switch_xmas", "the switch to christmas 🎄 (toast helped)", [
        ("the switch to\n*christmas*", L, [("m:dot", "rug_l"), ("t:dot", "rug_r")], None, {"d": 2.3}),
        ("(toast *helped*)", LX, [("m:sparkle+santa", "rug_l"), ("t:sparkle+santa|sparkles", "rug_r")], None, {"d": 2.4}),
        ("our *first* christmas\nwith *you*", LX, [("hug:love,love+santa|hearts", "rug")], "send this to who you're decorating with"),
    ]),
    ("dear_santa", "dear santa, i'm a size... 🎅", [
        ("dear santa,\ni'm a size...", LX, [("t:stare+santa", "rug")], None),
        ("*extra large*\n(it's the snacks)", LX, [("t:smug+santa", "rug")], None),
        ("and all i want is\n*more snacks*", LX, [("th:cookie:love+santa", "rug")], None),
        ("mochi: dear santa,\ni'm a size *small*", LX, [("t:dot+santa", "rug_r"), ("m:dot+santa", "rug_l")], None),
        ("and all i want is\n*my person, forever*", LX, [("hug:love,love+santa|hearts", "rug")], "send this to your forever person"),
    ]),
    ("year_recap", "i feel like we didn't do much this year 🤍", [
        ("i feel like we didn't\ndo much this *year*", DAY, [("m:dot", "seat_l"), ("t:dot", "seat_r")], None, {"d": 2.4}),
        ("jan: met *you*", E, [("m:shock", "door_l"), ("t:sparkle", "floor_r")], None, {"d": 1.15}),
        ("feb: shared *snacks*", K, [("give:t:cookie:happy:sparkle", "floor")], None, {"d": 1.15}),
        ("mar: *naps*", B, [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], None, {"d": 1.15}),
        ("apr: *rainy* days", RAIN, [("m:happy", "seat_l"), ("t:happy", "seat_r")], None, {"d": 1.15}),
        ("jun: *sunsets*", SUN, [("m:love", "seat_l"), ("t:love", "seat_r")], None, {"d": 1.15}),
        ("aug: *3am* talks", B, [("m:stare", "bed"), ("t:stare", "bed2")], None, {"d": 1.15}),
        ("oct: first *fight*", L, [("m:pout", "rug_l"), ("t:pout", "rug_r")], None, {"d": 1.15}),
        ("nov: made *up*", L, [("hug:love,love", "rug")], None, {"d": 1.15}),
        ("dec: *still you*", SNOW, [("hug:love,love|hearts", "seat")], None, {"d": 1.4}),
        ("we did *a lot*", SNOW, [("hug:love,love|hearts", "seat")], "send this to who you spent 2026 with"),
    ]),
    ("then_now", "then vs now 🤍", [
        ("us when we\n*first* met", L, [("m:dot", "couch_l"), ("t:pout", "rug_r")], None),
        ("(toast was *so*\nnervous)", L, [("m:squint", "couch_l"), ("t:cry", "rug_r")], None),
        ("us *now*", L, [("hug:love,love|hearts", "couch")], None),
        ("same couch.\n*more* love", L, [("hug:love,love|hearts", "couch")], "send this to your then & now person"),
    ]),
    ("proud_list", "proud of you for 🤍", [
        ("i'm *proud* of you", L, [("m:happy", "rug_l"), ("t:happy", "rug_r")], None),
        ("for getting out of\n*bed* today", B, [("m:dot", "bed"), ("t:love", "bed2")], None),
        ("for *trying* again", K, [("m:happy", "floor_l"), ("th:heart:happy", "floor_r")], None),
        ("for being *kind*\nwhen it's hard", E, [("m:love", "door_l"), ("t:love", "floor_r")], None),
        ("for being *you*", L, [("hug:love,love|hearts", "rug")], "send this to someone who needs to hear it"),
    ]),
    ("proud_nobody_saw", "if someone sent you this, they saw 🤍", [
        (HOOK, SUN, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they're proud of the\nthings *nobody* saw", SUN, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("the quiet *wins*", SUN, [("m:sparkle|sparkles", "seat_l"), ("t:happy", "seat_r")], None),
        ("the hard days you\n*still* showed up", SUN, [("m:cry", "seat_l"), ("t:love", "seat_r")], None),
        ("*they* saw", SUN, [("hug:love,love|hearts", "seat")], "send this to someone who keeps going"),
    ]),
    ("proud_toast_sign", "toast made you a sign 🟡", [
        ("toast made you\na *sign*", L, [("t:sparkle", "rug")], None),
        ("it says...", L, [("th:heart:happy", "rug")], None),
        ("\"i'm *proud*\nof you\"", L, [("th:heart:love|hearts", "rug")], None),
        ("(mochi helped\nwith the spelling)", L, [("m:smug", "rug_l"), ("th:heart:happy", "rug_r")], None),
        ("you're doing\n*great*", L, [("hug:love,love|hearts", "rug")], "send this to someone who needs a sign"),
    ]),
]

# Dec 6 weekly review: trend "idk what to get you for christmas" + proud/december hook
WORLD += [
    ("xmas_list", "idk what to get you for christmas 🤍", [
        ("idk what to get\nyou for *christmas*", "living_xmas", [("m:stare+santa", "rug_l"), ("t:stare", "rug_r")], None),
        ("so here's what *you*\nalready gave me", "living_xmas", [("m:sparkle+santa", "couch_l"), ("t:sparkle|sparkles", "couch_r")], None),
        ("the *good morning*\ntexts", "kitchen", [("mh:mug:happy", "floor_l"), ("t:happy", "floor_r")], None),
        ("the \"*home safe?*\"\ntexts", "entry", [("m:love", "door_l"), ("t:love", "floor_r")], None),
        ("the *snacks*", "kitchen", [("m:happy", "floor_l"), ("th:cookie:love", "floor_r")], "(toast wants it noted\nthat he ate them)"),
        ("so can i just have\n*you* again this year?", "nook_snow", [("hug:love,love+santa|hearts", "seat")], "send this to your person before christmas"),
    ]),
    ("if_sent_december", "if someone sent you this in december 🤍", [
        ("if someone sent\nyou *this*...", "nook_snow", [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("you did *so much*\nthis year", "nook_snow", [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("they want you\nto *rest* now", "bedroom", [("m:sleep:loaf", "bed"), ("t:dot", "bed2")], None),
        ("toast is *very*\ngood at resting", "bedroom", [("m:smug", "rug_l"), ("t:sleep:loaf", "rug_r")], "(he started in march)"),
        ("you *earned* it", "nook_snow", [("hug:love,love|hearts", "seat")], "send this to someone who needs a break"),
    ]),
]
