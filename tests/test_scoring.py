
from utils.scoring import score_plaintext
from utils.common import clean_text

english = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG"
gibberish = "XQWMDLPOIUYTREWZASDFGHJKLNBVC"

score_eng = score_plaintext(english)
score_gib = score_plaintext(gibberish)

print(f"English score : {score_eng:.2f}")
print(f"Gibberish score: {score_gib:.2f}")
print("English has lower (better) score:", score_eng < score_gib)