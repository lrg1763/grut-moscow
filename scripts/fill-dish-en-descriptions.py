#!/usr/bin/env python3
"""Fill description.en in dishTranslations.js from curated English translations."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JS_PATH = ROOT / "src/i18n/dishTranslations.js"

# sectionId -> dish name (EN) -> description.en
EN_BY_SECTION = {
    "grill": {
        "Short loin": "Marbled beef (grain-fed short loin cut, prime marbling grade, dry-aged), aromatic oil, flaky sea salt, ground pepper, rosemary.",
        "T-Bone": "Marbled beef (grain-fed short loin cut, prime marbling grade, dry-aged), aromatic oil, flaky sea salt, ground pepper, rosemary.",
        "Porterhouse": "Marbled beef (grain-fed short loin cut, prime marbling grade, dry-aged), aromatic oil. Garnish: flaky sea salt, ground pepper, rosemary.",
        "Ribeye": "Marbled beef (ribeye from ribs 6–12, grain-fed, prime marbling grade, wet-aged in vacuum), aromatic oil. Garnish: sea salt, ground pepper, rosemary.",
        "Matchet": "Beef (alternative thin cut from the diaphragm, wet-aged), aromatic oil. Garnish: chili pepper, garlic, rosemary, salt, ground pepper.",
        "Lamb rack": "Lamb rack, aromatic oil (olive oil, vegetable oil, rosemary, thyme, garlic, bay leaf, red onion). Garnish: cilantro, pomegranate seeds, pickled red onion (onion, wine vinegar, salt, dill/parsley).",
        "Beef tenderloin medallions": "Beef tenderloin, aromatic oil, salt, pepper. Side: carrots, green beans and cherry tomatoes.",
        "Chicken breast shashlik": "Marinated chicken breast (chicken breast, salt and pepper mix, 22% cream), aromatic oil, lavash, pickled onion (red onion, wine vinegar, greens, salt, sugar), peeled pomegranate, cilantro.",
        "Beef lyulya-kebab": "Beef mince (knuckle, machete, beef fat, yellow onion), lavash, pomegranate, cilantro, pickled onion (red onion, wine vinegar, greens, salt, sugar).",
        "Lamb lyulya-kebab": "Lamb mince, yellow onion, lavash, pickled onion (red onion, wine vinegar, greens, salt, sugar), pomegranate, cilantro.",
        "Farmer chicken Tapaka": "Marinated tapaka chicken (farm-raised chicken, paprika, garlic, aromatic oil, salt and pepper). Garnish: peeled pomegranate, cilantro.",
        "Grilled meat platter": "Chicken breast shashlik, lamb shashlik, machete steak, lamb rack, beef and lamb lyulya-kebab. Garnish: cilantro, pomegranate, pickled onion (red onion, wine vinegar, greens, salt, sugar).",
        "Argentine langoustines, 5 pcs": "Langoustines, aromatic oil, garlic butter, salt, pepper, lemongrass, lemon zest, sea salt, chopped herbs, chili rings, lime wedge, kaffir lime leaf.",
        "Salmon steak": "Salmon steak, aromatic oil, thyme, lemon, lime, sea salt.",
        "Tuna steak with eggplant mousse": "Tuna fillet, aromatic oil, sesame oil, sesame seeds, salt, pepper, spinach, eggplant, Tabasco, vegetable oil, basil leaf, olive powder, pink pepper, sea salt.",
        "Dorado": "Whole dorado, rosemary, aromatic oil, sea salt, lemon wedge.",
        "Seafood assortment": "Seafood (trout, tuna, langoustines, mussels, squid and shrimp), aromatic oil, garlic butter (vegetable oil, garlic and sesame).",
        "GRUT burger with beef and cheddar": "Brioche bun, beef patty (machete, knuckle and beef fat 80/20), cheddar, iceberg lettuce, tomato, red onion. BBQ sauce (top bun): ketchup, tomato paste, soy sauce, oyster sauce, liquid smoke, honey, cane sugar, garlic. Cocktail sauce (bottom bun): Dijon mustard, mayonnaise, ketchup, pickled cucumber.",
        "Farmer's lamb burger": "Brioche bun, lamb mince, pickled cucumber, cheddar, iceberg lettuce, tomato, pickled onion (red onion, dill/parsley, red wine vinegar). Satsebeli sauce (top bun): tomato paste, cilantro, dill, vinegar, ketchup and garlic. Ranch sauce (bottom bun): mayonnaise, sour cream, garlic, dill, parsley.",
    },
    "garniry": {
        "Seasonal vegetables": "Yellow and red bell pepper, zucchini, eggplant, tomatoes, button mushrooms, baby potatoes, aromatic oil. Garnish: parsley sprig.",
        "Baby potatoes": "Baby potatoes, vegetable oil, thyme, garlic, parsley.",
        "Potato wedges": "Potatoes, vegetable oil, garlic butter, wedges.",
        "Cauliflower": "Cauliflower, salt, pepper, butter.",
        "Fried potatoes with mushrooms and onions": "Potatoes, onion, button mushrooms, dill, parsley, wheat sprouts.",
        "Mashed potatoes": "Boiled potatoes, salt, milk, butter, parsley sprig.",
        "Mashed potatoes with spinach": "Boiled potatoes, salt, milk, butter, spinach, parsley sprig.",
        "French fries": "Potatoes, vegetable oil, salt, rosemary, garlic.",
        "Quinoa": "Quinoa, salt, pepper.",
        "Boiled rice": "Boiled rice, salt.",
    },
    "pasta": {
        "Fettuccine with seafood in cream sauce": "Egg pasta (flour, egg, water), shrimp, mussels, onion, garlic, dill, parsley, cream, fish broth, white wine, chili pepper, microgreens, cherry tomatoes.",
        "Tagliatelle carbonara": "Egg pasta (flour, egg, water), beef bacon, onion, garlic, salt, pepper and white wine. Sauce: egg yolk, chicken broth, Parmesan, microgreens.",
    },
    "myaso_ptica": {
        "Pozharsky cutlet with mashed potatoes and spinach": "Chicken mince (thigh and breast), butter, sea salt, black pepper, croutons (olive oil, salt, pepper, turmeric). Served with side of your choice. Garnish: pickled cucumber, microgreens, pink pepper, olive crumble.",
        "Chicken Kiev with potato pie": "Chicken Kiev: chicken breast, green butter (butter, garlic and dill/parsley), flour, breadcrumbs, egg wash (milk and egg). Potato pie side: potatoes, lollo rosso, frisée, arugula, cherry tomatoes and green oil (vegetable oil, dill, parsley).",
        "Beef stroganoff with mashed potatoes": "Beef tenderloin, porcini mushrooms, button mushrooms, onion, chicken broth, sour cream, cream. Mashed potatoes side: boiled potatoes, salt, milk, butter. Garnish: fried onion, olive powder, pink pepper, microgreens, green oil (vegetable oil, dill, parsley).",
        "Veal cheeks in red wine sauce with choice of side": "Beef cheeks, cheek broth, red wine, celery, carrot, onion, garlic, rosemary, thyme, teriyaki sauce (mirin, soy sauce, white wine, sugar, corn starch), demi-glace sauce (cheek broth, red wine, celery, carrot, onion, garlic, rosemary, thyme, corn starch, butter). Side of choice: baby potatoes, mashed potatoes or potato wedges. Garnish: sun-dried tomatoes, chard, wheat sprouts.",
        "Lamb schnitzel with tomatoes and eggplant in sweet and sour sauce": "Lamb schnitzel (lamb mince, yellow onion, garlic, flour, breadcrumbs, egg wash (egg and milk), cilantro), tomatoes, eggplant, potato starch, oyster sauce (green onion, sweet chili sauce, garlic, soy sauce, oyster sauce).",
    },
    "ryba_moreprodukty": {
        "Pike and zander cutlets with mashed potatoes and dill sauce": "Fish mince (zander, pike), white bread, onion, milk, flour, vegetable oil, boiled potatoes, salt, butter, dill sauce (celery, red onion, dill, cream, sour cream, wine), frisée, olive powder, pink pepper, microgreens.",
        "Mussels in Bavarian sauce": "Mussels in shell, vegetable oil, yellow onion, garlic, wine, fish broth, 22% cream, Dijon mustard, whole-grain mustard, butter, dill, parsley, spiced bread, ciabatta, lemon.",
    },
    "sousy": {
        "Sweet chili": "Sugar, chili pepper, garlic, corn starch and vinegar.",
        "Ketchup": "Tomato paste, sugar, salt and vinegar.",
        "Ranch": "Sour cream, garlic, mayonnaise, parsley, dill.",
        "BBQ sauce": "Ketchup, tomato paste, soy sauce, cane sugar, oyster sauce, honey, garlic, liquid smoke sauce.",
        "Tkemali": "Plum, garlic, hot pepper, coriander, sugar, cilantro.",
        "Honey lime": "Mayonnaise, garlic, lime juice, Dijon mustard, sugar, salt, oregano and butter.",
        "Tomato": "Canned tomatoes, yellow onion, red onion, garlic, dill, parsley, cilantro, roasted bell pepper, ketchup, tomato paste, pickled cucumber, tomato, kimchi sauce, sugar, sea salt and black pepper.",
        "Jack Daniel's": "Whiskey, cane sugar, ketchup, wine vinegar, garlic, whole-grain mustard.",
        "Cheese": "Cheddar, cream, soy sauce, Tabasco.",
        "Oyster": "Green onion, sweet chili sauce, garlic, soy sauce, oyster sauce.",
        "Narsharab": "Pomegranate juice concentrate and sugar.",
        "Satsebeli": "Tomato paste, cilantro, dill, vinegar, ketchup and garlic.",
        "Cream mushroom": "Red onion, oyster mushrooms, porcini mushrooms, chicken broth and cream.",
        "Pepper": "Cream, black pepper, demi-glace sauce, white wine, red onion, vegetable oil, butter.",
    },
    "deserty": {
        "Berry millefeuille with mango-passion fruit sauce": "Belgian puff pastry layers, strawberries and blueberries, whipped cream, natural vanilla, mango-passion fruit sauce (mango and passion fruit purée, corn starch, sugar), passion fruit seeds, blackberries, strawberries, pea shoots, powdered sugar.",
        "Chocolate fondant with vanilla ice cream": "Sponge (dark chocolate, butter, cream, Nutella, flour, egg, cane sugar), vanilla ice cream. Garnish: dark chocolate with walnuts, walnut powder.",
        "Honey cake with berries GRUT style": "Flour, butter, honey, egg, baking soda, sugar, sour cream, powdered sugar, lemon juice, strawberries, blueberries, pea cress.",
        "New York cheesecake with berry sauce": "Sablé Breton shortcrust, Cremetto cheese (cream cheese), lemon and lime zest, nougatine, berry sauce (frozen raspberries, frozen black currants, sugar, corn starch), powdered sugar, strawberries, mint.",
        "Spiced carrot cake with cheese cream and pecan": "Carrot, wheat flour, chicken egg, vegetable oil, cane sugar, salt, baking soda, caramelized pecans, ground cinnamon, nutmeg, orange/mandarin zest, poached pear, orange juice. Cream: cream, powdered sugar, Cremetto cheese, orange/mandarin zest. Garnish: moss sponge (egg, flour, baking powder, sugar), pea cress.",
        "Ice cream (Vanilla dream / Belgian chocolate / Strawberry / Pistachio)": "Vanilla, chocolate, strawberry and pistachio ice cream.",
        "Sorbet (Passion fruit-mango / Raspberry-strawberry)": "Mango sorbet, strawberry-raspberry sorbet.",
        "Fruit platter": "Pineapple, orange, pear, apple, blueberries, grapes, strawberries. Garnish: mint, powdered sugar.",
    },
    "k_pivu": {
        "Beer set «Two comrades»": "Chicken wings in Jack Daniel's sauce, chicken sausage, garlic croutons (Darnitsky bread and garlic butter), mini lamb chebureki (wheat dough, lamb mince, egg, beef sausage), beef sausage spring rolls (wheat dough, egg, beef sausage), onion rings. Sauces: satsebeli and ranch. Garnish: fried onion, dill, parsley.",
        "Chicken wings in Jack Daniel's sauce": "Marinated wings (thyme, garlic, vegetable oil), flour. Jack Daniel's sauce: whiskey, cane sugar, ketchup, wine vinegar, garlic, mustard.",
        "Beef jerky": "Beef shoulder, soy sauce, coriander, crushed red pepper.",
        "Fried/boiled shrimp": "Boiled: northern shrimp, lemon, bay leaf, allspice, salt, dill/parsley. Fried: northern shrimp, bay leaf, salt, vegetable, butter and garlic oils. Garnish: lemon, dill and spice mix (lemongrass, garlic, lemon zest, dill/parsley, sea salt).",
        "Onion rings": "Yellow onion, flour, corn starch, salt, vegetable oil.",
        "Karasau chips": "Wheat chips, paprika, garlic, sea salt.",
    },
    "zacuski": {
        "Bruschetta with avocado and sun-dried tomatoes": "With avocado and sun-dried tomatoes: avocado, sun-dried tomatoes (tomatoes, olive oil, garlic, rosemary, thyme), ciabatta. Green sauce: vegetable oil, olive oil, cilantro, basil, mirin, soy sauce, ginger, Tabasco, sugar, salt, honey.",
        "Bruschetta with chicken pâté and chokeberry sauce": "With chicken pâté: chicken pâté (chicken liver, red onion, egg, thyme, red wine, vegetable oil, butter, salt, pepper), ciabatta, butter, black sea salt. Confiture sauce: blackberries, chokeberry, red wine, sugar, balsamic cream.",
        "Bruschetta with lightly salted salmon and feta": "With lightly salted salmon and feta: lightly salted salmon (salt, sugar, orange, dill), ciabatta, feta cheese.",
        "Bruschetta with bresaola, burrata and cherry tomatoes": "With bresaola, stracciatella and cherry tomatoes: ciabatta, stracciatella, bresaola, cherry tomatoes, arugula, balsamic cream.",
        "Bruschetta with roast beef and Munich sauce": "With roast beef: roast beef (beef tenderloin, coriander, ground black pepper, soy sauce), ciabatta, arugula, cherry tomatoes, cucumber. Munich dressing: egg, sun-dried tomatoes, capers, olive oil, lemon juice, salt, mustard, balsamic cream.",
        "Giant marinated olives": "Pitted giant olives, pitted giant green olives, pitted Kalamata olives (marinated in olive oil).",
        "Chicken pâté with cranberry confit": "Chicken pâté (chicken liver, red onion, thyme, vegetable oil, butter, egg, salt, pepper, red wine). Confit: lingonberries, orange juice, orange zest, cane sugar and granulated sugar. Garnish: rosemary, ciabatta (2 pcs).",
        "Burrata with tomato and eggplant": "Stracciatella cheese, tomato, eggplant, potato starch, oyster sauce (green onion, sweet chili sauce, garlic, soy sauce, oyster sauce), green oil (vegetable oil, dill, parsley).",
        "Eggplant in oyster sauce with sesame and herbs": "Eggplant, starch. Sauce: green onion, garlic, sweet chili sauce, soy sauce, oyster sauce. Garnish: sesame, chili pepper.",
        "Fried suluguni cheese with tkemali sauce": "Suluguni cheese, wheat dough, egg, vegetable oil. Tkemali sauce (served separately): plum, garlic, hot pepper, coriander, sugar, cilantro. Garnish: cress, fried onion.",
        "Spring rolls with shrimp, 5 pcs": "Wheat dough, shrimp, mayonnaise, egg, sweet chili sauce, basil. Garnish: kaffir lime leaf, lime wedge.",
        "Herring with baby potatoes and Borodinsky bread": "Herring, vinegar, baked potatoes, Borodinsky bread, greens. Garnish: dill, green onion feathers, pickled red onion (wine vinegar, sugar, salt).",
        "Tuna tartare": "Top layer: tuna, shallot, olive oil. Bottom layer: avocado, mango. Dressing: soy sauce, Mitsukan, mirin, lemon juice, orange juice, sesame oil. Garnish: pickled daikon (sugar, Mitsukan, sesame oil), bamboo leaf, Parmesan, olive powder, microgreens, pink pepper, ciabatta chips.",
        "Wagyu beef tartare": "Tartare (marbled beef tenderloin, shallot, capers, Worcestershire sauce, Tabasco, ketchup, mustard, olive oil, lemon juice). Garnish: quail egg yolk, sun-dried tomatoes, green onion feathers, capers with sprig, microgreens, olive powder, spiced ciabatta.",
        "Shrimp tempura with wasabi sauce": "Batter: tempura flour, egg, water, paprika, wasabi and salt. Wasabi sauce: condensed milk, mayonnaise, wasabi, lemon juice. Shrimp, bamboo leaf. Garnish: almond petals, chili pepper, red-veined sorrel, olive powder.",
    },
    "zacuski_kompaniya": {
        "Bruschetta assortment, 5 pcs": "5 bruschettas: with avocado and sun-dried tomatoes, with chicken pâté, with lightly salted salmon and feta, with bresaola, stracciatella and cherry tomatoes, with roast beef and Munich sauce.",
        "Pickles assortment": "Pickled tomatoes, salted cucumbers, sauerkraut (cabbage, carrot, salt, sugar) dressed with aromatic oil, pickled garlic, pattypan squash and honey mushrooms. Garnish: Crimean onion, greens (parsley, dill).",
        "Cheese assortment": "Chechil, Parmesan, Gorgonzola, Camembert, Tête de Moine, Caciotta, Maasdam. Garnish: honey, walnuts, grapes, microgreens, pink pepper, olive crumble.",
        "Fish assortment": "Lightly salted salmon, cold-smoked butterfish. Garnish: lemon, dill/parsley, pink pepper, olive powder.",
        "Meat assortment": "Bresaola, roast beef, boiled beef tongue, cured beef brisket, chicken roll with prunes.",
    },
    "salaty": {
        "Achichuk salad": "Tomatoes, red onion, chili pepper, Adyghe salt, olive oil, cilantro, balsamic vinegar.",
        "Fresh vegetable salad": "Tomatoes, cucumbers. Dressing of choice: olive oil or sour cream. Garnish: parsley.",
        "Greek salad": "Tomatoes, cucumber, bell pepper, red onion, feta cheese, pitted olives, olive oil, lemon juice, oregano.",
        "Quinoa salad with roasted vegetables and herb sauce": "Frisée, quinoa, avocado, zucchini, yellow and red bell pepper. Green sauce: vegetable oil, olive oil, cilantro, basil, mirin, soy sauce, ginger, Tabasco, sugar, salt, honey.",
        "Green salad with burrata": "Arugula, spinach, lollo rosso, cucumber, stracciatella cheese, fresh lemon juice, green oil, green sauce (cilantro, basil, mirin, soy sauce, ginger, Tabasco, sugar, salt, honey), almond petals.",
        "Salad with salmon and mini mozzarella": "Lollo rosso, arugula, frisée, orange sauce, sun-dried tomatoes, mini mozzarella, orange, lightly salted salmon, balsamic cream, sesame.",
        "Olivier with lightly salted salmon and shrimp": "Lightly salted salmon (sugar/salt 1:2), orange, dill, tiger shrimp, potatoes, carrot, fresh cucumber, mayonnaise, horseradish, sea salt, frisée, quail egg, red caviar, pea cress, olive crumble.",
        "Niçoise with tuna": "Roasted baby potatoes, tomatoes, red onion, quail eggs, iceberg lettuce, lollo rosso, green beans, olives, sauce (olive oil, whole-grain mustard, Dijon mustard, anchovy fillets in oil, salt, sugar), tuna, vegetable oil. Garnish: sesame, lemon, pink pepper.",
        "Caesar with shrimp": "Romaine lettuce, cherry tomatoes, croutons (olive oil, salt, pepper, turmeric), Parmesan. Tiger shrimp seared on Josper, salt, pepper. Caesar sauce: chicken egg yolk, capers, anchovies, Parmesan, garlic, mustard, Worcestershire sauce, lemon juice, vegetable oil.",
        "Caesar with chicken": "Romaine lettuce, cherry tomatoes, croutons (olive oil, salt, pepper, turmeric), Parmesan. Marinated chicken (lemon juice, aromatic oil: olive oil, vegetable oil, garlic, thyme, rosemary), seared on Josper with salt and pepper, sous-vide with thyme and butter. Caesar sauce: chicken egg yolk, capers, anchovies, Parmesan, garlic, mustard, Worcestershire sauce, lemon juice, vegetable oil.",
        "Salad with chicken liver and mushrooms": "Mixed greens (lollo rosso, iceberg, spinach), chicken liver (potato starch, vegetable oil, sesame, salt, pepper), oyster mushrooms, oranges, cherry tomatoes, dressing (vegetable oil, sesame oil, honey, mustard, lemon juice, balsamic vinegar, sea salt), sesame.",
        "Salad with tongue and eggplant": "Mixed greens (arugula, lollo rosso, frisée), boiled beef tongue, eggplant, starch, vegetable oil. Sauce for tongue and greens: narsharab, horseradish, sour cream, salt, pepper. Eggplant sauce: green onion, sweet chili sauce, garlic, soy sauce, oyster sauce. Garnish: fresh cucumber, cherry tomatoes, sesame, pomegranate seeds.",
    },
    "supy": {
        "Pumpkin cream soup with burrata": "Roasted pumpkin, potatoes, yellow onion, ginger, chicken broth, butter, thyme, lemongrass. Garnish: stracciatella, pumpkin seeds, microgreens, green oil, olive powder.",
        "Tom yum with seafood": "Shrimp, squid, oyster mushrooms, cherry tomatoes, coconut milk, shiitake, chili pepper, boiled rice (served separately). Broth: vegetable oil, shrimp shells, yellow onion, lemongrass, kaffir lime leaf, ginger, tom yum paste, soy sauce, fish sauce, garlic, sugar, chicken broth, chili pepper. Garnish: cilantro, lime wedge and leaf.",
        "Chicken soup with homemade noodles": "Marinated chicken (lemon juice, aromatic oil: olive oil, vegetable oil, garlic, thyme, rosemary), seared on Josper with salt and pepper, sous-vide with thyme and butter; chicken broth, homemade noodles (yolks, flour). Garnish: quail eggs, greens (dill, parsley).",
        "Borscht with veal": "Beef broth, beef shoulder, beetroot, cabbage, potatoes, carrot, onion, garlic, sugar, tomato paste, vinegar. Garnish: chopped parsley, sour cream (served separately). Served with Darnitsky bread, cured beef brisket and horseradish.",
    },
    "hleb": {
        "Ciabatta": "Ciabatta (flour, sugar, salt, vegetable oil, yeast).",
        "French roll": "French roll (flour, yeast, vegetable oil, salt, wheat malt).",
        "Scandinavian roll": "Scandinavian roll (rye).",
        "Borodinsky bread": "Borodinsky bread.",
        "Bread basket": "Ciabatta (flour, sugar, salt, vegetable oil, yeast), French roll (flour, yeast, vegetable oil, salt, wheat malt), Scandinavian roll (rye). Served with butter and black sea salt.",
    },
    "detskoe": {
        "Vegetable salad": "Tomatoes, cucumbers. Dressing of choice: olive oil or sour cream. Garnish: parsley.",
        "Macaroni and cheese": "Pasta, butter, chicken broth, Parmesan. Garnish: greens.",
        "Steamed cutlets": "Chicken mince (thigh and breast). Mashed potatoes side: boiled potatoes, salt, milk, butter. Garnish: cherry tomatoes, microgreens, olive powder.",
        "Chicken soup": "Chicken fillet (see chicken soup composition), chicken broth, wheat noodles, quail egg. Garnish: greens (served separately).",
        "Mini burger with beef": "Brioche bun, beef patty (machete, knuckle and beef fat), cheddar, iceberg lettuce, tomatoes, ketchup.",
        "Caesar with chicken (kids)": "Iceberg lettuce, cherry tomatoes, chicken (see Caesar with chicken composition). Caesar sauce: chicken egg yolk, capers, anchovies, Parmesan, garlic, mustard, Worcestershire sauce, lemon juice, vegetable oil. Garnish: crispy croutons (aromatic oil, olive oil, salt, pepper, turmeric), Parmesan, quail egg.",
        "Mini burger with chicken": "Brioche bun, chicken patty, cheddar, iceberg lettuce, tomato.",
        "Nuggets": "Chicken fillet, breadcrumbs, flour, egg, vegetable oil. Cheese sauce: cheddar, cream, soy sauce, Tabasco. Garnish: microgreens, cucumber.",
        "Fruit mix": "Orange, pear, apple, strawberries, grapes, powdered sugar, millefeuille cream, strawberries. Garnish: mint, chocolate with walnuts.",
        "Cheese sticks": "Gouda cheese, wheat flour, milk, egg, breadcrumbs, vegetable oil. Garnish: parsley.",
    },
    "banket": {
        "Grilled meat platter": "Chicken breast shashlik, lamb shashlik, machete steak, lamb rack, beef and lamb lyulya-kebab, grilled vegetables. Garnish: cilantro, pomegranate, pickled onion (red onion, wine vinegar, greens, salt, sugar).",
        "Grilled salmon for company": "Grilled salmon steaks, aromatic oil, thyme, lemon, lime, sea salt. Garnish: greens, citrus slices.",
        "Mini Olivier with salmon": "Lightly salted salmon, potatoes, carrot, fresh cucumber, mayonnaise, horseradish, sea salt. Garnish: frisée, quail egg, red caviar, pea cress.",
        "Fried suluguni cheese": "Suluguni cheese, wheat dough, egg, vegetable oil. Tkemali sauce (served separately): plum, garlic, hot pepper, coriander, sugar, cilantro. Garnish: cress, fried onion.",
        "Eggplant in oyster sauce": "Eggplant, starch. Sauce: green onion, garlic, sweet chili sauce, soy sauce, oyster sauce. Garnish: sesame, chili pepper.",
        "Bruschetta assortment, 5 pcs": "5 bruschettas: with avocado and sun-dried tomatoes, with chicken pâté, with lightly salted salmon and feta, with bresaola, stracciatella and cherry tomatoes, with roast beef and Munich sauce.",
        "Vegetable platter": "Fresh vegetables for banquet service.",
        "Herring with baby potatoes and Borodinsky bread": "Herring, vinegar, baked potatoes, Borodinsky bread, greens. Garnish: dill, green onion feathers, pickled red onion (wine vinegar, sugar, salt).",
        "Fruit platter": "Pineapple, orange, pear, apple, blueberries, grapes, strawberries. Garnish: mint, powdered sugar.",
        "Bread basket": "Ciabatta, French roll and Scandinavian roll. Served with butter and black sea salt.",
    },
}


def js_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("'", "\\'")


def main() -> None:
    js = JS_PATH.read_text(encoding="utf-8")
    lines = js.split("\n")
    out = []
    current_section = None
    updated = 0

    section_re = re.compile(r"^  ([a-z_]+): \{$")
    dish_re = re.compile(r"^    ('(?:\\'|[^'])*'|\"(?:\\\"|[^\"])*\"|[A-Za-z][\w\s\-'«»()./]*?): \{")

    for line in lines:
        sec = section_re.match(line)
        if sec:
            current_section = sec.group(1)
            out.append(line)
            continue

        if current_section and "description:" in line and "ru:" in line:
            m = dish_re.match(line)
            if m:
                key = m.group(1).strip("'").replace("\\'", "'")
                if key.startswith('"'):
                    key = key[1:-1].replace('\\"', '"')
                en_map = EN_BY_SECTION.get(current_section, {})
                if key in en_map:
                    en_val = js_escape(en_map[key])
                    line = re.sub(r",\s*en:\s*'(?:\\'|[^'])*'", f", en: '{en_val}'", line, count=1)
                    updated += 1

        out.append(line)

    JS_PATH.write_text("\n".join(out), encoding="utf-8")
    total = sum(len(v) for v in EN_BY_SECTION.values())
    print(f"Updated {updated} description.en fields (dictionary has {total} entries)")


if __name__ == "__main__":
    main()
