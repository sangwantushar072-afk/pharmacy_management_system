from model.medicine_model import MedicineModel


class MedicineController:

    def __init__(self):

        self.model = MedicineModel()


    def add_medicine(self,data):

        self.model.add_medicine(*data)


    def get_all(self):

        return self.model.get_all_medicines()