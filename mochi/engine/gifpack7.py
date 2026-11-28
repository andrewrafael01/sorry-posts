"""v7: 30 more fully animated stickers on the v6 engine."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gifpack6 as G6
G6.OUT = "/tmp/claude-0/cats/mochi/gifpack7"
ITEMS = [
 ("g_yes", [("toast", 540, "cheer", None)], "*yes!*", "sparkle_twinkle"),
 ("g_no", [("mochi", 540, "stomp", None)], "*no.*", "bang_pop"),
 ("g_ok", [("toast", 540, "wave", None)], "*ok!*", "sparkle_twinkle"),
 ("g_lol", [("mochi", 330, "dance", None), ("toast", 750, "smug", None)], "*lol*", "notes_bounce"),
 ("g_sorry", [("mochi", 540, "sob", None)], "*sorry*", "rain_fall"),
 ("g_good_luck", [("toast", 540, "cheer", None)], "good *luck!*", "sparkle_twinkle"),
 ("g_you_got_this", [("mochi", 330, "cheer", None), ("toast", 750, "cheer", None)], "you *got* this", "sparkle_twinkle"),
 ("g_hug_me", [("toast", 540, "shy", None)], "hug *me*", "hearts_up"),
 ("g_sending_hugs", [("mochi", 330, "lean_in", None), ("toast", 750, "lean_in", None)], "sending *hugs*", "hearts_up"),
 ("g_cute", [("mochi", 540, "wiggle", None)], "*cutie*", "hearts_up"),
 ("g_aww", [("mochi", 330, "shy", None), ("toast", 750, "shy", None)], "*awww*", "hearts_up"),
 ("g_thinking_of_u", [("toast", 540, "shy", None)], "thinking of *u*", "hearts_up"),
 ("g_hungry", [("mochi", 540, "stomp", None)], "*hungry!*", "bang_pop"),
 ("g_coffee", [("toast", 540, "sleepy", None)], "need *coffee*", "zzz_up"),
 ("g_omw", [("mochi", 540, "jump", None)], "*omw!*", "sparkle_twinkle"),
 ("g_text_me", [("toast", 540, "wave", None)], "text *me!*", "hearts_up"),
 ("g_cozy", [("mochi", 330, "sleepy", None), ("toast", 750, "sleepy", None)], "*cozy*", "hearts_up"),
 ("g_let_it_snow", [("mochi", 540, "dance", "santa")], "let it *snow*", "snow_fall"),
 ("g_snow_day", [("mochi", 330, "cheer", None), ("toast", 750, "cheer", None)], "*snow* day!", "snow_fall"),
 ("g_cheers", [("mochi", 330, "cheer", None), ("toast", 750, "cheer", None)], "*cheers!*", "confetti"),
 ("g_weekend", [("toast", 540, "dance", None)], "*weekend!*", "notes_bounce"),
 ("g_monday", [("mochi", 540, "sleepy", None)], "*monday...*", "zzz_up"),
 ("g_brb", [("toast", 540, "wave", None)], "*brb*", "sparkle_twinkle"),
 ("g_slay", [("mochi", 540, "smug", None)], "*slay*", "sparkle_twinkle"),
 ("g_boop", [("mochi", 330, "lean_in", None), ("toast", 750, "lean_in", None)], "*boop*", "hearts_up"),
 ("g_meow", [("toast", 540, "cheer", None)], "*meow!*", "sparkle_twinkle"),
 ("g_pspsps", [("mochi", 540, "shock", None)], "*pspsps*", "bang_pop"),
 ("g_wow", [("toast", 540, "shock", None)], "*wow*", "sparkle_twinkle"),
 ("g_merry_xmas_cheer", [("mochi", 330, "cheer", "santa"), ("toast", 750, "cheer", "santa")], "merry *christmas!*", "snow_fall"),
 ("g_xmas_love", [("mochi", 330, "lean_in", "santa"), ("toast", 750, "lean_in", "santa")], "*christmas* cuddles", "snow_fall"),
]
TAGS = {
 "g_yes":"yes, yay, yes please, cheer, excited, agree, of course, happy",
 "g_no":"no, nope, stomp, grumpy, pout, nah, refuse, absolutely not",
 "g_ok":"ok, okay, wave, sure, sounds good, alright, k, fine",
 "g_lol":"lol, haha, laughing, funny, dance, lmao, smug, hehe",
 "g_sorry":"sorry, im sorry, apology, crying, sad, tears, forgive me, my bad",
 "g_good_luck":"good luck, you got this, cheer, luck, believe in you, fingers crossed, sparkle, best of luck",
 "g_you_got_this":"you got this, cheer, support, motivation, good luck, encouragement, believe in you, sparkle",
 "g_hug_me":"hug me, hug, i need a hug, shy, blush, cuddle, love, hearts",
 "g_sending_hugs":"sending hugs, hugs, hug, cuddle, comfort, love, care, hearts",
 "g_cute":"cutie, cute, so cute, adorable, wiggle, hearts, aww, love",
 "g_aww":"aww, awww, cute, adorable, blush, shy, hearts, sweet",
 "g_thinking_of_u":"thinking of you, thinking of u, miss you, blush, love, hearts, crush, daydream",
 "g_hungry":"hungry, food, feed me, starving, stomp, snack, dinner, lunch",
 "g_coffee":"need coffee, coffee, tired, sleepy, morning, monday, latte, wake up",
 "g_omw":"omw, on my way, coming, jump, excited, see you soon, heading out, almost there",
 "g_text_me":"text me, call me, wave, phone, hearts, love, reply, miss you",
 "g_cozy":"cozy, comfy, sleepy, snuggle, sleep, hearts, warm, cuddle",
 "g_let_it_snow":"let it snow, snow, christmas, dance, santa hat, winter, xmas, festive",
 "g_snow_day":"snow day, snow, winter, cheer, snowing, excited, december, first snow",
 "g_cheers":"cheers, celebrate, cheer, confetti, party, congrats, toast, yay",
 "g_weekend":"weekend, happy weekend, dance, saturday, friday, music, vibes, yay",
 "g_monday":"monday, mondays, tired, sleepy, ugh, case of the mondays, zzz, monday mood",
 "g_brb":"brb, be right back, wave, bye, back soon, wait, later, busy",
 "g_slay":"slay, smug, sassy, queen, iconic, confident, sparkle, yes",
 "g_boop":"boop, love, couple, lean, hearts, cute, playful, aww",
 "g_meow":"meow, cat, cheer, happy, hello, kitty, yay, sparkle",
 "g_pspsps":"pspsps, psps, shocked, cat, here kitty, come here, meme, surprised",
 "g_wow":"wow, shocked, surprised, amazed, whoa, omg, impressed, sparkle",
 "g_merry_xmas_cheer":"merry christmas, christmas, xmas, cheer, santa hat, snow, holidays, festive",
 "g_xmas_love":"christmas cuddles, christmas, love, couple, santa hat, snow, cuddle, xmas",
}
if __name__ == "__main__":
    os.makedirs(G6.OUT, exist_ok=True)
    sel = sys.argv[1:]
    for it in ITEMS:
        if sel and it[0] not in sel: continue
        try: G6.build(*it); print("done", it[0], flush=True)
        except Exception as e: print("FAIL", it[0], repr(e), flush=True)
