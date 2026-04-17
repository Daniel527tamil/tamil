import tensorflow as tf

def load_and_preprocess_images(data_path, img_size=(224, 224)):
    """Prepares image datasets for the Disease Detection CNN."""
    datagen = tf.keras.preprocessing.image.ImageDataGenerator(
        rescale=1./255, 
        validation_split=0.2,
        rotation_range=20,
        horizontal_flip=True
    )
    
    train_generator = datagen.flow_from_directory(
        data_path,
        target_size=img_size,
        batch_size=32,
        subset='training'
    )
    
    return train_generator
