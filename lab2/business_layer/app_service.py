from business_layer.app_model import AppModel


class AppService:

    def __init__(self, app_data_port):
        self.app_data_port = app_data_port

    def import_csv_to_database(self, dataframe):

        for _, row in dataframe.iterrows():

            app = AppModel(
                row["title"],
                row["category"],
                row["developer"],
                row["rating"],
                row["downloads"],
            )

            self.app_data_port.save_app(app)

    def add_manual_app(self, title, category, developer, rating, downloads):

        app = AppModel(title, category, developer, rating, downloads)

        self.app_data_port.save_app(app)
