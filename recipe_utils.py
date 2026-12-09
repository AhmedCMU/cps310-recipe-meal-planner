"""Utility functions for the Recipe & Meal Planner."""

import json


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]
def search_by_ingredient(recipes, ingredient_name):
    """Return recipes containing the requested ingredient."""
    match = []
    ingredient_name = ingredient_name.lower()
    for recipe in recipes:
      for ingredient in recipe["ingredients"]:
          if ingredient_name in ingredient["name"].lower():
              match.append(recipe)
              break 
    return match

def assign_recipe_to_day(meal_plan, day, recipe_name):
    """ assign recipe to specific day """
    meal_plan[day] = recipe_name
   
    
    return meal_plan

meal_plan = {}
assign_recipe_to_day(meal_plan, "Monday", "Chicken Alfredo")
assign_recipe_to_day(meal_plan, "Tuesday", "Turkey Taco Bowls")
    
print( meal_plan)

def generate_grocery_list(meal_plan, recipes):
    """Generate a grocery list from planned meals."""
    grocery_list = []
    for recipe_name in meal_plan.values():
        for recipe in recipes:
            if recipe["name"] == recipe_name:
                for ingredient in recipe["ingredients"]:
                    found = False

                    for item in grocery_list:
                       if item["name"] == ingredient["name"] and item["unit"] == ingredient["unit"]:
                          item["quantity"] += ingredient["quantity"]
                          found = True
                          break

                    if not found:
                      grocery_list.append(ingredient.copy())
    return grocery_list 