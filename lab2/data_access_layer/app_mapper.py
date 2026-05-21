
from data_access_layer.orm_models import AppEntity

class AppMapper:

    @staticmethod
    def model_to_entity(model):

        return AppEntity(
            title=model.title,
            category=model.category,
            developer=model.developer,
            rating=model.rating,
            downloads=model.downloads
        )