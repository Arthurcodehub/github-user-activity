# GitHub User Activity

A command-line tool that shows the recent public activity of a GitHub user, using the GitHub REST API.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Installation

```
git clone https://github.com/Arthurcodehub/github-user-activity.git
cd github-user-activity
uv sync
```

## Usage

```
uv run main.py <username>
```

Example:

```
uv run main.py Arthurcodehub
```

## Notes

The GitHub API allows 60 unauthenticated requests per hour. If you reach the limit, the tool shows an error with the status code.
