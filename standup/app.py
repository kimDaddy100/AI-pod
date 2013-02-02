import os
import settings
from datetime import date, timedelta
from flask import Flask, render_template, request, session
from flask.ext.sqlalchemy import SQLAlchemy
from flask.ext.markdown import Markdown
from standup.filters import register_filters

app = Flask(__name__)
app.debug = getattr(settings, 'DEBUG', False)
app.config['SITE_TITLE'] = getattr(settings, 'SITE_TITLE', 'Standup')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
    'DATABASE_URL', 'sqlite:///standup_app.db')
app.secret_key = settings.SESSION_SECRET
db = SQLAlchemy(app)
Markdown(app)

def forbidden(error=None):
    error = error or 'You shall not pass!'
    return render_template('403.html', error=error), 403


def page_not_found(error=None):
    error = error or 'Oops! The page you are looking for does not exist.'
    return render_template('404.html', error=error), 404


def something_broke(error=None):
    error = error or 'Oops! Stood up too fast and feeling woozy.'
    return render_template('500.html', error=error), 500

# Register blueprints

for bp in settings.BLUEPRINTS:
    bp = __import__(bp, fromlist=['blueprint'])
    blueprint = getattr(bp, 'blueprint')
    app.register_blueprint(blueprint)


app.register_error_handler(403, forbidden)
app.register_error_handler(404, page_not_found)
app.register_error_handler(500, something_broke)

register_filters(app)

@app.context_processor
def inject_page():
    return dict(page=int(request.args.get('page', 1)))


@app.before_request
def bootstrap():
    # Imports happen here to avoid circular import
    from standup.apps.status.models import Project
    from standup.apps.users.models import Team, User

    # Jinja global variables
    projects = Project.query.order_by(Project.name).all()
    teams = Team.query.order_by(Team.name).all()

    if session:
        user = User.query.filter(User.email == session['email']).first()
    else:
        user = None

    app.jinja_env.globals.update(projects=list(projects), teams=teams,
                                 current_user=user, today=date.today(),
                                 yesterday=date.today() - timedelta(1))
