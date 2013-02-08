from flask import render_template, request
from standup.utils import json_requested, jsonify

def register_error_handlers(app):
    app.register_error_handler(403, forbidden)
    app.register_error_handler(404, page_not_found)
    app.register_error_handler(500, something_broke)


def api_error(code, message):
    error = dict(request=request.path, message=message)
    return jsonify(error), code


def forbidden(error=None):
    error = error or 'You shall not pass!'
    if json_requested():
        return api_error(403, str(error))
    else:
        return render_template('403.html', error=error), 403


def page_not_found(error=None):
    error = error or 'Oops! The page you are looking for does not exist.'
    if json_requested():
        return api_error(404, str(error))
    else:
        return render_template('404.html', error=error), 404


def something_broke(error=None):
    error = error or 'Oops! Stood up too fast and feeling woozy.'
    if json_requested():
        return api_error(500, str(error))
    else:
        return render_template('500.html', error=error), 500
