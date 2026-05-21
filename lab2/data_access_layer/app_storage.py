
from business_layer.app_data_port import AppDataPort

from data_access_layer.db_context import SessionLocal
from data_access_layer.orm_models import AppEntity
from data_access_layer.app_mapper import AppMapper

class AppStorage(AppDataPort):

    def save_app(self, app):

        session = SessionLocal()

        entity = AppMapper.model_to_entity(app)

        session.add(entity)

        session.commit()

        session.close()

    def get_all_apps(self):

        session = SessionLocal()

        apps = session.query(AppEntity).all()

        session.close()

        return apps