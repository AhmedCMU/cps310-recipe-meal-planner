# Project Summary

Which three features did you choose? What does each feature do?

Response:

# I chose three features for my Recipe & Meal Planner project:

Search by Ingredient: Allows users to search for recipes using an ingredient. The application returns recipes that contain the ingredient entered by the user.
Assign Recipes to Specific Days: Allows users to select a recipe and assign it to a specific day of the week. Users can also replace an existing recipe assigned to a day.
Generate a Grocery List: Creates a grocery list using the ingredients from the recipes assigned to the meal plan. It can also combine matching ingredients from different recipes.

# Feature Challenge

# Which feature was the most difficult to implement? What specifically made it challenging?

Response:

Generating the grocery list was the most challenging feature for me. I had to understand how to get ingredients from multiple recipes and combine matching ingredients into one grocery list. I also needed to make sure the application returned an empty list when there were no recipes in the meal plan.
Testing different situations helped me make sure the feature worked correctly.

# Git Workflow

Identify one branch and one pull request that best represent your development process. What work happened there, and why did you separate that work from main?
The branch that best represents my development process is feature/recipe-meal-planner.

I used this branch to develop my three selected features separately from the main branch. My commits included:

0545acb – Search by Ingredient.

1a99960 – Assign Recipes to Specific Days.

34a5363 – Generate a Grocery List.

After completing the features and testing them, I merged the feature branch into master using a fast-forward merge.

I separated the work from the main branch to keep my development organized and make it easier to test changes before merging them.

# Commit Quality

Identify one commit from your history that you think is especially good. What makes it a useful commit?

One commit I am proud of is 34a5363, which added the Generate a Grocery List feature.

It is a useful commit because its purpose is clear from the commit message. It also represents one specific feature instead of combining several unrelated changes. This makes the project history easier to understand and review.

# Testing Confidence

Which test gives you the most confidence in your project? Why?
The test test_generate_grocery_list_combines_matching_ingredients gives me the most confidence.

It checks that matching ingredients from different recipes are combined into one grocery list entry. This is important because users should not have to see the same ingredient listed multiple times when preparing their grocery list.
My project has 16 passing tests locally and all 16 tests also pass inside Docker.

# Testing Curveball

Your entire test suite passes, but a user reports that one of your features is broken. How could both things be true?
Response:
Both things could be true because tests only check the situations they were designed to test. A user might enter unexpected information or follow a different process that is not covered by the existing tests.

# Regression

During development, I wrote tests to check different situations for my three features. For example, I tested what happens when a user assigns a new recipe to a day that already has a recipe. The test test_assign_recipe_replaces_existing_recipe verifies that the new recipe replaces the previous one. These tests helped me identify incorrect behavior and verify that the features worked as expected.

# Docker

What problem does your Docker setup solve that requirements.txt alone does not?
Response:
The requirements.txt file lists the Python packages and their versions needed by the project. However, it does not provide the complete environment for running the application.
Docker provides a consistent environment that includes the Python version, project files, dependencies, and configuration needed to run the application.

# Docker Curveball

Your project works correctly on your computer but fails inside Docker. What are two things you would investigate first, and why?
Response:
First, I would check the Dockerfile to make sure it uses the correct Python version, copies all the required project files, and installs the dependencies correctly.
Second, I would check file paths and dependencies. Some files might exist on my computer but may not have been copied into the Docker container. I would also check whether all required packages are listed in requirements.txt.

# Continuous Integration

Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.

Response:
When I push a commit to GitHub, GitHub Actions automatically starts my CI workflow.
The workflow runs on a GitHub-hosted Ubuntu environment. It checks out my repository, sets up Python 3.13, installs the required packages from requirements.txt, and runs pytest.
After the tests finish, GitHub Actions reports whether the workflow succeeded or failed.
I configured this process to run automatically whenever I push changes or create a pull request. This helps me identify problems before continuing development.

# CI Curveball

What does a green CI result prove about your project? What does it not prove?
Response:
A green CI result proves that the configured workflow completed successfully and that the automated tests passed.
However, it does not prove that the application has no bugs or that every possible user situation works correctly. The tests only cover the situations included in the test suite.

# AI-Assisted Development

Describe one AI suggestion you accepted or adapted during the project. How did you verify that the suggestion was appropriate?
Response:
I used AI assistance to understand my project requirements, improve my code, and troubleshoot problems during development.
One suggestion I accepted was updating the GitHub Actions versions in my CI workflow. I changed actions/checkout@v4 to actions/checkout@v5 and actions/setup-python@v5 to actions/setup-python@v6.
I verified the change by pushing it to GitHub and checking the new workflow run. The workflow completed successfully.

# AI Judgment

Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification. Why?
Response:
I would not automatically trust AI-generated code or test results without checking them myself.
For example, an AI suggestion might look correct but may not handle every situation in my application. I would review the code, understand what it does, and run tests before accepting the change.

# Security & Privacy

One risk I considered was accidentally committing unnecessary local files to my GitHub repository. I used a .gitignore file to exclude my Python virtual environment, Python cache files, and pytest cache files. This helps keep the repository clean and prevents unnecessary local files from being uploaded.

# Professional Handoff

Imagine another developer clones your repository tomorrow and you are unavailable to help them. What parts of your repository would help them understand, run, test, and continue the project?
Response:
My repository contains several resources that would help another developer understand and continue the project.
README.md explains the project and how to use it.
requirements.txt lists the required Python packages.
Dockerfile provides the environment for running the application in Docker.
.dockerignore prevents unnecessary files from being copied into the Docker image.
test_recipe_utils.py contains automated tests for checking the application.
.github/workflows/ci.yml automatically runs tests using GitHub Actions.

These files make it easier for another developer to understand the project, install dependencies, run the application, test the features, and continue development.

# Final Self-Assessment

What part of the project are you most proud of? If you had one additional week, what would you improve first and why?
Response:
I am most proud of completing the three required features and using professional development tools throughout the project. Before this project, I had limited experience combining Git, GitHub, pytest, Docker, and GitHub Actions in one application.
I learned how to organize my work using branches and commits, write automated tests, run my application inside Docker, and use GitHub Actions to check my code automatically.
If I had one additional week, I would improve input validation and error handling. This would help the application handle unexpected user input more effectively and make it more reliable.
