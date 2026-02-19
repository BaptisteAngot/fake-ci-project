# Fake CI Project

This is a very simple Python project used to test a continuous integration (CI) pipeline.  It contains a single Python script and a corresponding unit test.  The GitHub Actions workflow defined under `.github/workflows/ci.yml` will run the unit test automatically on every push and pull request.

## Files

- **`main.py`** – a simple function that returns a greeting.
- **`test_main.py`** – a unit test that verifies the greeting.
- **`.github/workflows/ci.yml`** – GitHub Actions workflow configuration.

## How to use

1. Push this repository to your GitHub account (or mirror it into your GitHub Enterprise instance).
2. Ensure that GitHub Actions is enabled on the repository.
3. When you push new commits or open a pull request, the CI workflow will run automatically and report its status.

This fake project is ideal for verifying that your CI infrastructure is functioning as expected.