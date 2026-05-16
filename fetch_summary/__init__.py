import json
import logging

import azure.functions as func

from shared.helpers import (
    read_json_file,
    SUMMARY_FILE
)


def main(req: func.HttpRequest) -> func.HttpResponse:

    logging.info("fetch_summary function triggered.")

    summary_data = read_json_file(SUMMARY_FILE)

    return func.HttpResponse(
        json.dumps({
            "success": True,
            "summary": summary_data
        }),
        status_code=200,
        mimetype="application/json"
    )