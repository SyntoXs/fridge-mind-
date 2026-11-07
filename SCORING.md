# Recipe Scoring Logic (Person 3)

## Definitions
- `match_ratio` = available required ingredients / total required ingredients
  (0.0 if the recipe has no ingredients).
- An ingredient is **available** if it is in the inventory with quantity > 0.
- An ingredient is **expiring soon** if its `expiry_date` is 0–3 days after
  `today`. Unknown (`None`), invalid or already expired dates never count.
- `priority_score` = `match_ratio` + 0.1 × (matched ingredients that are expiring soon).
  It can be greater than 1.0.

## Ranking order (each rule only breaks ties of the previous one)
1. Fewer missing ingredients first.
2. Higher `priority_score` first.
3. Shorter `preparation_minutes` first.
4. Lower recipe `id` first (deterministic output).

Recipes that share no ingredient with the inventory are not recommended.

## Why this design
- Users want to cook with what they have, so the number of missing
  ingredients is the main criterion, not the ratio.
- The expiry bonus is small and only reorders recipes with the same number
  of missing ingredients, so it can never push an incomplete recipe above a
  more complete one.
