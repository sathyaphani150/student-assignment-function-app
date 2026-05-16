import json
import os
from urllib.parse import urlparse


BASE_DIR = os.path.dirname(os.path.dirname(__file__))

SUBMISSIONS_FILE = os.path.join(
    BASE_DIR,
    "data",
    "submissions.json"
)

SUMMARY_FILE = os.path.join(
    BASE_DIR,
    "data",
    "summary.json"
)


def read_json_file(filepath):

    if not os.path.exists(filepath):
        return []

    with open(filepath, "r") as file:

        try:
            return json.load(file)

        except json.JSONDecodeError:
            return []


def write_json_file(filepath, data):

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)


def is_valid_url(url):

    try:

        result = urlparse(url)

        return all([
            result.scheme,
            result.netloc
        ])

    except:
        return False


def roll_number_exists(submissions, roll_number):

    for submission in submissions:

        if submission["roll_number"] == roll_number:
            return True

    return False