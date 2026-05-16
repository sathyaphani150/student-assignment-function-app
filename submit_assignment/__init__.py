import logging
import json
from datetime import datetime

import azure.functions as func

from shared.helpers import (
    read_json_file,
    write_json_file,
    is_valid_url,
    roll_number_exists,
    SUBMISSIONS_FILE
)


def main(req: func.HttpRequest) -> func.HttpResponse:

    logging.info("submit_assignment function triggered.")

    try:

        request_body = req.get_json()

    except ValueError:

        return func.HttpResponse(
            json.dumps({
                "success": False,
                "message": "Invalid JSON payload"
            }),
            status_code=400,
            mimetype="application/json"
        )

    student_name = request_body.get("student_name")
    roll_number = request_body.get("roll_number")
    subject = request_body.get("subject")
    assignment_link = request_body.get("assignment_link")

    if not student_name:

        return func.HttpResponse(
            json.dumps({
                "success": False,
                "message": "Student name is required"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if not isinstance(roll_number, int):

        return func.HttpResponse(
            json.dumps({
                "success": False,
                "message": "Roll number must be an integer"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if not subject:

        return func.HttpResponse(
            json.dumps({
                "success": False,
                "message": "Subject is required"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if not assignment_link:

        return func.HttpResponse(
            json.dumps({
                "success": False,
                "message": "Assignment link is required"
            }),
            status_code=400,
            mimetype="application/json"
        )

    if not is_valid_url(assignment_link):

        return func.HttpResponse(
            json.dumps({
                "success": False,
                "message": "Invalid assignment URL"
            }),
            status_code=400,
            mimetype="application/json"
        )

    submissions = read_json_file(SUBMISSIONS_FILE)

    if roll_number_exists(submissions, roll_number):

        return func.HttpResponse(
            json.dumps({
                "success": False,
                "message": "Roll number already exists"
            }),
            status_code=400,
            mimetype="application/json"
        )

    new_submission = {
        "student_name": student_name,
        "roll_number": roll_number,
        "subject": subject,
        "assignment_link": assignment_link,
        "submitted_at": datetime.utcnow().isoformat(),
        "processed": False
    }

    submissions.append(new_submission)

    write_json_file(
        SUBMISSIONS_FILE,
        submissions
    )

    return func.HttpResponse(
        json.dumps({
            "success": True,
            "message": "Assignment submitted successfully",
            "data": new_submission
        }),
        status_code=201,
        mimetype="application/json"
    )