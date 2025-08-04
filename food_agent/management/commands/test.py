import re

user_response = """- Lasagna: This dish often contains meat and dairy products, which are not suitable for vegans.
- Sushi: Traditional sushi often contains fish, which is not suitable for vegetarians or vegans.
- Strawberry Cheesecake: This dessert typically contains dairy products, which are not suitable for vegans.

Conclusion: Likely not vegan."""
dish_finder_pattern = "-\s*([\w\s]+?)\s*:"
dishes = re.findall(dish_finder_pattern, user_response)
breakpoint()