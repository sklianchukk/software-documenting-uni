
from business_layer.app_service import AppService
from business_layer.csv_generator import CsvGenerator
from business_layer.app_model import AppModel

from data_access_layer.app_storage import AppStorage
from data_access_layer.db_context import engine
from data_access_layer.orm_models import Base

Base.metadata.create_all(bind=engine)

storage = AppStorage()

service = AppService(storage)

generator = CsvGenerator()

dataframe = generator.generate_data()

service.import_csv_to_database(dataframe)

manual_app_1 = AppModel(
    "Chat Application",
    "Communication",
    "OpenAI Developer",
    4.9,
    250000
)

manual_app_2 = AppModel(
    "Weather Tracker",
    "Weather",
    "Cloud Company",
    4.5,
    180000
)

print("Manual entities:")

print(
    manual_app_1.title,
    manual_app_1.category,
    manual_app_1.developer,
    manual_app_1.rating,
    manual_app_1.downloads
)

print(
    manual_app_2.title,
    manual_app_2.category,
    manual_app_2.developer,
    manual_app_2.rating,
    manual_app_2.downloads
)

print("Database filled successfully")