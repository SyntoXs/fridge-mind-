# Recipe Scoring Logic (Person 3)

## Definitions
- **Usable stock:** an inventory item is usable when its quantity is a finite
  number > 0, its name is valid, and its `expiry_date` is `None` or a valid
  `YYYY-MM-DD` date that is **today or later**. Expired items and items with an
  invalid date are ignored, as if they were not in the fridge. If another valid
  item has the same name, the ingredient is still available.
- Names are normalized with `normalize_name` (for example `Tomatoes` -> `tomato`).
- `match_ratio` = available required ingredients / total required ingredients
  (a value between 0.0 and 1.0; show it as a percentage in the UI).
- An ingredient is **expiring soon** if its `expiry_date` is 0-3 days after
  `today` (an item that expires today counts). Unknown (`None`) dates never count.
- `priority_score` = `match_ratio` + 0.1 x (matched ingredients that are expiring soon).
  It is a separate ranking score, not a percentage, and can be greater than 1.0.

## Ranking order (each rule only breaks ties of the previous one)
1. Fewer missing ingredients first (recipes you can cook completely come first).
2. Higher `priority_score` first.
3. Shorter `preparation_minutes` first.
4. Lower recipe `id` first (deterministic output).

Recipes that share no ingredient with the usable stock are not recommended.

## Why this design
- Users want to cook with what they have, so the number of missing
  ingredients is the main criterion, not the ratio. A recipe missing one of six
  ingredients ranks below a recipe that is complete with two ingredients.
- The expiry bonus is small and only reorders recipes with the same number
  of missing ingredients, so it can never push an incomplete recipe above a
  more complete one.
- Expired food is never suggested. A missing or unknown date is not a safety
  guarantee: it only means the app has no date for that item.

## Recipe data checks (`load_recipes`)
The file must be a list of recipes with unique integer ids, a non-empty name,
non-empty lists of strings for ingredients and instructions, and a positive
integer `preparation_minutes`. The optional `step_minutes` list gives the
minutes of each instruction (one positive integer per step); in `recipes.json`
every recipe has it and `preparation_minutes` is its sum. Ingredient names are normalized and duplicates
are rejected. Any problem raises `ValueError` with the recipe number.
