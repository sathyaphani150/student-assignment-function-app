import logging
from collections import Counter, defaultdict

import azure.functions as func

from shared.helpers import (
    read_json_file,
    write_json_file,
    SUBMISSIONS_FILE,
    SUMMARY_FILE
)


def main(mytimer: func.TimerRequest) -> None:

    logging.info("generate_summary timer triggered.")

    submissions = read_json_file(SUBMISSIONS_FILE)

    unprocessed_submissions = [
        submission
        for submission in submissions
        if submission["processed"] is False
    ]

    if not unprocessed_submissions:

        logging.info("No new submissions found.")

        return

    total_submissions = len(unprocessed_submissions)

    subject_counter = Counter()

    assignment_link_map = defaultdict(list)

    for submission in submissions:

        subject_counter[submission["subject"]] += 1

        assignment_link_map[
            submission["assignment_link"]
        ].append(submission["student_name"])

    duplicate_links = {}

    for link, students in assignment_link_map.items():

        if len(students) > 1:

            duplicate_links[link] = students

    summary_data = {
        "total_submissions": total_submissions,
        "subject_wise_count": dict(subject_counter),
        "duplicate_assignment_links": duplicate_links
    }

    write_json_file(
        SUMMARY_FILE,
        summary_data
    )

    for submission in submissions:

        if submission["processed"] is False:
            submission["processed"] = True

    write_json_file(
        SUBMISSIONS_FILE,
        submissions
    )

    logging.info("Summary generated successfully.")