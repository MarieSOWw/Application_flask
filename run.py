from app import create_app
from dashboards.dash1 import init_dash1 as dash1
from dashboards.dash2 import init_dash2 as dash2

app = create_app()

dash1(app)
dash2(app)

if __name__ =="__main__":
    app.run(debug=True)