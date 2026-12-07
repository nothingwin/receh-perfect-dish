"""Entry for make.fun 'One Perfect Dish: The Indonesian Recipe Bounty'.

Writes one complete recipe to /output/entry.txt (gate: at most 1000
characters): Soto Ayam Lamongan, the East Java chicken soup. It is
concrete (ingredients with amounts, numbered steps with timings, heat
levels and doneness cues), authentically regional (turmeric broth,
bruised lemongrass and galangal, and koya — the prawn-cracker and
fried-garlic powder no Lamongan bowl is served without), and it opens
with the aroma and texture that make the dish desirable.
"""

import os

LINE = (
    "SOTO AYAM LAMONGAN \u2014 East Java chicken soup (serves 4): golden "
    "turmeric broth, shredded chicken, and koya, a prawn-cracker and "
    "fried-garlic powder that melts into the bowl. "
    "INGREDIENTS: 1 chicken (1kg); 2L water; 2 lemongrass stalks, bruised; "
    "4 kaffir lime leaves; 3cm galangal, bruised; salt; 1 tsp sugar. "
    "Paste (blend smooth): 8 shallots, 5 garlic cloves, 4 candlenuts, "
    "3cm turmeric, 2cm ginger, 1 tsp coriander seed, 1/2 tsp white pepper. "
    "To serve: 150g glass noodles (soaked), 100g bean sprouts and 100g "
    "cabbage (both blanched), 2 boiled eggs, halved, koya (crush 4 prawn "
    "crackers with 2 tbsp fried garlic), sambal, lime, celery leaves. "
    "STEPS: 1) Boil the chicken in the water over medium heat for 30 "
    "minutes; lift out, shred the meat, keep the broth. 2) Fry the paste "
    "in 3 tbsp oil over medium-low heat for 5 minutes, until dark gold "
    "and fragrant; add lemongrass, lime leaves and galangal for 1 minute. "
    "3) Stir the paste into the broth, simmer 15 minutes, season: savory "
    "first, bright second. 4) Divide noodles, sprouts, cabbage, chicken "
    "and egg among bowls, ladle the broth over, and finish with koya, "
    "celery and a squeeze of lime."
)
assert 1 <= len(LINE) <= 1000


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
