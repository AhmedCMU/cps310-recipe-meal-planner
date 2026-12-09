"""Tests for the starter Recipe & Meal Planner."""

import json

from recipe_utils import (

    filter_by_category, 
    load_config, 
    load_recipes, 
    search_by_name, 
    search_by_ingredient,
    assign_recipe_to_day, 
    generate_grocery_list,
    ) 


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample
def test_search_by_ingredient_finds_matching_recipes():
    recipes = load_recipes("recipes.json")

    results = search_by_ingredient(recipes, "chicken breast")

    names = [recipe["name"] for recipe in results]

    assert "Chicken Alfredo" in names
    assert "Chicken Caesar Wrap" in names


def test_search_by_ingredient_is_case_insensitive():
    recipes = load_recipes("recipes.json")

    results = search_by_ingredient(recipes, "CHICKEN BREAST")

    assert len(results) == 2


def test_search_by_ingredient_returns_empty_list_when_no_match():
    recipes = load_recipes("recipes.json")

    results = search_by_ingredient(recipes, "pineapple")

    assert results == []
    
def test_assign_recipe_to_day():
    meal_plan = {}

    result = assign_recipe_to_day(
        meal_plan, "Monday", "Chicken Alfredo"
    )

    assert result["Monday"] == "Chicken Alfredo"
    
def test_assign_recipes_to_multiple_days():
    meal_plan = {}

    assign_recipe_to_day(meal_plan, "Monday", "Chicken Alfredo")
    assign_recipe_to_day(meal_plan, "Tuesday", "Turkey Taco Bowls") 

    assert len(meal_plan) == 2
    assert meal_plan["Monday"] == "Chicken Alfredo"
    assert meal_plan["Tuesday"] == "Turkey Taco Bowls"
    
def test_assign_recipe_replaces_existing_recipe():
    meal_plan = {}

    assign_recipe_to_day(meal_plan, "Monday", "Chicken Alfredo")
    assign_recipe_to_day(meal_plan, "Monday", "Turkey Taco Bowls")

    assert meal_plan["Monday"] == "Turkey Taco Bowls"
    
def test_generate_grocery_list_from_one_recipe():
    recipes = load_recipes("recipes.json")
    meal_plan = {"Monday": "Chicken Alfredo"}

    grocery_list = generate_grocery_list(meal_plan, recipes)

    chicken_items = [
        item for item in grocery_list
        if item["name"] == "chicken breast"
    ]

    assert len(chicken_items) == 1
    assert chicken_items[0]["quantity"] == 1.5
    assert chicken_items[0]["unit"] == "lb"

def test_generate_grocery_list_combines_matching_ingredients():
    recipes = load_recipes("recipes.json")

    meal_plan = {
        "Monday": "Chicken Alfredo",
        "Tuesday": "Chicken Caesar Wrap",
    }

    grocery_list = generate_grocery_list(meal_plan, recipes)

    chicken_items = [
        item for item in grocery_list
        if item["name"] == "chicken breast"
    ]

    assert len(chicken_items) == 1
    assert chicken_items[0]["quantity"] == 2.25
    assert chicken_items[0]["unit"] == "lb"

def test_generate_grocery_list_returns_empty_list_for_empty_plan():
    recipes = load_recipes("recipes.json")

    grocery_list = generate_grocery_list({}, recipes)

    assert grocery_list == [] 