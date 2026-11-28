"""v4: another 48 extra-cute stickers on the v3 engine, aimed at the biggest everyday chat searches."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gifpack3 as G3
G3.OUT = "/tmp/claude-0/cats/mochi/gifpack4"
ITEMS = [
 ("d_good_morning_hug", "hug:happy,sparkle", "good *morning*", "pulse", "sparkle_twinkle", "butter"),
 ("d_gm_coffee_toast", "th:mug:sparkle", "*gm*", "float", "sparkle_twinkle", "peach"),
 ("d_gn_toast", "ts", "*gn*", "float", "zzz_up", "lilac"),
 ("d_sweet_dreams", "ss", "sweet *dreams*", "float", "hearts_up", "lilac"),
 ("d_love_u_mochi", "m:love", "love *u*", "pulse", "hearts_up", "pink"),
 ("d_love_u_toast", "t:love", "love *u*", "pulse", "hearts_up", "pink"),
 ("d_ily_more", "hug:love,love", "ily *more*", "pulse", "hearts_up", "pink"),
 ("d_thank_u", "m:love", "thank *u*", "bounce", "hearts_up", "mint"),
 ("d_thanks_flower", "mh:flower:happy", "*thanks!*", "float", "sparkle_twinkle", "mint"),
 ("d_yes_yes", "t:sparkle", "*yes!!*", "jump", "sparkle_twinkle", "butter"),
 ("d_no_no", "m:pout", "*nope*", "shake", "bang_pop", "sky"),
 ("d_ok_toast", "tp:happy", "*ok!*", "bounce", "sparkle_twinkle", "mint"),
 ("d_hello", "m:happy", "*hello!*", "wave", "sparkle_twinkle", "sky"),
 ("d_bye_bye", "mt:happy,happy", "bye *bye*", "wave", "hearts_up", "peach"),
 ("d_miss_u_toast", "t:cry", "miss *u*", "sway", "rain_fall", "sky"),
 ("d_hug_me", "m:cry", "hug *me*", "sway", "hearts_up", "lilac"),
 ("d_sending_hugs", "hug:love,happy", "sending *hugs*", "pulse", "hearts_up", "peach"),
 ("d_crying", "mt:cry,cry", "*crying*", "shake", "rain_fall", "sky"),
 ("d_happy_dance", "m:sparkle", "happy *dance*", "jump", "notes_bounce", "butter"),
 ("d_excited", "t:sparkle", "*excited!*", "jump", "confetti", "pink"),
 ("d_party_time", "mt:happy,sparkle", "party *time*", "bounce", "confetti", "lilac"),
 ("d_cheers", "mt:sparkle,happy", "*cheers!*", "bounce", "confetti", "butter"),
 ("d_happy_bday_mochi", "mh:gift:sparkle", "happy *birthday*", "jump", "confetti", "pink"),
 ("d_hbd", "mt:sparkle,sparkle", "*hbd!*", "jump", "confetti", "mint"),
 ("d_congrats_toast", "t:sparkle", "*congrats*", "jump", "confetti", "butter"),
 ("d_proud_toast", "th:heart:sparkle", "proud of *u*", "float", "sparkle_twinkle", "peach"),
 ("d_good_luck", "m:sparkle", "good *luck!*", "bounce", "sparkle_twinkle", "mint"),
 ("d_feel_better", "hug:love,love", "feel *better*", "sway", "hearts_up", "mint"),
 ("d_thinking_of_u", "mthink:love:heart", "thinking of *u*", "float", "hearts_up", "lilac"),
 ("d_cute", "t:love", "*cutie*", "pulse", "hearts_up", "pink"),
 ("d_aww", "mt:love,love", "*awww*", "pulse", "hearts_up", "peach"),
 ("d_hehe_mochi", "m:smug", "*hehe*", "shake", "sparkle_twinkle", "lilac"),
 ("d_lmao", "mt:happy,smug", "*lmao*", "shake", "bang_pop", "butter"),
 ("d_what", "t:shock", "*what?!*", "shake", "bang_pop", "sky"),
 ("d_ugh", "m:squint", "*ugh*", "sway", "bang_pop", "lilac"),
 ("d_mad", "t:pout", "*mad*", "shake", "bang_pop", "peach"),
 ("d_hungry_mochi", "mbowl:pout:empty", "feed *me*", "shake", "bang_pop", "butter"),
 ("d_snack_time", "give:t:cookie:happy:sparkle", "snack *time*", "bounce", "sparkle_twinkle", "peach"),
 ("d_nap", "ms", "nap *time*", "float", "zzz_up", "mint"),
 ("d_on_my_way", "mdoor:sparkle", "on my *way*", "hop", "sparkle_twinkle", "sky"),
 ("d_text_me", "tpl:love", "text *me*", "shake", "hearts_up", "pink"),
 ("d_xmas_hug", "hug:love,happy+santa", "merry *christmas*", "pulse", "snow_fall", "pink"),
 ("d_santa_toast", "th:gift:sparkle+santa", "*santa* is here", "jump", "snow_fall", "mint"),
 ("d_snowy_mochi", "m:happy+santa", "let it *snow*", "float", "snow_fall", "sky"),
 ("d_cozy_xmas", "ss+santa", "cozy *christmas*", "float", "snow_fall", "lilac"),
 ("d_nye_kiss", "hug:love,love", "*midnight* kiss", "pulse", "confetti", "lilac"),
 ("d_new_year_toast", "t:sparkle", "happy *new year*", "jump", "confetti", "butter"),
 ("d_weekend_vibes", "mt:happy,happy", "weekend *vibes*", "wave", "notes_bounce", "mint"),
]
if __name__ == "__main__":
    os.makedirs(G3.OUT, exist_ok=True)
    for it in ITEMS:
        try: G3.build(*it); print("done", it[0], flush=True)
        except Exception as e: print("FAIL", it[0], repr(e), flush=True)
