"""v8: dance party. 32-frame loops, big choreography: arm pumps on the beat, twirls, disco points,
side shuffles, hard bounces. Duos dance in sync or mirrored."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gifpack6 as G6, gifpack as G, gifpack3 as G3
G6.NF = G.NF = G3.NF = 32
G6.OUT = "/tmp/claude-0/cats/mochi/gifpack8"
ITEMS = [
 ("h_dance_party", [("mochi", 330, "boogie", None), ("toast", 750, "boogie", None)], "dance *party!*", "confetti"),
 ("h_boogie_toast", [("toast", 540, "boogie", None)], "*boogie*", "notes_bounce"),
 ("h_boogie_mochi", [("mochi", 540, "boogie", None)], "*let's dance*", "notes_bounce"),
 ("h_twirl", [("mochi", 540, "spin", None)], "*twirl*", "sparkle_twinkle"),
 ("h_spin_toast", [("toast", 540, "spin", None)], "*wheee!*", "sparkle_twinkle"),
 ("h_disco", [("mochi", 540, "disco", None)], "*disco* time", "sparkle_twinkle"),
 ("h_disco_duo", [("mochi", 330, "disco", None), ("toast", 750, "disco", None)], "*disco* night", "confetti"),
 ("h_vibing", [("toast", 540, "sway_up", None)], "*vibing*", "notes_bounce"),
 ("h_vibing_duo", [("mochi", 330, "sway_up", None), ("toast", 750, "sway_up", None)], "*vibes*", "notes_bounce"),
 ("h_shuffle", [("mochi", 540, "shuffle", None)], "*shuffle*", "notes_bounce"),
 ("h_hype", [("toast", 540, "bounce_hard", None)], "*hype!!*", "confetti"),
 ("h_hype_duo", [("mochi", 330, "bounce_hard", None), ("toast", 750, "bounce_hard", None)], "*let's goooo*", "confetti"),
 ("h_friday_boogie", [("mochi", 330, "boogie", None), ("toast", 750, "boogie", None)], "*friday!!*", "confetti"),
 ("h_weekend_twirl", [("toast", 540, "spin", None)], "*weekend!*", "confetti"),
 ("h_party_time", [("mochi", 540, "bounce_hard", None)], "party *time!*", "confetti"),
 ("h_bday_dance", [("mochi", 330, "disco", None), ("toast", 750, "boogie", None)], "happy *bday!*", "confetti"),
 ("h_bday_twirl", [("toast", 540, "spin", None)], "*birthday* twirl", "confetti"),
 ("h_congrats_dance", [("mochi", 330, "boogie", None), ("toast", 750, "boogie", None)], "*congrats!!*", "confetti"),
 ("h_yay_bounce", [("toast", 540, "bounce_hard", None)], "*yaaay!*", "sparkle_twinkle"),
 ("h_xmas_boogie", [("mochi", 330, "boogie", "santa"), ("toast", 750, "boogie", "santa")], "merry *christmas!*", "snow_fall"),
 ("h_jingle_twirl", [("mochi", 540, "spin", "santa")], "*jingle* jingle", "snow_fall"),
 ("h_xmas_disco", [("toast", 540, "disco", "santa")], "*holiday* vibes", "snow_fall"),
 ("h_snow_dance", [("mochi", 330, "sway_up", None), ("toast", 750, "sway_up", None)], "*snow* dance", "snow_fall"),
 ("h_nye_party", [("mochi", 330, "bounce_hard", None), ("toast", 750, "bounce_hard", None)], "*2027!!*", "confetti"),
 ("h_nye_disco", [("mochi", 540, "disco", None)], "new year *party*", "confetti"),
 ("h_good_morning_dance", [("toast", 540, "sway_up", None)], "good *morning!*", "sparkle_twinkle"),
 ("h_love_dance", [("mochi", 330, "sway_up", None), ("toast", 750, "sway_up", None)], "*love* you!", "hearts_up"),
 ("h_happy_feet", [("mochi", 540, "shuffle", None)], "happy *feet*", "notes_bounce"),
 ("h_bestie_twirl", [("mochi", 330, "spin", None), ("toast", 750, "spin", None)], "*besties!*", "hearts_up"),
 ("h_mood", [("toast", 540, "boogie", None)], "*mood*", "notes_bounce"),
]
TAGS = {
 "h_dance_party":"dance party, dance, dancing, party, celebrate, confetti, boogie, fun",
 "h_boogie_toast":"boogie, dance, dancing, groove, music, party, happy dance, vibing",
 "h_boogie_mochi":"lets dance, dance, dancing, boogie, groove, music, party, happy dance",
 "h_twirl":"twirl, spin, dance, dancing, happy, excited, sparkle, yay",
 "h_spin_toast":"wheee, spin, twirl, fun, happy, excited, dance, yay",
 "h_disco":"disco, disco time, dance, dancing, party, groove, music, 70s",
 "h_disco_duo":"disco night, disco, dance, party, friends, confetti, groove, night out",
 "h_vibing":"vibing, vibe, dance, music, chill, groove, mood, sway",
 "h_vibing_duo":"vibes, vibing, dance, friends, music, groove, party, sway",
 "h_shuffle":"shuffle, dance, dancing, moves, groove, music, party, happy feet",
 "h_hype":"hype, hyped, excited, lets go, jump, party, confetti, yay",
 "h_hype_duo":"lets go, hype, excited, jump, party, celebrate, confetti, lets goooo",
 "h_friday_boogie":"friday, happy friday, tgif, dance, weekend, party, confetti, boogie",
 "h_weekend_twirl":"weekend, happy weekend, spin, twirl, dance, party, confetti, saturday",
 "h_party_time":"party time, party, celebrate, jump, confetti, fun, excited, yay",
 "h_bday_dance":"happy birthday, birthday, bday, hbd, dance, party, confetti, celebrate",
 "h_bday_twirl":"birthday, happy birthday, twirl, spin, bday, party, confetti, celebrate",
 "h_congrats_dance":"congrats, congratulations, dance, celebrate, party, proud, confetti, you did it",
 "h_yay_bounce":"yay, yaaay, excited, jump, bounce, happy, celebrate, woohoo",
 "h_xmas_boogie":"merry christmas, christmas, xmas, dance, santa hat, snow, party, holidays",
 "h_jingle_twirl":"jingle bells, jingle, christmas, twirl, santa hat, snow, xmas, dance",
 "h_xmas_disco":"holiday vibes, christmas, disco, dance, santa hat, snow, xmas, party",
 "h_snow_dance":"snow dance, snow, winter, dance, snow day, december, vibes, friends",
 "h_nye_party":"2027, happy new year, new years eve, nye, party, jump, confetti, celebrate",
 "h_nye_disco":"new year party, new years eve, nye, disco, dance, party, confetti, 2027",
 "h_good_morning_dance":"good morning, morning, gm, dance, rise and shine, happy, sunshine, vibes",
 "h_love_dance":"love you, i love you, dance, couple, hearts, love, happy, vibes",
 "h_happy_feet":"happy feet, shuffle, dance, dancing, happy, music, groove, moves",
 "h_bestie_twirl":"besties, bestie, best friend, bff, twirl, dance, friends, hearts",
 "h_mood":"mood, dance, vibing, boogie, music, groove, same, energy",
}
if __name__ == "__main__":
    os.makedirs(G6.OUT, exist_ok=True)
    sel = sys.argv[1:]
    for it in ITEMS:
        if sel and it[0] not in sel: continue
        try: G6.build(*it); print("done", it[0], flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); print("FAIL", it[0], repr(e), flush=True)
