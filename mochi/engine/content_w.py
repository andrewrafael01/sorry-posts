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

# Dec 13 batch (rows 379-388 were queued Dec 13 but these scripts never reached the repo; rebuilt Dec 20)
WORLD += [
    ("give_me_sign", "if you were waiting for a sign to text them 🤍", [
        ("if you were waiting\nfor a *sign*...", L, [("m:stare", "couch_l"), ("t:stare", "couch_r")], None),
        ("this is it", L, [("th:heart:sparkle|sparkles", "rug")], "(toast made the sign)"),
        ("text *them*", L, [("m:happy", "rug_l"), ("th:heart:happy", "rug_r")], None),
        ("they miss you\n*too*", SNOW, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("go on, we'll *wait*", SNOW, [("hug:love,love|hearts", "seat")], "send this to the person you almost texted"),
    ]),
    ("shared_with", "2026 was about who we shared it with 🤍", [
        ("2026 wasn't about\nwhat we *did*", DAY, [("m:dot", "seat_l"), ("t:dot", "seat_r")], None),
        ("it was who we\n*shared* it with", DAY, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("shared *snacks*", K, [("give:t:cookie:happy:sparkle", "floor")], "(toast: mostly)"),
        ("shared *blankets*", B, [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], None),
        ("shared *you*", SNOW, [("hug:love,love|hearts", "seat")], "send this to who you shared 2026 with"),
    ]),
    ("wrapped", "your 2026 wrapped 🤍", [
        ("your 2026\n*wrapped*", LX, [("m:sparkle+santa", "rug_l"), ("t:sparkle+santa", "rug_r")], None),
        ("top person:\n*you*", LX, [("mh:gift:love+santa|sparkles", "rug")], None),
        ("minutes spent\nmissing you: *all*", SNOW, [("m:cry", "seat_l"), ("t:love", "seat_r")], None),
        ("toast's top genre:\n*snacks*", K, [("th:cookie:smug", "floor")], None),
        ("on repeat:\n*us*", LX, [("hug:love,love+santa|hearts", "rug")], "send this to your top person of 2026"),
    ]),
    ("proud_finals", "if someone sent you this during finals 🤍", [
        (HOOK, B, [("m:stare", "rug_l"), ("t:stare", "rug_r")], None),
        ("you're almost\n*done*", B, [("m:happy", "rug_l"), ("t:happy", "rug_r")], None),
        ("one more *test*", K, [("mh:mug:dot", "floor_l"), ("t:dot", "floor_r")], "(toast is studying snacks)"),
        ("whatever the grade,\nwe're *proud*", L, [("m:love", "rug_l"), ("th:heart:love", "rug_r")], None),
        ("now go *sleep*", B, [("hug:love,love|hearts", "rug")], "send this to someone with finals this week"),
    ]),
    ("proud_this_year", "if someone sent you this, they're proud of your 2026 🤍", [
        (HOOK, SNOW, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they're proud of\nyour *2026*", SNOW, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("the hard parts\n*too*", RAIN, [("m:cry", "seat_l"), ("t:love", "seat_r")], None),
        ("you made it\n*here*", SUN, [("m:sparkle|sparkles", "seat_l"), ("th:heart:happy", "seat_r")], None),
        ("*so* proud", SNOW, [("hug:love,love|hearts", "seat")], "send this to someone who had a hard year"),
    ]),
    ("if_sent_new_year", "if someone sent you this, they want you in their 2027 🤍", [
        (HOOK, "nook_night", [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they want you in\ntheir *2027*", "nook_night", [("m:love|sparkles", "seat_l"), ("t:sparkle", "seat_r")], None),
        ("every *morning*", K, [("mh:mug:happy", "floor_l"), ("t:happy", "floor_r")], None),
        ("every *snack*", K, [("give:t:cookie:happy:love", "floor")], "(toast says one each)"),
        ("all *year*", "nook_night", [("hug:love,love|hearts", "seat")], "send this to who you want in your 2027"),
    ]),
    ("if_sent_holidays", "if someone sent you this, they know the holidays are a lot 🤍", [
        (HOOK, LX, [("m:stare", "couch_l"), ("t:stare", "couch_r")], None),
        ("they know the holidays\nare a *lot*", LX, [("m:dot", "couch_l"), ("t:shock", "couch_r")], None),
        ("you can take a\n*break*", B, [("m:sleep:loaf", "bed"), ("t:dot", "bed2")], None),
        ("toast took *three*", B, [("m:smug", "rug_l"), ("t:sleep:loaf", "rug_r")], None),
        ("we've got you", SNOW, [("hug:love,love|hearts", "seat")], "send this to someone who's tired"),
    ]),
    ("if_sent_lazy_day", "if someone sent you this, today is a lazy day 🤍", [
        (HOOK, B, [("m:stare", "bed"), ("t:stare", "bed2")], None),
        ("today is a\n*lazy* day", B, [("m:happy", "bed"), ("t:sleep:loaf", "bed2")], None),
        ("no plans.\n*snacks* only", K, [("th:cookie:love", "floor")], None),
        ("blanket *mandatory*", L, [("m:sleep:loaf", "couch_l"), ("t:sleep:loaf", "couch_r")], None),
        ("with *you*", RAIN, [("hug:love,love|hearts", "seat")], "send this to your lazy day person"),
    ]),
    ("if_sent_tried", "if someone sent you this, they noticed how hard you tried 🤍", [
        (HOOK, SUN, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they noticed how\nhard you *tried*", SUN, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("even when it\ndidn't *work*", RAIN, [("m:cry", "seat_l"), ("t:pout", "seat_r")], None),
        ("trying *counts*", L, [("m:happy", "rug_l"), ("th:heart:happy|sparkles", "rug_r")], "(toast tried a diet once)"),
        ("so do *you*", SUN, [("hug:love,love|hearts", "seat")], "send this to someone who tried so hard"),
    ]),
    ("if_sent_check_in", "if someone sent you this, they're checking on you 🤍", [
        (HOOK, E, [("m:stare", "door_l"), ("t:stare", "floor_r")], None),
        ("they're *checking*\non you", E, [("m:love", "door_l"), ("t:love", "floor_r")], None),
        ("did you *eat*?", K, [("th:cookie:happy", "floor")], "(toast is offering)"),
        ("did you *sleep*?", B, [("m:dot", "bed"), ("t:sleep:loaf", "bed2")], None),
        ("text back *soon*", SNOW, [("hug:love,love|hearts", "seat")], "send this to someone you haven't heard from"),
    ]),
]

# Dec 20 weekly review: trends (leaving behind in 2026, vision board vs reality, driving home for christmas,
# a study i just made up) told as messages, plus new-year proud/check-in variants for Jan 1-3
WORLD += [
    ("leaving_behind", "things we're leaving behind in 2026 🤍", [
        ("things we're leaving\nbehind in *2026*", "nook_night", [("m:dot", "seat_l"), ("t:dot", "seat_r")], None),
        ("*overthinking*", B, [("m:stare", "bed"), ("t:sleep:loaf", "bed2")], None),
        ("replying \"*i'm fine*\"", E, [("m:pout", "door_l"), ("t:pout", "floor_r")], None),
        ("toast's diet", K, [("th:cookie:smug", "floor")], "(he never started it)"),
        ("*not* leaving behind:\nyou", "nook_night", [("hug:love,love|hearts", "seat")], "send this to who's coming with you into 2027"),
    ]),
    ("vision_board", "2026 vision board vs reality 🤍", [
        ("2026 vision board\nvs *reality*", L, [("m:sparkle", "rug_l"), ("t:sparkle", "rug_r")], None),
        ("vision: be *productive*", L, [("m:happy", "rug_l"), ("t:happy", "rug_r")], None),
        ("reality: *naps*", B, [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], None),
        ("vision: eat *healthy*", K, [("m:happy", "floor_l"), ("t:dot", "floor_r")], None),
        ("reality:", K, [("th:cookie:love|sparkles", "floor")], "(toast ate the vision board)"),
        ("vision: find *my person*\nreality: *found you*", SNOW, [("hug:love,love|hearts", "seat")], "send this to the best part of your 2026"),
    ]),
    ("if_sent_home_xmas", "if someone sent you this, they can't wait for you to come home for christmas 🤍", [
        (HOOK, E, [("m:stare+santa", "door_l"), ("t:stare+santa", "floor_r")], None),
        ("they can't wait for you\nto come home for *christmas*", E, [("m:love+santa", "door_l"), ("t:sparkle+santa|sparkles", "floor_r")], None),
        ("the tree is *up*", LX, [("m:happy+santa", "couch_l"), ("t:happy+santa", "couch_r")], None),
        ("your spot is *saved*", LX, [("seat:love+santa", "couch_l")], "(toast is guarding it)"),
        ("drive *safe*", SNOW, [("hug:love,love+santa|hearts", "seat")], "send this to someone coming home this week"),
    ]),
    ("study_made_up", "a study i just made up 🤍", [
        ("a study i just\n*made up*:", L, [("m:smug", "couch_l"), ("t:stare", "couch_r")], None),
        ("people who get sent\nthis are *100%* loved", L, [("m:love|hearts", "couch_l"), ("t:love", "couch_r")], None),
        ("and *87%* more\nlikely to smile", K, [("mh:mug:happy", "floor_l"), ("t:happy", "floor_r")], None),
        ("source: *toast*", K, [("th:cookie:smug", "floor")], "(he was paid in snacks)"),
        ("the science\nis *clear*", L, [("hug:love,love|hearts", "rug")], "send this to someone who needs the data"),
    ]),
    ("proud_new_start", "if someone sent you this, they're proud of you for starting again 🤍", [
        (HOOK, DAY, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they're proud of you\nfor starting *again*", DAY, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("new year, same\n*you*", DAY, [("m:sparkle|sparkles", "seat_l"), ("th:heart:happy", "seat_r")], None),
        ("(that's a *good* thing)", L, [("m:happy", "rug_l"), ("t:happy", "rug_r")], None),
        ("we're *proud*", SNOW, [("hug:love,love|hearts", "seat")], "send this to someone starting over this year"),
    ]),
    ("if_sent_january", "if someone sent you this, they know january is hard 🤍", [
        (HOOK, RAIN, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they know *january*\nis hard", RAIN, [("m:dot", "seat_l"), ("t:pout", "seat_r")], None),
        ("short days.\n*long* weeks", "nook_night", [("m:sleep:loaf", "seat_l"), ("t:dot", "seat_r")], None),
        ("they're *here* anyway", B, [("m:love", "bed"), ("th:heart:love", "bed2")], "(toast brought a snack too)"),
        ("you're not *alone*", RAIN, [("hug:love,love|hearts", "seat")], "send this to someone having a slow january"),
    ]),
    ("first_text_2027", "you're the first person i texted in 2027 🤍", [
        ("you're the *first*\nperson i texted in 2027", "nook_night", [("m:sparkle|sparkles", "seat_l"), ("t:sparkle", "seat_r")], None),
        ("before the *fireworks*\nended", "nook_night", [("m:love", "seat_l"), ("t:shock", "seat_r")], None),
        ("toast texted *the fridge*", K, [("t:smug", "counter"), ("m:squint", "floor_l")], None),
        ("you were always\ngoing to be *first*", "nook_night", [("hug:love,love|hearts", "seat")], "send this to the first person you texted this year"),
    ]),
    ("if_sent_sunday_reset", "if someone sent you this, today is a reset day 🤍", [
        (HOOK, B, [("m:stare", "rug_l"), ("t:stare", "rug_r")], None),
        ("today is a\n*reset* day", B, [("m:happy", "rug_l"), ("t:happy", "rug_r")], None),
        ("warm *drink*", K, [("mh:mug:love", "floor_l"), ("t:happy", "floor_r")], None),
        ("clean *sheets*", B, [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], "(toast is testing them)"),
        ("and *you*, resting", DAY, [("hug:love,love|hearts", "seat")], "send this to someone who needs a reset"),
    ]),
    ("proud_still_here", "if someone sent you this, they're proud you're still here 🤍", [
        (HOOK, SUN, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("they're proud you\nmade it to *2027*", SUN, [("m:love", "seat_l"), ("t:love", "seat_r")], None),
        ("with all of\nlast year on your *back*", RAIN, [("m:cry", "seat_l"), ("t:love", "seat_r")], None),
        ("look at *you*", SUN, [("m:sparkle|sparkles", "seat_l"), ("th:heart:happy", "seat_r")], None),
        ("*still* going", SUN, [("hug:love,love|hearts", "seat")], "send this to someone who got through a lot"),
    ]),
]

# Dec 27 research: "had a bad day, maybe i should go for a walk", "not right now honey" (photo bait-and-switch),
# "if you don't fail..." (later.com Dec 18-25), plus a proud variant for the first week back.
WORLD += [
    ("bad_day_walk", "had a bad day, maybe i should go for a walk 🤍", [
        ("had a *bad* day", RAIN, [("m:cry", "seat_l"), ("t:pout", "seat_r")], None),
        ("maybe i should go\nfor a *walk*", E, [("m:dot", "door_l"), ("t:stare", "floor_r")], None),
        ("walked straight\nto *your* house", E, [("m:happy", "door_l"), ("t:sparkle|sparkles", "floor_r")], None),
        ("toast's walk", K, [("th:cookie:smug", "floor")], "(it ended at the fridge)"),
        ("bad day: *fixed*", L, [("hug:love,love|hearts", "rug")], "send this to the person who fixes your bad days"),
    ]),
    ("not_right_now", "you look bad in this photo... 🤍", [
        ("you look *bad*\nin this photo", L, [("m:shock", "couch_l"), ("t:smug", "couch_r")], None),
        ("just *kidding*", L, [("m:happy", "couch_l"), ("t:happy", "couch_r")], None),
        ("you look good in\n*every* photo", SUN, [("m:love", "seat_l"), ("t:love|sparkles", "seat_r")], None),
        ("toast's camera roll", K, [("t:shock", "counter"), ("m:squint", "floor_l")], "(400 photos of the fridge)"),
        ("we'd *frame* you", SUN, [("hug:love,love|hearts", "seat")], "send this to someone who hates their photos"),
    ]),
    ("if_you_dont_fail", "if you don't fail, you're not trying 🤍", [
        ("if you don't *fail*...", DAY, [("m:stare", "seat_l"), ("t:stare", "seat_r")], None),
        ("you're not *trying*", DAY, [("m:sparkle|sparkles", "seat_l"), ("t:happy", "seat_r")], None),
        ("you tried *new things*\nthis week", K, [("mh:mug:happy", "floor_l"), ("t:happy", "floor_r")], None),
        ("toast tried *a salad*", K, [("th:cookie:smug", "floor")], "(he's back on cookies)"),
        ("we're *proud* of\nthe trying", SNOW, [("hug:love,love|hearts", "seat")], "send this to someone trying something new"),
    ]),
    ("proud_week_one", "if someone sent you this, they're proud you made it through week one 🤍", [
        (HOOK, B, [("m:stare", "rug_l"), ("t:stare", "rug_r")], None),
        ("they're proud you made\nit through *week one*", B, [("m:love", "rug_l"), ("t:love", "rug_r")], None),
        ("alarms *again*", B, [("m:sleep:loaf", "bed"), ("t:sleep:loaf", "bed2")], "(toast hit snooze 9 times)"),
        ("emails *again*", L, [("m:dot", "couch_l"), ("t:pout", "couch_r")], None),
        ("you *did* it", SUN, [("hug:love,love|hearts", "seat")], "send this to someone back at work this week"),
    ]),
]
