# Model Directory

Place your pretrained TensorFlow/Keras model file here as:

    plant_model.h5

This model should be trained on the PlantVillage dataset (38 classes) or
a similar plant disease classification dataset. The output layer should
match the number/order of classes defined in
`app/services/disease_service.py` (CLASS_NAMES list).

If your model uses a different input image size than 224x224, update
IMG_SIZE in `app/services/model_service.py`.

If your model uses a different set/order of output classes, update
CLASS_NAMES and DISEASE_INFO in `app/services/disease_service.py`
to match.
