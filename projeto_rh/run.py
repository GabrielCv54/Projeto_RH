from config import app,db,create_app


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(host=app.config['HOST'],debug=app.config['DEBUG'],port=app.config['PORT'])